"""Combattimento (LB1, Cap. VI) — nucleo deterministico.

Copre: risoluzione Attacco/Difesa con parita' al Difensore (VI.4), danno con
PA/PEN e limite della meta' (VI.6), economia AP con primo budget, rinnovo per
turno e quota offensiva 3 (VI.2), zero PF / Instabilita' / stabilizzazione /
morte (VI.11), cadute (VI.8.4), Prono e Stordimento (VI.7, VI.9.3).
Probabilita' e danni attesi sono calcolati in modo esatto (frazioni).

Le decisioni che il manuale affida alla Guida (sorpresa, parita' d'Iniziativa,
copertura, "prova solo se incerta") sono esposte come parametri/politiche del
chiamante: il motore non le inventa.
"""
from __future__ import annotations

import itertools
import re
from dataclasses import dataclass, field
from fractions import Fraction
from functools import lru_cache
from typing import Dict, List, Optional, Sequence, Tuple

from . import dice as _dice
from .resolution import (CheckResult, Outcome, compare, resolve, result_from_R)

OFFENSIVE_QUOTA = 3          # VI.2.4
ROUND_SECONDS = 6            # VI.1
INSTABILITY_START = 3        # VI.11


# ---------------------------------------------------------------------------
# Attacco contro Difesa (VI.4.3)
# ---------------------------------------------------------------------------
def attack_hits(attack: CheckResult, defense: Optional[CheckResult], tiebreak: str = None) -> bool:
    """Colpisce se l'Attacco riesce e (nessuna Difesa oppure l'Attacco prevale).

    Ogni parita' persistente (stallo di I.3.4) favorisce il Difensore.
    Un Attacco fallito non colpisce anche se la Difesa fallisce peggio.
    """
    if not attack.success:
        return False
    if defense is None:
        return True
    return compare(attack, defense, tiebreak) == 1


def _dist(T, G, crit_max):
    auto = _dice.automatic_outcome(G)
    if auto is not None:
        oc = Outcome.AUTO_SUCCESS if auto == _dice.AUTO_SUCCESS else Outcome.AUTO_FAILURE
        return [(CheckResult(oc, T, G), Fraction(1))]
    return [(result_from_R(R, T, G, crit_max), p) for R, p in _dice.sum_distribution(G).items()]


@lru_cache(maxsize=None)
def hit_probability(Ta, Td=None, Ga: int = 0, Gd: int = 0, crit_a: int = 3, crit_d: int = 3,
                    tiebreak: str = None) -> Fraction:
    """P(colpo) esatta. ``Td=None``: nessuna Difesa. ``tiebreak``: vedi resolution.compare."""
    total = Fraction(0)
    for ra, pa in _dist(Ta, Ga, crit_a):
        if not ra.success:
            continue
        if Td is None:
            total += pa
            continue
        for rd, pd in _dist(Td, Gd, crit_d):
            if attack_hits(ra, rd, tiebreak):
                total += pa * pd
    return total


