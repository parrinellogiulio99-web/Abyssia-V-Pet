"""Verifica del Capitolo II: scale delle risorse, parametri derivati, griglie pubblicate."""
from fractions import Fraction as F
import itertools
import pytest

from abyssis import pillars as P
from abyssis.pillars import Pillars


def test_scale_monotone_e_contigue():
    for name, sc in (("PF", P.PF_SCALE), ("PS", P.PS_SCALE), ("PM", P.PM_SCALE), ("AP", P.AP_SCALE)):
        th = [t for t, _ in sc]
        vals = [v for _, v in sc]
        assert all(b - a == F(1, 2) for a, b in zip(th, th[1:])), name
        assert all(b >= a for a, b in zip(vals, vals[1:])), name


def test_domini_dichiarati():
    lo, hi = Pillars(*[1] * 9), Pillars(*[18] * 9)
    assert (P.index_pf(lo), P.index_pf(hi)) == (F(3, 2), 27)         # 1,5 .. 27
    assert (P.index_ps(lo), P.index_ps(hi)) == (1, 18)
    assert (P.index_pm(lo), P.index_pm(hi)) == (F(5, 2), 11)
    assert P.index_ap(hi) == F(27, 4)                                   # 6,75
    assert P.PF_SCALE[0][0] == F(3, 2) and P.PF_SCALE[-1][0] == 27
    assert P.PS_SCALE[0][0] == 1 and P.PS_SCALE[-1][0] == 18
    assert P.PM_SCALE[0][0] == F(5, 2) and P.PM_SCALE[-1][0] == 11
    # Base massime dichiarate
    assert (P.base_pf(hi), P.base_ps(hi), P.base_pm(hi), P.base_ap(hi)) == (30, 25, 15, 9)


def test_ogni_indice_raggiungibile_ha_una_riga():
    """Ogni combinazione di Pilastri 1..18 produce un indice coperto dalla scala."""
    for s in range(3, 55):
        assert P.scale_lookup(P.PF_SCALE, F(s, 2)) > 0
    for s in range(3, 55):  # AP: indici in ottavi
        assert P.scale_lookup(P.AP_SCALE, F(s, 8), P.AP_BELOW_FIRST) >= 1


def test_soglie_e_fasce():
    # indice esattamente sulla soglia usa la nuova fascia; 0,25 sotto resta nella precedente
    assert P.scale_lookup(P.PF_SCALE, F(7)) == 5 and P.scale_lookup(P.PF_SCALE, F(27, 4)) == 4
    assert P.scale_lookup(P.AP_SCALE, F(1, 8), P.AP_BELOW_FIRST) == 1   # 0 < indice < 0,5 -> 1
    assert P.scale_lookup(P.PF_SCALE, F(0)) == 0 and P.scale_lookup(P.PF_SCALE, F(-1)) == 0
    assert P.scale_lookup(P.PF_SCALE, F(40)) == 30                       # oltre il massimo: valore finale


def test_griglia_movimento_e_velocita():
    # II.3.2: somma -> (Movimento, Vs)
    grid = {(14, 15): (5, 4), (16, 19): (6, 5), (20, 23): (7, 6), (24, 27): (8, 7),
            (28, 31): (9, 8), (32, 35): (10, 9), (36, 36): (11, 10)}
    for (a, b), (mov, vs) in grid.items():
        for s in range(a, b + 1):
            coo = min(18, s - 7); other = s - coo
            p = Pillars(COO=coo, TAG=other, VIT=other)
            assert P.free_movement_m(p) == mov
            assert P.sustained_speed_kmh(p) == vs


def test_griglia_spell():
    grid = {(28, 31): 3, (32, 39): 4, (40, 47): 5, (48, 55): 6, (56, 63): 7, (64, 71): 8, (72, 72): 9}
    for (a, b), v in grid.items():
        for s in range(a, b + 1):
            q = [7, 7, 7, 7]
            rest = s - 28
            for i in range(4):
                add = min(11, rest); q[i] += add; rest -= add
            p = Pillars(FAT=q[0], INT=q[1], EGO=q[2], COG=q[3])
            assert P.spell_base(p) == v


def test_massimi_naturali():
    hi = Pillars(*[18] * 9)
    assert P.knowledge_max_base(hi) == 24 and P.spell_base(hi) == 9


def test_istanze_di_riposo():
    assert P.rest_instances(1) == {"PF": 0, "PS": 1, "PM": 1}
    assert P.rest_instances(4) == {"PF": 1, "PS": 4, "PM": 4}
    assert P.rest_instances(8) == {"PF": 2, "PS": 8, "PM": 8}
    assert P.rest_instances(3.9) == {"PF": 0, "PS": 3, "PM": 3}


def test_cap_lancio():
    p = Pillars(FAT=13, INT=12, EGO=11)
    assert P.cap_casting(p, "SCU-01", 1) == 12          # floor(25/2)
    assert P.cap_casting(p, "SCU-01", 8) == 14          # floor(36/3)+2
    top = Pillars(*[18] * 9)
    assert P.cap_casting(top, "SCU-01", 8) == 18        # min(18, 20)
    assert P.cap_macro(Pillars(STR=11, VIT=10), "STR", "VIT") == F(21, 2)
    assert P.max_permanent_value(F(21, 2)) == 10


def test_massimo_risorsa_e_tetti():
    assert P.resource_maximum("PF", 30, 45) == 60
    assert P.resource_maximum("PS", 4, -9) == 0
    assert P.resource_maximum("AP", 9, 10) == 15


def test_corruzione():
    assert P.corruption_band(0)[2] == "Integro"
    assert P.corruption_band(8)[3:] == (-3, -3, -1, 0)
    assert P.add_corruption(14, 3) == (15, 2)
    assert P.add_corruption(15, 6) == (15, 3)            # max 3 PS per evento
    assert P.corruption_exposure_pc(2, False, True) == 3
    assert P.corruption_exposure_pc(3, False, True) == 3  # Fumble: +1 ma massimo 3
    assert P.corruption_exposure_pc(2, True, False) == 0


def test_lux_e_percezione():
    assert P.effective_vision_m(11, 3) == 6               # floor(11*0.6)
    assert P.effective_vision_m(11, 0) == 0
    assert P.notices_passively(11, 11) and not P.notices_passively(10, 11)


def test_personaggio_base_tutti_7():
    s = P.derived_sheet(Pillars())
    assert (s["PF"], s["PS"], s["PM"], s["AP"]) == (7, 7, 7, 2)
    assert (s["initiative"], s["movement_m"], s["speed_kmh"], s["carry_kg"]) == (7, 5, 4, 27)
    assert (s["vision_m"], s["passive_perception"], s["knowledge_max"], s["spell"]) == (8, 7, 9, 3)


def test_salti_della_scala_documentati():
    """Le scale non sono lineari: salti di 2 punti al vertice (scelta di design, non errore)."""
    jumps = {}
    for name, sc in (("PF", P.PF_SCALE), ("PS", P.PS_SCALE), ("PM", P.PM_SCALE), ("AP", P.AP_SCALE)):
        jumps[name] = [(float(t2), v2 - v1) for (t1, v1), (t2, v2) in zip(sc, sc[1:]) if v2 - v1 >= 2]
    assert jumps == {"PF": [(27.0, 2)], "PS": [(16.5, 2), (18.0, 2)],
                     "PM": [(11.0, 2)], "AP": [(6.5, 2)]}
