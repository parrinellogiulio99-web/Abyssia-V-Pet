"""Politiche del Profilo motore (docs/PROFILO_MOTORE.md)."""
import random
from abyssis import profile as PM
from abyssis.combat import Attack, Combatant, DamageProfile, initiative_order


def test_PM01_parita_iniziativa():
    mk = lambda i, coo, cog: Combatant(f"c{i}", "A", 10, 2, 10, [], pillars={"COO": coo, "COG": cog})
    order = initiative_order([mk(1, 9, 9), mk(2, 11, 7), mk(3, 11, 9)], random.Random(0))
    assert [c.id for c in order] == ["c3", "c2", "c1"]


def test_PM03_copertura():
    assert PM.cover_band(0.1) == ("COV-000", 0)
    assert PM.cover_band(0.25) == ("COV-003", -1)
    assert PM.cover_band(0.6) == ("COV-001", -2)
    assert PM.cover_band(0.8) == ("COV-004", -3)
    assert PM.cover_band(1.0) == ("COV-002", None)


def test_PM02_prova_se_incerta():
    assert not PM.must_roll([], False, tactical=True)
    assert PM.must_roll([-1], False, tactical=True)
    assert PM.must_roll([], True, tactical=False)
    assert not PM.must_roll([-2], False, tactical=False)


def test_PM40_rivendita_chiude_il_ciclo():
    # WF-FAS-18: 34,64 Cr di materiali, prezzo 2250 -> rivendita ordinaria 1125
    assert PM.resale_price(2250, self_made=False) == 1125
    assert PM.resale_price(2250, self_made=True, materials_cost=34.64, labour_minutes=600) == 40.64


def test_PM41_negoziazione():
    assert PM.negotiated_price(100, "CRITICAL") == 80
    assert PM.negotiated_price(100, "FAILURE") == 100
    assert PM.negotiated_price(100, "FUMBLE") is None


def test_PM52_durata_fuori_combattimento():
    assert PM.out_of_combat_seconds(1, 2) == 6
    assert PM.out_of_combat_seconds(5, 2) == 18
    assert PM.out_of_combat_seconds(0, 2) == 0


def test_PM30_31():
    assert PM.effort_intensity("corsa") == "E2" and PM.effort_intensity("sconosciuto") == "E1"
    assert [PM.climate_intensity(t) for t in (20, 5, -5, -20, 30, 38, 45)] == [0, 1, 2, 3, 1, 2, 3]
