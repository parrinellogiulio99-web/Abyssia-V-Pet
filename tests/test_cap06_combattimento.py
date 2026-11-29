"""Verifica del modulo di combattimento contro le matrici pubblicate VI.15 e le griglie VI.6/VI.8."""
import json, os, random
from fractions import Fraction as F
import pytest

from abyssis.combat import (Attack, Combatant, DamageProfile, expected_net_damage, fall_gross,
                            hit_probability, net_damage, run_battle, structural_net)

ROOT = os.path.dirname(os.path.dirname(__file__))
T = json.load(open(os.path.join(ROOT, "data", "cap06_combattimento", "combat_tables.json"), encoding="utf-8"))


def pct(x):
    return round(float(x) * 100, 2)


def test_VI_15_1_colpo_singolo():
    tab = T["hit_single_VI_15_1"]
    for row in tab["rows"]:
        Ta = row["attack_target"]
        assert pct(hit_probability(Ta)) == row["no_defense"]
        for Td, v in zip(tab["defense_targets"], row["vs_defense"]):
            assert pct(hit_probability(Ta, Td, tiebreak='lb1')) == v, (Ta, Td)


def test_VI_15_2_dadi_estesi_e_critici():
    for row in T["extended_VI_15_2"]["rows"]:
        G = row["G"]
        assert pct(hit_probability(12, 12, Ga=G, crit_a=3, tiebreak='lb1')) == row["hit_cr3"]
        assert pct(hit_probability(12, 12, Ga=G, crit_a=4, tiebreak='lb1')) == row["hit_cr3_4"]
        assert pct(hit_probability(12, 12, Ga=G, crit_a=5, tiebreak='lb1')) == row["hit_cr3_5"]


def test_VI_15_3_danno_netto_medio_PA3():
    for row in T["damage_cycle_VI_15_3"]["rows"]:
        (n, s), = row["dice"]
        prof = DamageProfile(((n, s),), 0, row["PEN"])
        assert round(float(expected_net_damage(prof, 3)), 3) == pytest.approx(row["net_mean"], abs=0.0006)


def _cycle(n_actions, n_def, prof, Ta=15, Td=15, pf=30, pa=3):
    """PF persi attesi e P(0 PF) esatti: il difensore difende i primi n_def attacchi."""
    dist = {0: F(1)}
    netd = {}
    for g, p in prof.gross_distribution().items():
        nd = net_damage(g, pa, prof.pen)
        netd[nd] = netd.get(nd, F(0)) + p
    for i in range(n_actions):
        ph = hit_probability(Ta, Td if i < n_def else None, tiebreak='lb1')
        new = {}
        for lost, p in dist.items():
            if lost >= pf:
                new[lost] = new.get(lost, F(0)) + p
                continue
            new[lost] = new.get(lost, F(0)) + p * (1 - ph)
            for d, q in netd.items():
                k = min(pf, lost + d)
                new[k] = new.get(k, F(0)) + p * ph * q
        dist = new
    return sum(k * p for k, p in dist.items()), dist.get(pf, F(0))


def test_VI_15_4_cicli_offensivi():
    single = DamageProfile(((1, 10),), 0, 2)
    burst = DamageProfile(((3, 4),), 0, 2)
    for row in T["cycle_VI_15_4"]["rows"]:
        prof = single if row["mode"] == "Singoli" else burst
        cost_def = row["ap_defender"]
        n_def = min(row["actions"], cost_def)
        mean, zero = _cycle(row["actions"], n_def, prof)
        assert round(float(mean), 3) == pytest.approx(row["pf_lost_mean"], abs=0.0006), row
        assert pct(zero) == row["zero_pf_pct"], row


def test_griglia_danno_VI_6_2():
    assert net_damage(2, 3, 0) == 1
    assert net_damage(5, 3, 1) == 3
    assert net_damage(5, 3, 3) == 5
    assert net_damage(5, 3, 5) == 5
    for g in range(1, 40):
        for pa in range(0, 16):
            assert net_damage(g, pa) >= (g + 1) // 2      # la PA non annulla mai oltre la meta'
    assert structural_net(7, 3, 1) == (5, 2)