# ---------------------------------------------------------------------------
# Danno (VI.6)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class DamageProfile:
    """Pool di danno: ``dice`` = ((n, facce), ...) + ``bonus``; un valore fisso usa dice=()."""

    dice: Tuple[Tuple[int, int], ...] = ()
    bonus: int = 0
    pen: int = 0
    admits_pa: bool = True
    damage_type: str = ""

    @classmethod
    def parse(cls, text: str, pen: int = 0, damage_type: str = "", admits_pa: bool = True) -> "DamageProfile":
        """'2' -> fisso 2; '1D10', '2D4+1', '1D2 + 1D3' -> somma di termini (dadi e costanti)."""
        t = str(text).replace(" ", "").upper()
        if not t:
            raise ValueError("Profilo di danno vuoto")
        dice, bonus = [], 0
        for sign, term in re.findall(r"([+-]?)([^+-]+)", t):
            k = -1 if sign == "-" else 1
            m = re.fullmatch(r"(\d+)D(\d+)", term)
            if m:
                if k < 0:
                    raise ValueError(f"Dadi sottratti non supportati: {text!r}")
                dice.append((int(m.group(1)), int(m.group(2))))
            elif term.isdigit():
                bonus += k * int(term)
            else:
                raise ValueError(f"Profilo di danno non riconosciuto: {text!r}")
        return cls(tuple(dice), bonus, pen, admits_pa, damage_type)

    def gross_distribution(self) -> Dict[int, Fraction]:
        dist = {self.bonus: Fraction(1)}
        for n, s in self.dice:
            for _ in range(n):
                nd: Dict[int, Fraction] = {}
                for v, p in dist.items():
                    for f in range(1, s + 1):
                        nd[v + f] = nd.get(v + f, Fraction(0)) + p / s
                dist = nd
        return dist

    def roll_gross(self, rng) -> int:
        return self.bonus + sum(rng.randint(1, s) for n, s in self.dice for _ in range(n))


