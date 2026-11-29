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


def dpr(att: Combatant, defenders: Sequence[Combatant], defended_share: float = 0.5) -> float:
    """Danno per round medio contro gli avversari dati, con l'attacco migliore."""
    if not defenders or not att.attacks:
        return 0.0
    best = 0.0
    for a in att.attacks:
        v = sum(attack_value_per_round(att, a, d, defended_share) for d in defenders) / len(defenders)
        best = max(best, v)
    return best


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
    off = dpr(c, [ref]) / d_rr
    d_in = dpr(ref, [c])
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
