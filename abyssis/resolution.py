"""Motore generale di risoluzione (LB1, Cap. I).

Implementa: Target Finale con Anti-Stacking (I.1.4-I.1.5), esiti della prova
singola (I.2.3-I.2.6), Margine di Successo (I.3.1), gerarchia e spareggi delle
contrapposte (I.3.2-I.3.4), assistenza (I.4.1), combinate simultanee e
procedurali (I.4.2-I.4.6). Probabilita' esatte con frazioni (I.7).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import IntEnum
from fractions import Fraction
from typing import Dict, Iterable, List, Optional, Sequence, Tuple, Union

from . import dice as _dice

Number = Union[int, Fraction]


class Outcome(IntEnum):
    """Categorie dell'esito ordinate dalla piu' forte (1) alla piu' debole (7) — I.3.2."""

    CRITICAL = 1          # Successo Critico
    AUTO_SUCCESS = 2      # Successo Automatico
    SUCCESS = 3           # Successo Ordinario
    EQUAL = 4             # Equal (riuscita nella prova singola)
    FAILURE = 5           # Fallimento Ordinario
    AUTO_FAILURE = 6      # Fallimento Automatico
    FUMBLE = 7            # Fumble

    @property
    def is_success(self) -> bool:
        return self in (Outcome.CRITICAL, Outcome.AUTO_SUCCESS, Outcome.SUCCESS, Outcome.EQUAL)


SUCCESS_SET = frozenset({Outcome.CRITICAL, Outcome.AUTO_SUCCESS, Outcome.SUCCESS, Outcome.EQUAL})


# ---------------------------------------------------------------------------
# Modificatori e Anti-Stacking (I.1.5)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Modifier:
    """Modificatore numerico al Target o grado di Vantaggio/Svantaggio.

    ``function``: chiave della funzione/effetto (effetti identici condividono la chiave).
    ``stackable``: True solo se il record autorizza espressamente il cumulo.
    """

    value: int
    function: str
    source: str = ""
    stackable: bool = False


def anti_stacking(mods: Iterable[Modifier]) -> int:
    """Somma algebrica dei soli modificatori validi.

    Per ogni funzione non cumulabile si conservano il bonus maggiore e la
    penalita' peggiore; i modificatori con ``stackable=True`` si sommano tutti.
    """
    best_bonus: Dict[str, int] = {}
    worst_pen: Dict[str, int] = {}
    total = 0
    for m in mods:
        if m.stackable:
            total += m.value
        elif m.value > 0:
            best_bonus[m.function] = max(best_bonus.get(m.function, 0), m.value)
        elif m.value < 0:
            worst_pen[m.function] = min(worst_pen.get(m.function, 0), m.value)
    return total + sum(best_bonus.values()) + sum(worst_pen.values())


def final_target(base: Number, mods: Iterable[Modifier] = ()) -> Number:
    """T = TBase + ΣΔT (I.1.4). Nessun minimo/massimo universale."""
    return base + anti_stacking(mods)


def net_degree(degree_sources: Iterable[Modifier] = ()) -> int:
    """Grado netto G = Σ Vantaggi − Σ Svantaggi dopo l'Anti-Stacking (I.2.2)."""
    return anti_stacking(degree_sources)


# ---------------------------------------------------------------------------
# Prova singola
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class CheckResult:
    outcome: Outcome
    target: Number
    net_degree: int
    R: Optional[int] = None            # assente per gli automatici
    mds: Optional[Number] = None       # assente per Fumble e automatici
    roll: Optional[_dice.Roll] = None

    @property
    def success(self) -> bool:
        return self.outcome.is_success

    @property
    def rolled(self) -> bool:
        return self.R is not None


