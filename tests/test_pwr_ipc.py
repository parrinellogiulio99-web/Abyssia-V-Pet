"""PWR (Cap. IX) e IPC (proposta PWR-2)."""
import json, os
from fractions import Fraction as F
import pytest

from abyssis import pwr
from abyssis.pillars import Pillars
from abyssis.combat import Attack, Combatant, DamageProfile
from abyssis.pressure import (catalog_ipc, encounter_grade, matchup_ratio, reference_combatant,
                              unit_terms, win_probability)

ROOT = os.path.dirname(os.path.dirname(__file__))


def test_tabella_IX_3_2():
    assert [pwr.pillar_contribution(v) for v in (6, 7, 12, 18)] == [0, 21, 36, 54]
    assert pwr.pillar_contribution(6, "PWR2") == 18 and pwr.pillar_contribution(7, "PWR2") == 21
    assert pwr.macro_contribution(F(27, 2)) == F(27, 2) and pwr.macro_contribution(6) == 0


def test_subtotale_359_dei_25_BO():
    arch = json.load(open(os.path.join(ROOT, "data/cap03-04_creazione_macro/archetypes.json"), encoding="utf-8"))
    for a in arch["records"]:
        if "pillars" not in a:
            continue
        m = {x["id"]: x["value"] for x in a["professional"]}
        for s in a["sources"]:
            for x in s["macros"]:
                m[x["id"]] = x["value"]
        assert pwr.intrinsic_subtotal(Pillars.from_array(a["pillars"]), m) == 359, a["id"]
        assert pwr.intrinsic_subtotal(Pillars.from_array(a["pillars"]), m, "PWR2") == 359   # PG invariati


def test_fasce_e_gradi_LB1():
    assert [pwr.band(x) for x in (0, 19.5, 20, 359, 640, 5000)] == ["I", "I", "II", "VI", "VII", "VIII"]
    assert pwr.lb1_encounter_grade(27, 100) == 2 and pwr.lb1_encounter_grade(165, 100) == 16
    assert pwr.lb1_encounter_grade(24, 100) == 1 and pwr.lb1_encounter_grade(10, 0) is None
    assert pwr.reward_pexp(1, 2) == 40 and pwr.reward_pexp(8, 16) == 440


def test_ipc_riferimento():
    R = reference_combatant()
    assert unit_terms(R) == (1.0, 1.0)
    assert catalog_ipc([R]) == pytest.approx(1.0)
    assert catalog_ipc([reference_combatant() for _ in range(4)]) == pytest.approx(16.0)
    assert matchup_ratio([reference_combatant()] * 3, [reference_combatant()] * 3) == pytest.approx(1.0)


def test_ipc_monotonia():
    weak = Combatant("w", "B", 10, 2, 10, [Attack("a", 8, DamageProfile.parse("1D4"))], dodge_target=8)
    strong = Combatant("s", "B", 30, 4, 10, [Attack("a", 13, DamageProfile.parse("2D6"))], pa=2, dodge_target=12)
    assert catalog_ipc([weak]) < 1 < catalog_ipc([strong])
    assert catalog_ipc([weak, weak]) == pytest.approx(4 * catalog_ipc([weak]))


def test_gradi_ipc_e_probabilita():
    assert [encounter_grade(r) for r in (0.1, 0.25, 0.34999, 0.35, 1.0, 1.6499, 1.65, 9)] == [1, 2, 2, 3, 9, 15, 16, 16]
    assert win_probability(1.0, 3.16) == pytest.approx(0.5)
    assert win_probability(0.5, 3.16) > 0.85 and win_probability(2, 3.16) < 0.15
