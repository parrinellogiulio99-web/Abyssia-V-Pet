"""Pilastri, CAP, risorse e parametri derivati (LB1, Cap. II).

Gli indici sono calcolati con frazioni esatte (mezzi, quarti, ottavi) e
convertiti nella Base tramite le scale pubblicate (II.2). Ogni soglia della
scala e' l'inizio di una fascia di 0,5 punti.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, fields, replace
from fractions import Fraction as F
from typing import Dict, Iterable, Mapping, Optional, Tuple

PILLARS: Tuple[str, ...] = ("STR", "COO", "TAG", "VIT", "FAT", "INT", "EGO", "CAR", "COG")

POLES: Dict[str, Tuple[str, ...]] = {
    "I": ("STR", "TAG", "VIT"),      # Fisico-Somatico
    "II": ("INT", "COG"),            # Analitico-Razionale
    "III": ("COO",),                 # Tecnico-Ingegneristico
    "IV": ("EGO", "CAR"),            # Sociale-Relazionale
    "V": ("FAT",),                   # Esoterico-Anomalo
}

CREATION_BASE = 7
CREATION_MAX = 11
PILLAR_MAX = 18
PILLAR_MIN_DOMAIN = 1


@dataclass(frozen=True)
class Pillars:
    STR: int = CREATION_BASE
    COO: int = CREATION_BASE
    TAG: int = CREATION_BASE
    VIT: int = CREATION_BASE
    FAT: int = CREATION_BASE
    INT: int = CREATION_BASE
    EGO: int = CREATION_BASE
    CAR: int = CREATION_BASE
    COG: int = CREATION_BASE

    @classmethod
    def from_array(cls, arr: Iterable[int]) -> "Pillars":
        vals = list(arr)
        if len(vals) != 9:
            raise ValueError("Array dei Pilastri: 9 valori STR/COO/TAG/VIT/FAT/INT/EGO/CAR/COG")
        return cls(*vals)

    def as_array(self) -> Tuple[int, ...]:
        return tuple(getattr(self, p) for p in PILLARS)

    def __getitem__(self, k: str) -> int:
        return getattr(self, k)

    def with_(self, **changes: int) -> "Pillars":
        return replace(self, **changes)


# ---------------------------------------------------------------------------
# CAP (II.1.3-II.1.5)
# ---------------------------------------------------------------------------
def cap_macro(p: Pillars, a: str, b: str) -> F:
    """CAP ordinario = (A+B)/2, senza arrotondare (mezzi punti conservati)."""
    return F(p[a] + p[b], 2)


SCHOOL_NODES: Dict[str, Tuple[str, str, str]] = {
    "SCU-01": ("FAT", "INT", "EGO"),   # Bianca
    "SCU-02": ("EGO", "FAT", "INT"),   # Nera
    "SCU-03": ("INT", "FAT", "VIT"),   # Elementare e Ancestrale
    "SCU-04": ("CAR", "EGO", "FAT"),   # Occulto Innato
    "SCU-05": ("COG", "FAT", "INT"),   # Tecnologia Aliena
    "SCU-06": ("FAT", "CAR", "VIT"),   # Animalista
    "SCU-07": ("FAT", "COG", "COO"),   # Alchimista
}


def cap_casting(p: Pillars, school: str, casting_level: int) -> int:
    """CAP operativo di Lancio (II.1.4): I-VII floor((A+B)/2); VIII min(18, floor((A+B+C)/3)+2)."""
    a, b, c = SCHOOL_NODES[school]
    if not 1 <= casting_level <= 8:
        raise ValueError("Livelli di Lancio I-VIII")
    if casting_level <= 7:
        return (p[a] + p[b]) // 2
    return min(18, (p[a] + p[b] + p[c]) // 3 + 2)


def operative_value(permanent: int, cap: F) -> F:
    """Valore operativo = min(valore permanente, CAP attuale) (II.1.5)."""
    return min(F(permanent), cap)


def max_permanent_value(cap: F) -> int:
    """Un mezzo punto di CAP non concede incrementi interi oltre il CAP."""
    return math.floor(cap)


# ---------------------------------------------------------------------------
# Scale delle risorse (II.2.2-II.2.5): soglia d'indice -> Base
# ---------------------------------------------------------------------------
def _scale(start: F, values: Iterable[int]) -> Tuple[Tuple[F, int], ...]:
    out = []
    k = start
    for v in values:
        out.append((k, v))
        k += F(1, 2)
    return tuple(out)


PF_SCALE = _scale(F(3, 2), [
    3, 3, 3, 3, 3, 3,          # 1.5 .. 4
    4, 4, 4, 4, 4, 5,          # 4.5 .. 7
    5, 5, 5, 6, 6, 6,          # 7.5 .. 10
    7, 7, 7, 7, 8, 8,          # 10.5 .. 13
    9, 9, 9, 10, 10, 11,       # 13.5 .. 16
    11, 12, 12, 13, 14, 14,    # 16.5 .. 19
    15, 16, 16, 17, 18, 19,    # 19.5 .. 22
    20, 21, 22, 23, 24, 25,    # 22.5 .. 25
    26, 27, 28, 30,            # 25.5 .. 27
])
PS_SCALE = _scale(F(1), [
    3, 3, 3, 4, 4, 4,          # 1 .. 3.5
    4, 5, 5, 5, 6, 6,          # 4 .. 6.5
    7, 7, 7, 8, 8, 9,          # 7 .. 9.5
    9, 10, 11, 11, 12, 13,     # 10 .. 12.5
    14, 14, 15, 16, 17, 18,    # 13 .. 15.5
    19, 21, 22, 23, 25,        # 16 .. 18
])
PM_SCALE = _scale(F(5, 2), [
    4, 4, 5, 5, 6, 6,          # 2.5 .. 5
    7, 7, 8, 8, 9, 9,          # 5.5 .. 8
    10, 11, 12, 13, 13, 15,    # 8.5 .. 11
])
# AP: "0 < indice < 0,5 -> 1" e poi fasce da 0,5 (II.2.5)
AP_SCALE = _scale(F(1, 2), [1, 1, 1, 1, 2, 2, 2, 3, 4, 5, 6, 7, 9])  # 0.5 .. 6.5
AP_BELOW_FIRST = 1

RESOURCE_CAPS = {"PF": (30, 60), "PS": (25, 30), "PM": (15, 25), "AP": (9, 15)}  # (Base max, tetto totale)


def scale_lookup(scale: Tuple[Tuple[F, int], ...], index: F, below_first: Optional[int] = None) -> int:
    """Base dalla scala: soglia piu' alta <= indice. Indice <= 0 -> 0;
    oltre il massimo -> valore finale (II.2.1)."""
    if index <= 0:
        return 0
    if index < scale[0][0]:
        if below_first is not None:
            return below_first
        # Sotto il dominio biologico pubblicato: non dovrebbe accadere con Pilastri >= 1.
        return scale[0][1]
    base = scale[0][1]
    for threshold, value in scale:
        if index >= threshold:
            base = value
        else:
            break
    return base


def index_pf(p: Pillars) -> F:
    return F(p.STR + p.VIT + p.TAG, 2)


def index_ps(p: Pillars) -> F:
    return F(p.EGO + p.CAR, 2)


def index_pm(p: Pillars) -> F:
    return F(p.FAT, 2) + 2


def index_ap(p: Pillars) -> F:
    return F(p.COG + p.INT + p.COO, 8)


def base_pf(p: Pillars) -> int:
    return scale_lookup(PF_SCALE, index_pf(p))


def base_ps(p: Pillars) -> int:
    return scale_lookup(PS_SCALE, index_ps(p))


def base_pm(p: Pillars) -> int:
    return scale_lookup(PM_SCALE, index_pm(p))


def base_pm_caster(p: Pillars, school: Optional[str] = None) -> int:
    """PM con la regola LB2 XVI.4.1: per le Scuole senza FAT nella coppia A/B (SCU-04)
    l'indice usa il migliore fra FAT e il Pilastro A della Scuola."""
    if school and school in SCHOOL_NODES:
        a, b, _ = SCHOOL_NODES[school]
        if "FAT" not in (a, b):
            return scale_lookup(PM_SCALE, F(max(p.FAT, p[a]), 2) + 2)
    return base_pm(p)


