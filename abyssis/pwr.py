"""PWR (Cap. IX) — contributi intrinseci, fasce, Gradi d'Incontro LB1 e variante PWR-2.

Con la revisione PWR-2 (reports/PWR_REVISIONE.md) il PWR resta la misura dello
*sviluppo* (progressione, fasce, Definizioni GDR); la difficolta' degli incontri
passa all'IPC (abyssis.pressure).
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Iterable, Mapping, Optional

from .pillars import Pillars, PILLARS

BANDS = ((0, "I"), (20, "II"), (40, "III"), (80, "IV"), (160, "V"), (320, "VI"), (640, "VII"), (1280, "VIII"))


def pillar_contribution(v: int, variant: str = "LB1") -> int:
    """IX.3.2: LB1 = 0 sotto 7, poi 3·v (salto 0 -> 21 a 7). PWR-2 = 3·v per ogni v >= 1 (continuo)."""
    if variant == "PWR2":
        return 3 * max(0, v)
    return 3 * v if v >= 7 else 0


def macro_contribution(v, owned: bool = True, variant: str = "LB1"):
    """IX.3.2: Macro posseduta con valore >= 7 vale v (mezzi punti conservati); PWR-2: v per ogni v >= 1."""
    if not owned:
        return 0
    if variant == "PWR2":
        return max(0, v)
    return v if v >= 7 else 0


def intrinsic_subtotal(p: Pillars, macros: Mapping[str, float], variant: str = "LB1"):
    return sum(pillar_contribution(p[k], variant) for k in PILLARS) + \
        sum(macro_contribution(v, True, variant) for v in macros.values())


def band(pwr) -> Optional[str]:
    """Otto fasce (IX.5): soglia esatta -> fascia superiore."""
    if pwr is None:
        return None
    out = None
    for th, name in BANDS:
        if pwr >= th:
            out = name
    return out


def lb1_encounter_grade(T, G) -> Optional[int]:
    """Grado LB1 da ρ = T/G (IX.11): G = 0 -> nessun Grado."""
    if G <= 0:
        return None
    rho = Fraction(T) / Fraction(G) if not isinstance(T, float) else T / G
    if rho < Fraction(1, 4):
        return 1
    return min(16, 2 + math.floor((Fraction(rho) - Fraction(1, 4)) / Fraction(1, 10)))


def reward_pexp(class_base: int, grade: int) -> int:
    """XII.15: 40 · (B + floor((g−1)/4)); B Singolo 1, Gruppo 2, Mini Boss 4, Boss 8."""
    return 40 * (class_base + (grade - 1) // 4)
