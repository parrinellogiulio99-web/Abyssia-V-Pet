"""Indice di Pressione di Combattimento (IPC) — proposta PWR-2 (reports/PWR_REVISIONE.md).

Il PWR di LB1 misura soprattutto lo *sviluppo* (73,6% dai Pilastri) e non la
minaccia in combattimento. L'IPC misura direttamente la forza di combattimento
secondo la legge quadratica di Lanchester:

    forza di uno schieramento = (danno netto atteso per round) × (PF totali)

calcolata in modo esatto con le regole del Cap. VI (probabilita' di colpo con la
gerarchia degli esiti, PA/PEN con il limite della meta', quota offensiva 3, AP,
eccesso di danno oltre i PF del bersaglio non contato).

Due letture:
- ``matchup_ratio(A, B)``: rapporto di forza specifico fra due schieramenti reali;
- ``catalog_ipc(gruppo)``: valore di catalogo contro il Combattente di riferimento R
  (R vale 1; quattro R valgono 16), sommabile come (Σ offesa) × (Σ tenuta).
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from typing import Iterable, List, Optional, Sequence, Tuple

REFERENCE_ROUNDS = 3

from .combat import OFFENSIVE_QUOTA, Attack, Combatant, DamageProfile, hit_probability, net_damage


@lru_cache(maxsize=None)
def _expected_capped_net(dice: tuple, bonus: int, pen: int, admits_pa: bool, pa: int, cap: int) -> float:
    prof = DamageProfile(dice, bonus, pen, admits_pa)
    return float(sum(p * min(cap, net_damage(g, pa, pen, admits_pa)) for g, p in prof.gross_distribution().items()))


def attack_value_per_round(att: Combatant, attack: Attack, defender: Combatant, defended_share: float = 0.5) -> float:
    """Danno netto atteso per ciclo AP di ``att`` usando sempre ``attack`` contro ``defender``.

    ``defended_share``: quota di attacchi che il difensore riesce a parare/schivare (dipende
    dai suoi AP residui); 0,5 e' il valore di calibrazione (vedi reports/PWR_REVISIONE.md).
    """
    n = min(OFFENSIVE_QUOTA, att.ap_budget // max(1, attack.ap))
    if attack.pm_cost > 0:
        # incantesimi: lanci distribuiti su uno scontro di riferimento di 3 round
        n = min(n, (att.pm // attack.pm_cost) / REFERENCE_ROUNDS)
    if n <= 0:
        return 0.0
    p_free = float(hit_probability(attack.target))
    dt = defender.best_defense(attack)
    p_def = float(hit_probability(attack.target, dt[1])) if dt else p_free
    share = defended_share if dt else 0.0
    p = share * p_def + (1 - share) * p_free
    d = attack.damage
    dmg = _expected_capped_net(d.dice, d.bonus, d.pen, d.admits_pa, defender.pa, max(1, defender.pf_max))
    return n * p * dmg


def _use_value(att: Combatant, attack: Attack, defenders: Sequence[Combatant], defended_share: float) -> float:
    """Danno netto atteso di UN uso dell'attacco, mediato sui difensori."""
    tot = 0.0
    for d in defenders:
        p_free = float(hit_probability(attack.target))
        dt = d.best_defense(attack)
        if dt:
            bonus = getattr(d, "_eff_def_bonus", 0.0)
            p_def = float(hit_probability(attack.target, dt[1] + bonus)) if bonus else float(hit_probability(attack.target, dt[1]))
            p = defended_share * p_def + (1 - defended_share) * p_free
        else:
            p = p_free
        dmg = attack.damage
        tot += p * _expected_capped_net(dmg.dice, dmg.bonus, dmg.pen, dmg.admits_pa, d.pa, max(1, d.pf_max))
    return tot / len(defenders)