def pm_casting_level_bonus(casting_levels_owned: int) -> int:
    """LB2 XVI.4.8: +1 PM massimo per ogni livello di Lancio posseduto (fino a +8; tetto totale 25)."""
    return max(0, min(8, casting_levels_owned))


def new_casting_level_start(previous_level_value: int, cap_new_level: int) -> int:
    """LB2 XVI.3.5: un nuovo livello di Lancio parte dal precedente − 2 (minimo 7, entro il CAP)."""
    return min(cap_new_level, max(7, previous_level_value - 2))


def base_ap(p: Pillars) -> int:
    return scale_lookup(AP_SCALE, index_ap(p), below_first=AP_BELOW_FIRST)


def resource_maximum(resource: str, base: int, direct_modifiers: int = 0) -> int:
    """Massimo = min(tetto totale, max(0, Base + modificatori diretti validi)) (II.2.6)."""
    _, total_cap = RESOURCE_CAPS[resource]
    return min(total_cap, max(0, base + direct_modifiers))


# ---------------------------------------------------------------------------
# Parametri derivati (II.3-II.5)
# ---------------------------------------------------------------------------
def initiative_base(p: Pillars) -> int:
    return (p.COG + p.COO) // 2


def free_movement_m(p: Pillars) -> int:
    """floor((COO+TAG)/4 + 2) m/round."""
    return math.floor(F(p.COO + p.TAG, 4) + 2)


def sustained_speed_kmh(p: Pillars) -> int:
    """Vs = 1 + floor((COO+VIT)/4) km/h."""
    return 1 + (p.COO + p.VIT) // 4


