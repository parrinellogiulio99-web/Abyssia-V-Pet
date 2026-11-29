"""Verifica del Capitolo I contro le tabelle e gli esempi pubblicati in LB1."""
from fractions import Fraction as F
import random
import pytest

from abyssis import dice
from abyssis.resolution import (Outcome, Modifier, anti_stacking, classify, combine, compare,
                                contest_distribution, outcome_distribution, resolve,
                                result_from_R, success_probability, CheckResult)

# I.7.1 frequenze su 216
FREQ = {3: 1, 4: 3, 5: 6, 6: 10, 7: 15, 8: 21, 9: 25, 10: 27,
        11: 27, 12: 25, 13: 21, 14: 15, 15: 10, 16: 6, 17: 3, 18: 1}

# I.7.2 combinazioni riuscite per Target 3..18
SUCC = {3: 1, 4: 4, 5: 10, 6: 20, 7: 35, 8: 56, 9: 81, 10: 108, 11: 135, 12: 160,
        13: 181, 14: 196, 15: 206, 16: 212, 17: 215, 18: 215}

# I.7.4 Target 11 con Dadi Estesi (percentuali al centesimo)
EXT_T11 = {-3: "12.98", -2: "22.54", -1: "38.35", 0: "62.50", 1: "82.48", 2: "92.05", 3: "96.41"}


def pct(fr):
    return f"{float(fr) * 100:.2f}"


def test_frequenze_3d6():
    assert dice.combinations_3d6() == FREQ
    assert sum(FREQ.values()) == 216


@pytest.mark.parametrize("T", range(3, 19))
def test_scala_probabilita_ordinarie(T):
    assert success_probability(T, 0) * 216 == SUCC[T]


def test_target_fuori_scala():
    # Nessun limite universale a T (I.1.4): T=2 riesce solo col Critico, T=30 fallisce solo col Fumble.
    assert success_probability(2, 0) == F(1, 216)
    assert success_probability(30, 0) == F(215, 216)
    assert success_probability(-5, 0) == F(1, 216)


@pytest.mark.parametrize("G,expected", EXT_T11.items())
def test_dadi_estesi_target_11(G, expected):
    assert pct(success_probability(11, G)) == expected


def test_automatici():
    assert outcome_distribution(11, 4) == {Outcome.AUTO_SUCCESS: 1}
    assert outcome_distribution(11, 7) == {Outcome.AUTO_SUCCESS: 1}
    assert outcome_distribution(11, -4) == {Outcome.AUTO_FAILURE: 1}
    r = resolve(11, 4)
    assert r.R is None and r.mds is None  # nessun R o MdS fittizio (I.2.3)


def test_espansioni_critiche():
    # I.7.5: 1, 4, 10 su 216
    for cmax, n in ((3, 1), (4, 4), (5, 10)):
        d = outcome_distribution(3, 0, crit_max=cmax)
        assert d[Outcome.CRITICAL] * 216 == n
    with pytest.raises(ValueError):
        classify(6, 10, crit_max=6)


def test_esiti_e_margine():
    assert classify(3, 2) == (Outcome.CRITICAL, 0)        # MdS critico protetto max(0, T-R)
    assert classify(3, 10) == (Outcome.CRITICAL, 7)
    assert classify(18, 25) == (Outcome.FUMBLE, None)     # Fumble anche con T > 18
    assert classify(9, 10) == (Outcome.SUCCESS, 1)
    assert classify(10, 10) == (Outcome.EQUAL, 0)
    assert classify(12, 10) == (Outcome.FAILURE, -2)
    # Target frazionario: niente Equal, probabilita' = parte intera (I.7.6)
    assert classify(13, F(27, 2))[0] == Outcome.SUCCESS
    assert success_probability(F(27, 2)) == success_probability(13)
    assert Outcome.EQUAL not in outcome_distribution(F(27, 2))


def test_target_17_18_equivalenti():
    assert success_probability(17) == success_probability(18) == F(215, 216)