def classify(R: int, T: Number, crit_max: int = 3) -> Tuple[Outcome, Optional[Number]]:
    """Esito e MdS di un Risultato Definitivo R contro Target T.

    ``crit_max``: 3 (regola generale), 4 o 5 solo se un record autorizza
    l'espansione 3-4 / 3-4-5 (I.2.4). Il Critico e il Fumble precedono il
    confronto numerico.
    """
    if crit_max not in (3, 4, 5):
        raise ValueError("Espansioni critiche ammesse: 3, 3-4, 3-4-5 (I.2.4)")
    if R <= crit_max:
        return Outcome.CRITICAL, max(0, T - R)
    if R == 18:
        return Outcome.FUMBLE, None
    if R < T:
        return Outcome.SUCCESS, T - R
    if R == T:
        return Outcome.EQUAL, 0
    return Outcome.FAILURE, T - R


def resolve(T: Number, G: int = 0, rng: Optional[_dice.RNG] = None, crit_max: int = 3) -> CheckResult:
    """Risolve una prova (I.5.4 passi 5-7). G va gia' compensato."""
    auto = _dice.automatic_outcome(G)
    if auto == _dice.AUTO_SUCCESS:
        return CheckResult(Outcome.AUTO_SUCCESS, T, G)
    if auto == _dice.AUTO_FAILURE:
        return CheckResult(Outcome.AUTO_FAILURE, T, G)
    r = _dice.roll(G, rng)
    assert r is not None
    outcome, mds = classify(r.R, T, crit_max)
    return CheckResult(outcome, T, G, r.R, mds, r)


def result_from_R(R: int, T: Number, G: int = 0, crit_max: int = 3) -> CheckResult:
    """Costruisce l'esito da un R noto (utile per test, replay, tavolo fisico)."""
    outcome, mds = classify(R, T, crit_max)
    return CheckResult(outcome, T, G, R, mds)


# ---------------------------------------------------------------------------
# Probabilita' esatte (I.7)
# ---------------------------------------------------------------------------
def outcome_distribution(T: Number, G: int = 0, crit_max: int = 3) -> Dict[Outcome, Fraction]:
    auto = _dice.automatic_outcome(G)
    if auto == _dice.AUTO_SUCCESS:
        return {Outcome.AUTO_SUCCESS: Fraction(1)}
    if auto == _dice.AUTO_FAILURE:
        return {Outcome.AUTO_FAILURE: Fraction(1)}
    out: Dict[Outcome, Fraction] = {}
    for R, p in _dice.sum_distribution(G).items():
        o, _ = classify(R, T, crit_max)
        out[o] = out.get(o, Fraction(0)) + p
    return out


def success_probability(T: Number, G: int = 0, crit_max: int = 3) -> Fraction:
    return sum((p for o, p in outcome_distribution(T, G, crit_max).items() if o.is_success), Fraction(0))


# ---------------------------------------------------------------------------
# Prove contrapposte (I.3.2-I.3.4)
# ---------------------------------------------------------------------------
TIEBREAK_LB1 = "lb1"            # I.3.3 come stampato in LB1: a MdS pari prevale R piu' basso
TIEBREAK_HIGHER_T = "higher_t"   # Decisione dell'autore D1 (29/11/2026): a MdS pari prevale il Target piu' alto
DEFAULT_TIEBREAK = TIEBREAK_HIGHER_T


def compare(a: CheckResult, b: CheckResult, tiebreak: str = None) -> int:
    """+1 se prevale ``a``, -1 se prevale ``b``, 0 stallo.

    1) categoria piu' forte; 2) a parita', MdS maggiore (se entrambi presenti);
    3) a parita' di MdS: con ``tiebreak='higher_t'`` (default, decisione D1, vedi
    reports/ERRATA.md) prevale il Target Finale piu' alto; con ``tiebreak='lb1'``
    prevale R piu' basso (testo LB1). Altrimenti stallo. Nessun rilancio automatico
    (I.3.4). In Attacco/Difesa lo stallo favorisce il Difensore (Cap. VI).

    Nota: poiche' R = T − MdS, "R piu' basso a MdS pari" equivale a "Target piu'
    basso": la regola LB1 premiava il contendente meno abile (anomalia C-1/VI-01).
    """
    tiebreak = tiebreak or DEFAULT_TIEBREAK
    if a.outcome != b.outcome:
        return 1 if a.outcome < b.outcome else -1
    if a.mds is not None and b.mds is not None:
        if a.mds != b.mds:
            return 1 if a.mds > b.mds else -1
        if tiebreak == TIEBREAK_LB1:
            if a.R is not None and b.R is not None and a.R != b.R:
                return 1 if a.R < b.R else -1
        elif tiebreak == TIEBREAK_HIGHER_T:
            if a.target != b.target:
                return 1 if a.target > b.target else -1
        else:
            raise ValueError(f"Spareggio sconosciuto: {tiebreak!r}")
    return 0