def test_cadute_VI_8_4():
    assert [fall_gross(h) for h in (1, 2, 3, 4, 5, 10)] == [0, 2, 4, 6, 8, 18]
    assert [fall_gross(h, True) for h in (1, 2, 3, 4, 5, 10)] == [0, 0, 0, 2, 4, 14]


def test_anomalia_VI_01_difesa_piu_uno_inutile_a_target_pari():
    """P(colpo | Td = Ta) == P(colpo | Td = Ta+1): conseguenza dello spareggio 'R piu' basso'."""
    for Ta in range(6, 17):
        for G in range(-3, 4):
            assert hit_probability(Ta, Ta, Ga=G, tiebreak="lb1") == hit_probability(Ta, Ta + 1, Ga=G, tiebreak="lb1")


def test_decisione_D1_target_piu_alto_corregge_VI_01():
    """Con lo spareggio D1 un +1 alla Difesa riduce sempre la probabilita' di colpo."""
    for Ta in range(6, 17):
        for G in range(-3, 4):
            assert hit_probability(Ta, Ta + 1, Ga=G) < hit_probability(Ta, Ta, Ga=G)
            # a Target pari i margini pari sono stallo -> Difensore: identico alla regola LB1
            assert hit_probability(Ta, Ta, Ga=G) == hit_probability(Ta, Ta, Ga=G, tiebreak="lb1")
    for Ta in range(4, 19):
        for Td in range(4, 19):
            if Td < 18:
                assert hit_probability(Ta, Td + 1) <= hit_probability(Ta, Td)   # monotonia in Td
            if Ta < 17:
                assert hit_probability(Ta + 1, Td) >= hit_probability(Ta, Td)   # monotonia in Ta


def test_difesa_non_aumenta_mai_il_colpo():
    for Ta in range(4, 19):
        for Td in range(4, 19):
            assert hit_probability(Ta, Td) <= hit_probability(Ta)


def _pg(side, i, T=12, D=12, pf=10, ap=3, pa=1, dmg="1D8"):
    return Combatant(f"{side}{i}", side, pf, ap, 10, [Attack("arma", T, DamageProfile.parse(dmg, pen=0))],
                     pa=pa, dodge_target=D)


def test_economia_AP_e_quota():
    rng = random.Random(1)
    a = _pg("A", 1, ap=9); b = _pg("B", 1, pf=200, ap=0)
    a.enter_combat(); b.enter_combat(); a.start_turn()
    from abyssis.combat import perform_attack, OFFENSIVE_QUOTA
    for _ in range(OFFENSIVE_QUOTA):
        perform_attack(a, a.attacks[0], b, rng, 1)
    with pytest.raises(RuntimeError):
        perform_attack(a, a.attacks[0], b, rng, 1)        # quota 3 anche con 6 AP residui
    assert a.ap_left == 6
    a.start_turn(); assert a.ap_left == 9 and a.offensive_used == 0   # rinnovo, residui scartati


def test_zero_pf_instabilita_morte():
    c = _pg("A", 1, pf=5)
    c.take_damage(7, current_round=1)
    assert c.pf == 0 and c.unconscious and c.instability == 3       # eccedenza ignorata
    c.end_round(1); assert c.instability == 3                        # non nel round di applicazione
    c.end_round(2); assert c.instability == 2
    c.stabilize(); c.end_round(3); assert c.instability == 2
    c.take_damage(1, 3); assert c.instability == 2 and not c.stabilized   # stabilizzato: torna a 2
    c.take_damage(1, 3); c.take_damage(1, 3); assert c.dead


def test_sorpresa():
    c = _pg("A", 1, ap=3); c.surprised = True
    c.enter_combat(); assert not c.can_react()
    c.start_turn(); assert c.ap_left == 2


def test_scontro_simmetrico_equo():
    rng = random.Random(3)
    wins = {"A": 0, "B": 0, None: 0}
    for _ in range(600):
        team = [_pg("A", i) for i in range(2)] + [_pg("B", i) for i in range(2)]
        wins[run_battle(team, rng)["winner"]] += 1
    assert abs(wins["A"] - wins["B"]) < 90
