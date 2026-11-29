"""Profilo motore ufficiale (docs/PROFILO_MOTORE.md).

Ogni decisione che il manuale LB1 affida alla Guida riceve qui un default
deterministico, identificato da un codice PM-xx. Un gioco puo' sovrascrivere
qualunque campo creando un ``EngineProfile`` con valori diversi.
Il manuale da tavolo resta invariato: al tavolo decide la Guida.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, Optional, Sequence, Tuple


@dataclass(frozen=True)
class EngineProfile:
    # --- Prove e combattimento ---
    tiebreak: str = "higher_t"                    # PM-00 / errata E1-01
    initiative_tiebreak: Tuple[str, ...] = ("COO", "COG", "seed")   # PM-01
    roll_only_if_uncertain: str = "modifier_or_hazard"              # PM-02
    cover_thresholds: Tuple[float, float, float] = (0.25, 0.50, 0.75)  # PM-03 quote di sagoma coperta
    grapple_maintain_counts_offensive: bool = False   # PM-05
    escape_counts_offensive: bool = False             # PM-05
    seconds_timers_expire: str = "end_of_subject_turn"  # PM-06
    single_penalty_per_target: bool = True            # PM-07 (XIV.3.1)
    run_phases_per_turn: int = 1                      # PM-08
    nonliving_at_zero_pf: str = "destroyed"           # PM-09
    maintenance_priority: Tuple[str, ...] = ("ACT-M1-SWIM-MNT", "ACT-M1-CLIMB-MNT", "ACT-M8-PRESA-MNT")  # PM-10
    turn_duration_anchor: str = "caster"              # PM-13
    fractional_mds: str = "floor"                     # PM-14
    # --- Progressione e campagna ---
    crit_reward_per_sc_per_scene: int = 1             # PM-20
    erudition_recharge_hours: int = 24                # PM-21 (dall'ultimo uso)
    dossier_max_blocks: int = 2                       # PM-23
    dossier_resume_clock_penalty: int = 1             # PM-23
    untagged_activity_is_stall: bool = True           # PM-24
    dossier_retired_state: bool = True                # PM-25
    reward_presence_fraction: float = 0.5             # PM-27
    # --- Sopravvivenza ---
    water_granularity_l: float = 0.05                 # PM-33
    food_granularity_portion: float = 0.5             # PM-33
    voluntary_sleep_hours: int = 8                    # PM-34
    stabilize_after_bleeding_second_cost: bool = False  # PM-35
    hearing_radius_m: int = 10                        # PM-36
    # --- Economia ---
    resale_cap_self_made: bool = True                 # PM-40
    negotiation_price_delta: Dict[str, float] = field(default_factory=lambda: {
        "CRITICAL": -0.20, "AUTO_SUCCESS": -0.10, "SUCCESS": -0.10, "EQUAL": -0.05,
        "FAILURE": 0.0, "AUTO_FAILURE": 0.0, "FUMBLE": None})   # PM-41: None = rifiuto per 24 h
    markets_cumulative: bool = True                   # PM-42
    # --- Talenti e magia ---
    equivalent_passives_stack: bool = True            # PM-50 (decisione 20: si sommano)
    distinct_phase_min_minutes: int = 10              # PM-51
    # --- PWR e incontri ---
    pwr_scope: str = "full_operational"               # PM-60
    gdr_definition_order: str = "supporting_pwr"      # PM-61


DEFAULT = EngineProfile()


# ---------------------------------------------------------------------------
# Funzioni di supporto per le politiche
# ---------------------------------------------------------------------------
def initiative_key(initiative: int, pillars: Dict[str, int], seed_value: float,
                   profile: EngineProfile = DEFAULT) -> tuple:
    """Chiave d'ordinamento (crescente = agisce prima). PM-01: Iniziativa, poi COO, COG, seme."""
    key = [-initiative]
    for k in profile.initiative_tiebreak:
        key.append(seed_value if k == "seed" else -pillars.get(k, 0))
    return tuple(key)


def cover_band(blocked_fraction: float, profile: EngineProfile = DEFAULT) -> Tuple[str, Optional[int]]:
    """PM-03: quota di sagoma coperta (raycast su punti campione) -> fascia COV e modificatore.
    COV-002 (totale) restituisce None: tiro diretto indisponibile."""
    a, b, c = profile.cover_thresholds
    if blocked_fraction >= 1.0:
        return "COV-002", None
    if blocked_fraction >= c:
        return "COV-004", -3
    if blocked_fraction >= b:
        return "COV-001", -2
    if blocked_fraction >= a:
        return "COV-003", -1
    return "COV-000", 0