def contest_distribution(Ta: Number, Ga: int, Tb: Number, Gb: int,
                         crit_a: int = 3, crit_b: int = 3, tiebreak: str = None) -> Dict[int, Fraction]:
    """Probabilita' esatte {+1: vince a, -1: vince b, 0: stallo}."""
    def dist(T, G, c):
        auto = _dice.automatic_outcome(G)
        if auto is not None:
            return [(CheckResult(Outcome.AUTO_SUCCESS if auto == _dice.AUTO_SUCCESS else Outcome.AUTO_FAILURE, T, G), Fraction(1))]
        return [(result_from_R(R, T, G, c), p) for R, p in _dice.sum_distribution(G).items()]

    res = {1: Fraction(0), -1: Fraction(0), 0: Fraction(0)}
    for ra, pa in dist(Ta, Ga, crit_a):
        for rb, pb in dist(Tb, Gb, crit_b):
            res[compare(ra, rb, tiebreak)] += pa * pb
    return res


# ---------------------------------------------------------------------------
# Cooperazione (I.4)
# ---------------------------------------------------------------------------
def assistance_bonus(valid_assistants: int) -> int:
    """+1 complessivo se almeno un assistente valido; non si moltiplica (I.4.1)."""
    return 1 if valid_assistants >= 1 else 0


@dataclass(frozen=True)
class CombinedResult:
    outcome: Optional[Outcome]       # None = combinata bloccata (Fumble/Fallimento Automatico)
    blocked: bool
    n: int
    sum_T: Optional[Number] = None
    sum_R: Optional[int] = None
    mds: Optional[int] = None

    @property
    def success(self) -> bool:
        return (not self.blocked) and self.outcome is not None and self.outcome.is_success


def combine(parts: Sequence[CheckResult], simultaneous: bool = True) -> CombinedResult:
    """Aggregazione dei contributi (I.4.2, I.4.4-I.4.6).

    - Fumble o Fallimento Automatico in un contributo: blocco, nessun MdS.
    - Successi Automatici esclusi da somme e da n; tutti automatici -> riuscita automatica.
    - ΣR < ΣT successo, = Equal, > fallimento; m = floor((ΣT-ΣR)/n).
    - Simultanea: riuscita complessiva + almeno un Critico tirato -> Critico, MdS = max(0, m).
      Nella procedurale il Critico contributivo non promuove l'attivita' (I.4.4).
    I Gate causali vanno verificati dal chiamante prima di aggregare.
    """
    if any(p.outcome in (Outcome.FUMBLE, Outcome.AUTO_FAILURE) for p in parts):
        return CombinedResult(None, True, 0)
    rolled = [p for p in parts if p.outcome != Outcome.AUTO_SUCCESS]
    n = len(rolled)
    if n == 0:
        return CombinedResult(Outcome.AUTO_SUCCESS, False, 0)
    sT = sum(p.target for p in rolled)
    sR = sum(p.R for p in rolled)  # type: ignore[misc]
    m = math.floor((sT - sR) / n)
    if sR < sT:
        oc = Outcome.SUCCESS
    elif sR == sT:
        oc = Outcome.EQUAL
    else:
        oc = Outcome.FAILURE
    if simultaneous and oc.is_success and any(p.outcome == Outcome.CRITICAL for p in rolled):
        return CombinedResult(Outcome.CRITICAL, False, n, sT, sR, max(0, m))
    return CombinedResult(oc, False, n, sT, sR, m)