def net_damage(gross: int, pa: int, pen: int = 0, admits_pa: bool = True) -> int:
    """Netto = lordo − min(max(0, PA − PEN), floor(lordo/2)) (VI.6.1-6.2).

    La PA non riduce mai oltre la meta' del lordo: un lordo positivo produce
    sempre almeno ceil(lordo/2).
    """
    gross = max(0, gross)
    if not admits_pa:
        return gross
    pa_eff = max(0, pa - pen)
    return max(0, gross - min(pa_eff, gross // 2))


def structural_net(gross: int, pa_struct: int, pen: int = 0) -> Tuple[int, int]:
    """Strutture (VI.6.5): netto = max(0, lordo − max(0, PA − PEN)), nessun limite della meta';
    restituisce (netto, IP persi = floor(netto/2))."""
    net = max(0, gross - max(0, pa_struct - pen))
    return net, net // 2


def expected_net_damage(profile: DamageProfile, pa: int) -> Fraction:
    return sum((p * net_damage(g, pa, profile.pen, profile.admits_pa)
                for g, p in profile.gross_distribution().items()), Fraction(0))


def fall_gross(height_m: int, controlled_success: bool = False, extra_gross: int = 0) -> int:
    """Caduta (VI.8.4): lordo = 2 × max(0, H' − 1), H' = H − 2 con atterraggio controllato riuscito."""
    h = max(0, height_m - 2) if controlled_success else height_m
    return 2 * max(0, h - 1) + extra_gross


# ---------------------------------------------------------------------------
# Stato del combattente
# ---------------------------------------------------------------------------
@dataclass
class Attack:
    name: str
    target: int                 # Target Finale dell'attacco (Macro operativa + modificatori)
    damage: DamageProfile
    ap: int = 1
    crit_max: int = 3
    can_be_parried: bool = True
    can_be_dodged: bool = True
    pm_cost: int = 0            # incantesimi: PM pagati all'avvio (I.5.3)


@dataclass
class Combatant:
    id: str
    side: str
    pf_max: int
    ap_budget: int
    initiative: int
    attacks: List[Attack]
    pa: int = 0
    dodge_target: Optional[int] = None
    parry_target: Optional[int] = None
    living: bool = True
    ordinary_evocation: bool = False
    pf: int = -1
    pm: int = 0                  # PM correnti (per gli attacchi magici)
    ap_left: int = 0
    offensive_used: int = 0
    turns_taken: int = 0
    surprised: bool = False
    prone: bool = False
    stunned: bool = False
    unconscious: bool = False
    unstable: bool = False
    stabilized: bool = False
    instability: int = 0
    instability_round: int = -1
    dead: bool = False
    ceased: bool = False
    defense_reserve: int = 0     # politica: AP da tenere per le Difese durante il proprio turno
    pillars: Dict[str, int] = field(default_factory=dict)   # per la parita' d'Iniziativa (PM-01)
    defense_talent: Optional[Tuple[int, int]] = None        # (bonus al Target di Difesa, costo PM per uso)
    log: List[str] = field(default_factory=list)

    def __post_init__(self):
        if self.pf < 0:
            self.pf = self.pf_max

    # --- stato ---
    @property
    def active(self) -> bool:
        return not (self.dead or self.ceased or self.unconscious)

    @property
    def out_of_fight(self) -> bool:
        return not self.active

    # --- AP (VI.2.1, VI.2.4) ---
    def enter_combat(self, spent_before_first_turn: int = 0) -> None:
        self.ap_left = max(0, self.ap_budget - spent_before_first_turn)
        self.offensive_used = 0
        self.turns_taken = 0

    def start_turn(self) -> None:
        if self.turns_taken == 0:
            # il primo budget e' unico: la riduzione da sorpresa si applica al primo budget
            if self.surprised:
                self.ap_left = max(0, self.ap_left - 1)
        else:
            self.ap_left = self.ap_budget   # residui scartati, nessun accumulo
            self.offensive_used = 0
        self.turns_taken += 1

    def can_react(self) -> bool:
        if not self.active:
            return False
        if self.surprised and self.turns_taken == 0:
            return False    # nessuna reazione prima del primo turno (VI.1.3)
        return self.ap_left >= 1

    def best_defense(self, attack: Attack) -> Optional[Tuple[str, int]]:
        opts = []
        if attack.can_be_dodged and self.dodge_target is not None:
            opts.append(("Schivata", self.dodge_target - (1 if self.prone else 0)))
        if attack.can_be_parried and self.parry_target is not None:
            opts.append(("Parata", self.parry_target))
        if not opts:
            return None
        return max(opts, key=lambda o: o[1])

    # --- danni e zero PF (VI.6, VI.11) ---
    def take_damage(self, net: int, current_round: int) -> None:
        if net <= 0 or self.dead or self.ceased:
            return
        if self.pf > 0:
            self.pf -= min(self.pf, net)
            if self.pf == 0:
                if self.ordinary_evocation:
                    self.ceased = True
                elif self.living:
                    self.unconscious = True
                    self.unstable = True
                    self.instability = INSTABILITY_START
                    self.instability_round = current_round
                else:
                    # VI-11: non vivente a 0 PF non definito dal manuale -> politica: distrutto
                    self.ceased = True
        else:
            self.zero_pf_trauma()

    def zero_pf_trauma(self) -> None:
        """Ogni evento distinto con netto > 0 a soggetto gia' a 0 PF."""
        if self.stabilized:
            self.stabilized = False
            self.instability = INSTABILITY_START - 1
        else:
            self.instability -= 1
        if self.instability <= 0:
            self.dead = True

    def end_round(self, r: int) -> None:
        if self.unstable and not self.stabilized and not self.dead and r > self.instability_round:
            self.instability -= 1
            if self.instability <= 0:
                self.dead = True

    def stabilize(self) -> None:
        if self.unstable and not self.dead:
            self.stabilized = True


def target_modifier(attacker: Combatant, attack: Attack, defender: Combatant, melee: bool = True) -> int:
    """Modificatori di stato piu' comuni con Anti-Stacking 'stessa funzione' (VI.7.1, VI.9.3)."""
    bonus, malus = 0, 0
    if attacker.prone:
        malus = min(malus, -1)
    if attacker.stunned:
        malus = min(malus, -2)
    if defender.prone:
        if melee:
            bonus = max(bonus, 1)
        else:
            malus = min(malus, -1)
    return bonus + malus


# ---------------------------------------------------------------------------
# Esecuzione di un attacco
# ---------------------------------------------------------------------------
def perform_attack(att: Combatant, attack: Attack, tgt: Combatant, rng, current_round: int,
                   melee: bool = True, defend: bool = True) -> Dict[str, object]:
    if att.offensive_used >= OFFENSIVE_QUOTA:
        raise RuntimeError("Quota offensiva esaurita (VI.2.4)")
    if att.ap_left < attack.ap:
        raise RuntimeError("AP insufficienti")
    if att.pm < attack.pm_cost:
        raise RuntimeError("PM insufficienti")
    att.ap_left -= attack.ap
    att.pm -= attack.pm_cost
    att.offensive_used += 1
    Ta = attack.target + target_modifier(att, attack, tgt, melee)
    defense_res = None
    if defend and tgt.can_react():
        d = tgt.best_defense(attack)
        if d is not None:
            tgt.ap_left -= 1
            defense_res = resolve(d[1], 0, rng)
    att_res = resolve(Ta, 0, rng, attack.crit_max)
    hit = attack_hits(att_res, defense_res)
    net = 0
    if hit:
        gross = attack.damage.roll_gross(rng)
        net = net_damage(gross, tgt.pa, attack.damage.pen, attack.damage.admits_pa)
        tgt.take_damage(net, current_round)
    return {"hit": hit, "net": net, "attack": att_res, "defense": defense_res}


# ---------------------------------------------------------------------------
# Scontro automatico (per simulazioni e IA di base)
# ---------------------------------------------------------------------------
def initiative_order(combatants: Sequence[Combatant], rng=None, profile=None) -> List[Combatant]:
    """Ordine decrescente d'Iniziativa (VI.1.2). Le parita' sono della Guida (issue VI-02):
    il motore applica il Profilo PM-01 (COO, poi COG, poi seme fissato una volta)."""
    from .profile import DEFAULT, initiative_key
    profile = profile or DEFAULT
    keyed = []
    for c in combatants:
        seed_value = rng.random() if rng is not None else 0.0
        keyed.append((initiative_key(c.initiative, c.pillars, seed_value, profile), c.id, c))
    keyed.sort(key=lambda k: (k[0], k[1]))
    return [k[2] for k in keyed]


def choose_target(att: Combatant, enemies: Sequence[Combatant], policy: str = "focus") -> Optional[Combatant]:
    alive = [e for e in enemies if e.active]
    if not alive:
        return None
    if policy == "focus":           # concentra sul piu' ferito (focus fire)
        return min(alive, key=lambda e: (e.pf, e.id))
    if policy == "first":
        return alive[0]
    raise ValueError(policy)


def run_battle(combatants: Sequence[Combatant], rng, max_rounds: int = 30, target_policy: str = "focus",
               stabilize_allies: bool = False) -> Dict[str, object]:
    """Scontro a squadre fino a eliminazione o ``max_rounds``. Movimento e copertura esclusi
    (tutti a portata): misura la pura economia AP/danno del Cap. VI."""
    for c in combatants:
        c.enter_combat()
    order = initiative_order(combatants, rng)
    sides = sorted({c.side for c in combatants})
    r = 0
    for r in range(1, max_rounds + 1):
        for c in order:
            if not c.active:
                continue
            c.start_turn()
            enemies = [e for e in combatants if e.side != c.side]
            while c.offensive_used < OFFENSIVE_QUOTA:
                usable = [a for a in c.attacks if a.ap <= c.ap_left - c.defense_reserve and a.pm_cost <= c.pm]
                atk = max(usable, key=lambda a: (a.target + 2 * float(expected_net_damage(a.damage, 1)), -a.pm_cost),
                          default=None)
                if atk is None:
                    break
                tgt = choose_target(c, enemies, target_policy)
                if tgt is None:
                    break
                perform_attack(c, atk, tgt, rng, r)
        for c in combatants:
            c.end_round(r)
        standing = {s for s in sides if any(c.active and c.side == s for c in combatants)}
        if len(standing) <= 1:
            return {"winner": next(iter(standing), None), "rounds": r}
    return {"winner": None, "rounds": r}