def carry_base_kg(p: Pillars) -> int:
    """floor(STR×TAG/4 + 15) kg."""
    return math.floor(F(p.STR * p.TAG, 4) + 15)


def vision_base_m(p: Pillars) -> int:
    """floor((INT+COG)/2 + 1) m."""
    return math.floor(F(p.INT + p.COG, 2) + 1)


LUX_QUOTA = {0: F(0), 1: F(1, 5), 2: F(2, 5), 3: F(3, 5), 4: F(4, 5), 5: F(1), 6: F(1)}


def effective_vision_m(applicable_vision: int, lux: int) -> int:
    """Raggio effettivo = floor(Visione applicabile × q) (II.4.2)."""
    return math.floor(applicable_vision * LUX_QUOTA[lux])


def passive_perception(p: Pillars) -> int:
    return (p.INT + p.CAR + p.EGO + p.COG) // 4


PERCEPTION_DIFFICULTY = {
    "facile": 7, "poco_evidente": 9, "sottile": 11,
    "molto_sottile": 13, "estremamente_difficile": 15, "eccezionalmente_difficile": 17,
}


def notices_passively(perception: int, difficulty: int) -> bool:
    """Si nota senza tiro se il parametro raggiunge o supera la difficolta' (II.4.3)."""
    return perception >= difficulty


def recovery_per_instance(p: Pillars) -> Dict[str, int]:
    """Istanze di recupero (II.5.1): PF ogni 4 h, PS e PM ogni ora."""
    return {
        "PF": (p.VIT + p.STR) // 6,
        "PS": (p.EGO + p.CAR) // 6,
        "PM": (p.COG + p.FAT) // 6,
    }


RECOVERY_INTERVAL_H = {"PF": 4, "PS": 1, "PM": 1}


def rest_instances(hours_continuous: float) -> Dict[str, int]:
    """Istanze maturate in un periodo continuativo (frazioni incomplete = 0) (II.5.2)."""
    return {k: int(hours_continuous // h) for k, h in RECOVERY_INTERVAL_H.items()}


def knowledge_max_base(permanent: Pillars) -> int:
    """floor((FAT+INT+EGO+COG permanenti)/3); massimo naturale 24."""
    return (permanent.FAT + permanent.INT + permanent.EGO + permanent.COG) // 3


def spell_base(current: Pillars) -> int:
    """floor((FAT+INT+EGO+COG attuali)/8); massimo naturale 9."""
    return (current.FAT + current.INT + current.EGO + current.COG) // 8


# ---------------------------------------------------------------------------
# Corruzione (II.6)
# ---------------------------------------------------------------------------
CORRUPTION_BANDS = (
    # (PC min, PC max, nome, dT, dPS, dPM, dAP)
    (0, 0, "Integro", 0, 0, 0, 0),
    (1, 3, "I Contaminazione", -1, -1, 0, 0),
    (4, 7, "II Alterazione", -2, -2, 0, 0),
    (8, 12, "III Degenerazione", -3, -3, -1, 0),
    (13, 15, "IV Saturazione", -4, -4, -2, -1),
)
PC_MAX = 15


def corruption_band(pc: int) -> Tuple[int, int, str, int, int, int, int]:
    for band in CORRUPTION_BANDS:
        if band[0] <= pc <= band[1]:
            return band
    raise ValueError("PC fuori dominio 0..15")


def add_corruption(pc: int, amount: int) -> Tuple[int, int]:
    """Applica PC: restituisce (nuovo PC, PS diretti persi per eccedenza, max 3) (II.6.4)."""
    new = pc + amount
    if new <= PC_MAX:
        return new, 0
    excess = new - PC_MAX
    return PC_MAX, min(3, excess)


def corruption_exposure_pc(record_amount: int, outcome_is_success: bool, fumble: bool) -> int:
    """Esito della resistenza M-39 (II.6.3): riuscita 0; fallimento = quantita'; Fumble = quantita'+1, max 3."""
    if outcome_is_success:
        return 0
    if fumble:
        return min(3, record_amount + 1)
    return record_amount


# ---------------------------------------------------------------------------
# Riepilogo
# ---------------------------------------------------------------------------
def derived_sheet(p: Pillars) -> Dict[str, object]:
    return {
        "index_PF": index_pf(p), "PF": base_pf(p),
        "index_PS": index_ps(p), "PS": base_ps(p),
        "index_PM": index_pm(p), "PM": base_pm(p),
        "index_AP": index_ap(p), "AP": base_ap(p),
        "initiative": initiative_base(p),
        "movement_m": free_movement_m(p),
        "speed_kmh": sustained_speed_kmh(p),
        "carry_kg": carry_base_kg(p),
        "vision_m": vision_base_m(p),
        "passive_perception": passive_perception(p),
        "knowledge_max": knowledge_max_base(p),
        "spell": spell_base(p),
        "recovery": recovery_per_instance(p),
    }