def must_roll(active_modifiers: Sequence[int], hazard_on_failure: bool, tactical: bool,
              profile: EngineProfile = DEFAULT) -> bool:
    """PM-02: «prova solo se incerta». Fuori dalla scansione tattica un gesto ordinario riesce;
    in scansione si tira se c'e' un modificatore attivo o un pericolo in caso di fallimento."""
    if profile.roll_only_if_uncertain == "always":
        return True
    if not tactical:
        return hazard_on_failure
    return hazard_on_failure or any(m != 0 for m in active_modifiers)


def out_of_combat_seconds(ap_cost: int, ap_budget: int) -> int:
    """PM-52: durata fuori combattimento di un'azione espressa solo in AP:
    6 s per ogni ciclo AP necessario a pagarla."""
    if ap_cost <= 0:
        return 0
    return 6 * math.ceil(ap_cost / max(1, ap_budget))


def resale_price(list_price: float, self_made: bool, materials_cost: float = 0.0,
                 labour_minutes: float = 0.0, labour_rate_per_min: float = 0.01,
                 profile: EngineProfile = DEFAULT) -> float:
    """PM-40: rivendita ordinaria floor(P/2) (VIII.8.2); per i beni autoprodotti al massimo
    materiali + lavoro, cosi' il ciclo fabbrica-rivendi non genera profitto netto oltre il lavoro."""
    base = math.floor(list_price / 2 * 100) / 100
    if self_made and profile.resale_cap_self_made:
        return min(base, round(materials_cost + labour_minutes * labour_rate_per_min, 2))
    return base


def negotiated_price(list_price: float, outcome_name: str, profile: EngineProfile = DEFAULT) -> Optional[float]:
    """PM-41: effetto dell'esito di negoziazione sul prezzo; None = trattativa rifiutata per 24 h."""
    delta = profile.negotiation_price_delta.get(outcome_name, 0.0)
    if delta is None:
        return None
    return round(list_price * (1 + delta), 2)


def climate_intensity(temp_c: float) -> int:
    """PM-31: intensita' climatica 0-3 dalla temperatura percepita (proposta da validare)."""
    t = temp_c
    if 10 <= t <= 25:
        return 0
    if 0 <= t < 10 or 25 < t <= 32:
        return 1
    if -10 <= t < 0 or 32 < t <= 40:
        return 2
    return 3


EFFORT_BY_TAG = {"riposo": "E0", "veglia": "E0", "marcia_lenta": "E0", "marcia": "E1", "lavoro": "E1",
                 "nuoto": "E2", "corsa": "E2", "combattimento": "E2", "arrampicata": "E2", "trasporto_pesante": "E2"}


def effort_intensity(activity_tag: str) -> str:
    """PM-30: intensita' di sforzo dal tag dell'attivita' (default E1)."""
    return EFFORT_BY_TAG.get(activity_tag, "E1")


def fabrication_target_modifier(fabrication_gate: int) -> int:
    """LB2 XVI.6.4: −floor((Gate di fabbricazione − 11)/2), minimo 0."""
    return -max(0, (fabrication_gate - 11) // 2)


def weapon_ip_bonus(gate: int) -> int:
    """LB2 XVI.6.1: armi di Gate pari +2 IP rispetto al Gate dispari precedente."""
    return 2 if gate % 2 == 0 else 0


def armor_pa(base_class_pa: int, series_gate: int) -> int:
    """LB2 XVI.6.2: serie 15-18 +1 PA nella propria classe."""
    return base_class_pa + (1 if series_gate >= 15 else 0)


WIND_TABLE = {1: ("calmo", 0, 1.0), 2: ("calmo", 0, 1.0), 3: ("moderato", -1, 1.0), 4: ("moderato", -1, 1.0),
              5: ("forte", -2, 2 / 3), 6: ("burrasca", -3, 0.5)}


def wind(d6: int):
    """LB2 XVI.2.4: (condizione, modificatore alla conduzione, moltiplicatore della crociera)."""
    return WIND_TABLE[d6]


MELEE_CATEGORIES_ONE_HAND = ("CAT-M01", "CAT-M02", "CAT-M03", "CAT-M04", "CAT-M05", "CAT-M06", "CAT-M07")
MELEE_CATEGORIES_TWO_HAND = ("CAT-M08", "CAT-M09", "CAT-M10")


def melee_bonus(gate: int, two_handed: bool = False):
    """LB2 XVI.6.8: (bonus al lordo, bonus PEN) delle armi da mischia professionali e comuni."""
    b = 3 if gate <= 16 else 4
    return (2 * b, 1) if two_handed else (b, 0)