def fight_allocation(att: Combatant, defenders: Sequence[Combatant], defended_share: float = 0.5,
                     rounds: int = REFERENCE_ROUNDS) -> Tuple[float, float]:
    """Ripartizione ottimale di AP e PM su uno scontro di ``rounds`` round.

    Restituisce (danno per round, PM non spesi). Usi massimi per round: quota offensiva 3 e AP;
    gli attacchi a costo PM (Talenti, incantesimi) si scelgono per enumerazione esaustiva.
    """
    if not defenders or not att.attacks:
        return 0.0, float(att.pm)
    opts = [(a, _use_value(att, a, defenders, defended_share)) for a in att.attacks]
    free = [(a, v) for a, v in opts if a.pm_cost == 0]
    paid_all = [(a, v) for a, v in opts if a.pm_cost > 0]
    by_val = sorted(paid_all, key=lambda x: -x[1])[:3]
    by_eff = sorted(paid_all, key=lambda x: -x[1] / x[0].pm_cost)[:2]
    paid = list({id(a): (a, v) for a, v in by_val + by_eff}.values())
    slots = rounds * OFFENSIVE_QUOTA
    ap_total = rounds * att.ap_budget
    best_free_per_ap = max(((v / max(1, a.ap)), a.ap, v) for a, v in free) if free else None
    best = (0.0, float(att.pm))
    ranges = [range(0, min(slots, att.pm // max(1, a.pm_cost)) + 1) for a, _ in paid]
    import itertools as _it
    for counts in _it.product(*ranges) if paid else [()]:
        uses = sum(counts)
        pm_used = sum(c * a.pm_cost for c, (a, _) in zip(counts, paid))
        ap_used = sum(c * a.ap for c, (a, _) in zip(counts, paid))
        if uses > slots or pm_used > att.pm or ap_used > ap_total:
            continue
        # per round non si superano AP e quota: controllo medio
        if any(c * a.ap > ap_total for c, (a, _) in zip(counts, paid)):
            continue
        val = sum(c * v for c, (_, v) in zip(counts, paid))
        if best_free_per_ap:
            _, fap, fv = best_free_per_ap
            n_free = min(slots - uses, (ap_total - ap_used) // max(1, fap))
            val += n_free * fv
        if val > best[0] + 1e-12:
            best = (val, float(att.pm - pm_used))
    return best[0] / rounds, best[1]


def dpr(att: Combatant, defenders: Sequence[Combatant], defended_share: float = 0.5) -> float:
    """Danno per round con ripartizione ottimale di AP, quota offensiva e PM (Talenti, incantesimi)."""
    return fight_allocation(att, defenders, defended_share)[0]


def _with_defense_talent(c: Combatant, pm_left: float, defenses_per_round: float = 1.0) -> Combatant:
    """Applica il Talento di Difesa con i PM avanzati: bonus × quota di Difese potenziate."""
    if not c.defense_talent:
        return c
    bonus, cost = c.defense_talent
    f = min(1.0, pm_left / (REFERENCE_ROUNDS * defenses_per_round * cost)) if cost > 0 else 1.0
    c._eff_def_bonus = bonus * f
    return c


def side_strength(side: Sequence[Combatant], opponents: Sequence[Combatant], defended_share: float = 0.5) -> float:
    """Forza di Lanchester: (Σ DPR contro gli avversari) × (Σ PF)."""
    return sum(dpr(c, opponents, defended_share) for c in side) * sum(c.pf_max for c in side)


def matchup_ratio(party: Sequence[Combatant], enemies: Sequence[Combatant], defended_share: float = 0.5) -> float:
    """ρ_IPC = forza nemica / forza del gruppo (1 = scontro alla pari)."""
    sp = side_strength(party, enemies, defended_share)
    se = side_strength(enemies, party, defended_share)
    if sp == 0:
        return math.inf
    return se / sp


# ---------------------------------------------------------------------------
# Valore di catalogo contro il Combattente di riferimento R
# ---------------------------------------------------------------------------
def reference_combatant() -> Combatant:
    """R: Attacco 10, Schivata 10, PA 1, 1D6 PEN 0 a 1 AP, PF 10, AP 2 (≈ PG combattente appena creato)."""
    return Combatant("R", "R", 10, 2, 10, [Attack("R", 10, DamageProfile.parse("1D6"))], pa=1, dodge_target=10)


def unit_terms(c: Combatant, ref: Optional[Combatant] = None) -> Tuple[float, float]:
    """(offesa relativa, tenuta relativa) di un'unita' rispetto a R."""
    ref = ref or reference_combatant()
    d_rr = dpr(ref, [ref])
    off_val, pm_left = fight_allocation(c, [ref])
    off = off_val / d_rr
    _with_defense_talent(c, pm_left)
    d_in = dpr(ref, [c])
    c._eff_def_bonus = 0.0
    ten = (c.pf_max / d_in) / (ref.pf_max / d_rr) if d_in > 0 else math.inf
    return off, ten


def catalog_ipc(units: Iterable[Combatant], ref: Optional[Combatant] = None) -> float:
    """IPC di catalogo = (Σ offesa relativa) × (Σ tenuta relativa). R = 1; n copie di R = n²."""
    offs, tens = 0.0, 0.0
    for u in units:
        o, t = unit_terms(u, ref)
        offs += o
        tens += t
    return offs * tens


# ---------------------------------------------------------------------------
# Esito atteso e Gradi d'Incontro su base IPC
# ---------------------------------------------------------------------------
DEFAULT_K = 3.16  # pendenza calibrata su 24.000 scontri simulati (reports/pwr_calibrazione.json)


def win_probability(rho: float, k: float = DEFAULT_K) -> float:
    """P(vittoria del gruppo) stimata = 1 / (1 + ρ^k)."""
    if rho <= 0:
        return 1.0
    if math.isinf(rho):
        return 0.0
    return 1.0 / (1.0 + rho ** k)


def encounter_grade(rho: float) -> int:
    """Grado 1-16 con le stesse soglie di IX.11 applicate a ρ_IPC (soglia esatta -> Grado superiore)."""
    if rho < 0.25:
        return 1
    g = 2 + math.floor(round((rho - 0.25) / 0.1, 9))
    return min(16, g)


# ---------------------------------------------------------------------------
# Ranghi di minaccia (LB2 XVI.9)
# ---------------------------------------------------------------------------
THREAT_RANKS = ("Base", "Veterano", "Élite", "Leggendario")


def apply_threat_rank(c: Combatant, rank: int) -> Combatant:
    """Rango 0-3: per rango +2 Attacco e Difesa, PF ×1,5 (per difetto), +2 al danno lordo, +1 AP (max 15).
    I ranghi possono superare il tetto biologico dei PF (regola speciale XVI.9.2)."""
    if rank <= 0:
        return c
    atks = [Attack(a.name, a.target + 2 * rank, DamageProfile(a.damage.dice, a.damage.bonus + 2 * rank, a.damage.pen,
                                                                a.damage.admits_pa, a.damage.damage_type),
                   a.ap, a.crit_max, a.can_be_parried, a.can_be_dodged, a.pm_cost) for a in c.attacks]
    return Combatant(c.id, c.side, int(c.pf_max * 1.5 ** rank), min(15, c.ap_budget + rank), c.initiative, atks,
                     pa=c.pa, dodge_target=(c.dodge_target + 2 * rank) if c.dodge_target is not None else None,
                     parry_target=(c.parry_target + 2 * rank) if c.parry_target is not None else None,
                     living=c.living, ordinary_evocation=c.ordinary_evocation, pillars=dict(c.pillars))
