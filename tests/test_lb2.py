"""Regole introdotte dalla revisione LB2 (Capitolo XVI)."""
import random
from abyssis import pillars as P
from abyssis import profile as PM
from abyssis.pillars import Pillars
from abyssis.combat import Attack, Combatant, DamageProfile, perform_attack
import pytest


def test_pm_occulto_XVI_4_1():
    p = Pillars(FAT=7, CAR=13, EGO=12)
    assert P.base_pm(p) == 7                       # LB1: solo FAT
    assert P.base_pm_caster(p, "SCU-04") == 10     # LB2: max(FAT, CAR)/2+2 = 8.5 -> 10
    assert P.base_pm_caster(p, "SCU-01") == 7      # Scuole con FAT nella coppia: invariate


def test_nuovo_lancio_XVI_3_5():
    assert P.new_casting_level_start(12, 14) == 10
    assert P.new_casting_level_start(8, 14) == 7
    assert P.new_casting_level_start(16, 13) == 13


def test_fabbricazione_armi_armature_XVI_6():
    assert [PM.fabrication_target_modifier(g) for g in (9, 11, 12, 13, 15, 17)] == [0, 0, 0, -1, -2, -3]
    assert PM.weapon_ip_bonus(12) == 2 and PM.weapon_ip_bonus(13) == 0
    assert PM.armor_pa(3, 15) == 4 and PM.armor_pa(1, 14) == 1


def test_vento_e_passivi():
    assert PM.wind(1)[1] == 0 and PM.wind(6)[2] == 0.5
    assert PM.DEFAULT.equivalent_passives_stack is True


def test_pm_degli_incantesimi_in_scontro():
    rng = random.Random(0)
    mage = Combatant("m", "A", 7, 3, 10, [Attack("Dardo", 10, DamageProfile.parse("1D4+1"), pm_cost=2)])
    mage.pm = 3
    tgt = Combatant("t", "B", 50, 0, 5, [])
    mage.enter_combat(); tgt.enter_combat(); mage.start_turn()
    perform_attack(mage, mage.attacks[0], tgt, rng, 1)
    assert mage.pm == 1
    with pytest.raises(RuntimeError):
        perform_attack(mage, mage.attacks[0], tgt, rng, 1)


def test_ranghi_di_minaccia_XVI_9():
    from abyssis.pressure import apply_threat_rank, catalog_ipc
    base = Combatant("c", "B", 20, 3, 10, [Attack("a", 12, DamageProfile.parse("2D6"))], pa=1, dodge_target=11)
    v = apply_threat_rank(base, 1)
    assert (v.pf_max, v.ap_budget, v.attacks[0].target, v.dodge_target, v.attacks[0].damage.bonus) == (30, 4, 14, 13, 2)
    ipcs = [catalog_ipc([apply_threat_rank(base, r)]) for r in range(4)]
    assert ipcs == sorted(ipcs) and ipcs[1] / ipcs[0] > 2


def test_pm_per_livello_di_lancio_XVI_4_8():
    assert [P.pm_casting_level_bonus(n) for n in (0, 1, 3, 8, 10)] == [0, 1, 3, 8, 8]


def test_bonus_mischia_XVI_6_8():
    assert PM.melee_bonus(12) == (3, 0) and PM.melee_bonus(17) == (4, 0)
    assert PM.melee_bonus(16, True) == (6, 1) and PM.melee_bonus(18, True) == (8, 1)


def test_pg_di_riferimento_e_progressione():
    from abyssis.reference_pg import reference_pc, reference_party, _cap_target
    from abyssis.pressure import catalog_ipc
    ipcs = [catalog_ipc(reference_party(g)) for g in (1, 9, 17, 25, 33)]
    assert ipcs == sorted(ipcs)                                   # l'IPC cresce con il Grado
    t, d = _cap_target(21, DamageProfile.parse("1D6"))
    assert t == 18 and d.bonus == 3                               # XVI.6.9
    c = reference_pc("lanciatore", 33)
    assert c.pm <= 25 and max(a.target for a in c.attacks) <= 18