def test_gerarchia_contrapposte():
    crit = result_from_R(3, 2)
    succ = result_from_R(5, 15)
    assert compare(crit, succ) == 1                     # categoria prima del MdS
    auto = CheckResult(Outcome.AUTO_SUCCESS, 10, 4)
    assert compare(crit, auto) == 1 and compare(auto, succ) == 1
    a, b = result_from_R(8, 12), result_from_R(7, 10)   # MdS 4 vs 3
    assert compare(a, b) == 1
    a, b = result_from_R(8, 11), result_from_R(9, 12)   # MdS pari 3
    assert compare(a, b, "lb1") == 1                    # LB1: vince R piu' basso (= Target piu' basso)
    assert compare(a, b) == -1                          # D1: vince il Target piu' alto
    assert compare(result_from_R(8, 11), result_from_R(8, 11)) == 0
    a, b = result_from_R(12, 10), result_from_R(14, 13)  # fallimenti: -2 vs -1 -> b
    assert compare(a, b) == -1
    f1, f2 = result_from_R(18, 10), result_from_R(18, 14)
    assert compare(f1, f2) == 0                          # due Fumble pari
    a1 = CheckResult(Outcome.AUTO_SUCCESS, 10, 4)
    assert compare(a1, CheckResult(Outcome.AUTO_SUCCESS, 12, 5)) == 0


def test_contest_distribution_simmetria():
    d = contest_distribution(10, 0, 10, 0)
    assert d[1] == d[-1]
    assert sum(d.values()) == 1


def test_anti_stacking():
    mods = [Modifier(2, "luce"), Modifier(1, "luce"), Modifier(-1, "ferita"), Modifier(-3, "ferita"),
            Modifier(1, "assist"), Modifier(1, "talentoX", stackable=True), Modifier(1, "talentoX", stackable=True)]
    assert anti_stacking(mods) == 2 - 3 + 1 + 2


def test_combinate():
    a, b = result_from_R(9, 12), result_from_R(12, 11)       # ΣT 23, ΣR 21
    c = combine([a, b])
    assert c.outcome == Outcome.SUCCESS and c.mds == 1 and c.n == 2
    c = combine([result_from_R(3, 8), result_from_R(14, 10)])  # ΣT 18 ΣR 17 + Critico -> Critico
    assert c.outcome == Outcome.CRITICAL and c.mds == 0
    c = combine([result_from_R(3, 8), result_from_R(16, 10)])  # ΣR 19 > 18: il Critico non salva
    assert c.outcome == Outcome.FAILURE and c.mds == -1
    c = combine([result_from_R(3, 8), result_from_R(14, 10)], simultaneous=False)
    assert c.outcome == Outcome.SUCCESS                         # procedurale: niente promozione
    c = combine([result_from_R(18, 10), result_from_R(5, 10)])
    assert c.blocked and c.mds is None
    auto = CheckResult(Outcome.AUTO_SUCCESS, 10, 4)
    c = combine([auto, result_from_R(11, 10)])
    assert c.n == 1 and c.outcome == Outcome.FAILURE and c.mds == -1
    assert combine([auto, auto]).outcome == Outcome.AUTO_SUCCESS
    # floor con negativi: (21-24)/2 = -1.5 -> -2
    assert combine([result_from_R(12, 11), result_from_R(12, 10)]).mds == -2


def test_rng_iniettabile_deterministico():
    r1 = [resolve(10, g, random.Random(42)).R for g in (-3, 0, 3)]
    r2 = [resolve(10, g, random.Random(42)).R for g in (-3, 0, 3)]
    assert r1 == r2


def test_monte_carlo_coerente_con_esatto():
    rng = random.Random(7)
    for G in (-2, 0, 2):
        n = 40000
        hits = sum(resolve(11, G, rng).success for _ in range(n))
        assert abs(hits / n - float(success_probability(11, G))) < 0.01
