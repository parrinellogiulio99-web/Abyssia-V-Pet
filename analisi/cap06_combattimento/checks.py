# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap06_combattimento')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
# -*- coding: utf-8 -*-
"""checks.py - C_cap06 (Capitolo VI Combattimento, LB1). Solo stdlib.
Uso: python3 -I checks.py [--emit-grid] [--verbose]
 --emit-grid  scrive data/hit_probability_grid.json (griglia esatta Target 6-16, Dadi Estesi -III..+III)
Riferimenti esterni usati SOLO come dati di verifica (non regole del Cap. VI):
 - Cap. II (scale PF/PS/PM/AP, formule Iniziativa/Movimento/Vs/Visione/PP/SPELL/Carico/recuperi) e nodi Macro di IV;
 - Controllo/probabilities.json (revisione precedente) per confronto delle frazioni VI.15.1.
"""
import json, os, sys, math
from fractions import Fraction as F
from itertools import product
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = DATA_DIR
SP = FONTI
PROB_JSON = os.path.join(SP, 'controllo_LB1', "probabilities.json")
VERBOSE = "--verbose" in sys.argv

def load(n):
    with open(os.path.join(DATA, n), encoding="utf-8") as f:
        return json.load(f)

ACT, TAB, CON, ALL = (load(n) for n in ("actions.json", "combat_tables.json", "conditions_combat.json", "allies_catalog.json"))

RES = {"pass": 0, "fail": 0}
FAILS = []
def ok(cond, label, detail=""):
    if cond:
        RES["pass"] += 1
        if VERBOSE: print("  PASS", label)
    else:
        RES["fail"] += 1
        FAILS.append(f"{label} {detail}")
        print("  FAIL", label, detail)

def section(t): print("\n== " + t)
def fl(x): return math.floor(x)
def pct2(fr): return round(float(fr) * 100 + 1e-12, 2)

# ------------------------------------------------------------ riferimenti Cap. II / IV (solo verifica)
PF_SCALE = [(1.5,3),(2,3),(2.5,3),(3,3),(3.5,3),(4,3),(4.5,4),(5,4),(5.5,4),(6,4),(6.5,4),(7,5),(7.5,5),(8,5),(8.5,5),(9,6),(9.5,6),(10,6),
            (10.5,7),(11,7),(11.5,7),(12,7),(12.5,8),(13,8),(13.5,9),(14,9),(14.5,9),(15,10),(15.5,10),(16,11),(16.5,11),(17,12),(17.5,12),(18,13),
            (18.5,14),(19,14),(19.5,15),(20,16),(20.5,16),(21,17),(21.5,18),(22,19),(22.5,20),(23,21),(23.5,22),(24,23),(24.5,24),(25,25),(25.5,26),(26,27),(26.5,28),(27,30)]
PS_SCALE = [(1,3),(1.5,3),(2,3),(2.5,4),(3,4),(3.5,4),(4,4),(4.5,5),(5,5),(5.5,5),(6,6),(6.5,6),(7,7),(7.5,7),(8,7),(8.5,8),(9,8),(9.5,9),(10,9),(10.5,10),
            (11,11),(11.5,11),(12,12),(12.5,13),(13,14),(13.5,14),(14,15),(14.5,16),(15,17),(15.5,18),(16,19),(16.5,21),(17,22),(17.5,23),(18,25)]
PM_SCALE = [(2.5,4),(3,4),(3.5,5),(4,5),(4.5,6),(5,6),(5.5,7),(6,7),(6.5,8),(7,8),(7.5,9),(8,9),(8.5,10),(9,11),(9.5,12),(10,13),(10.5,13),(11,15)]
AP_SCALE = [(0.0001,1),(0.5,1),(1,1),(1.5,1),(2,1),(2.5,2),(3,2),(3.5,2),(4,3),(4.5,4),(5,5),(5.5,6),(6,7),(6.5,9)]
def scale(tab, idx):
    if idx <= 0: return 0
    b = tab[0][1] if idx >= tab[0][0] else tab[0][1]
    for t, v in tab:
        if idx >= t: b = v
    return b
STR, COO, TAG, VIT, FAT, INT, EGO, CAR, COG = range(9)
PIL = {"STR": STR, "COO": COO, "TAG": TAG, "VIT": VIT, "FAT": FAT, "INT": INT, "EGO": EGO, "CAR": CAR, "COG": COG}
def derived(p):
    return dict(PF=scale(PF_SCALE, F(p[STR] + p[VIT] + p[TAG], 2)), PS=scale(PS_SCALE, F(p[EGO] + p[CAR], 2)), PM=scale(PM_SCALE, F(p[FAT], 2) + 2),
                AP=scale(AP_SCALE, F(p[COG] + p[INT] + p[COO], 8)), INI=fl(F(p[COG] + p[COO], 2)), MOV=fl(F(p[COO] + p[TAG], 4) + 2),
                VS=1 + fl(F(p[COO] + p[VIT], 4)), VIS=fl(F(p[INT] + p[COG], 2) + 1), PP=fl(F(p[INT] + p[CAR] + p[EGO] + p[COG], 4)),
                SPELL=fl(F(p[FAT] + p[INT] + p[EGO] + p[COG], 8)), LOAD=fl(F(p[STR] * p[TAG], 4) + 15),
                RPF=fl(F(p[VIT] + p[STR], 6)), RPS=fl(F(p[EGO] + p[CAR], 6)), RPM=fl(F(p[COG] + p[FAT], 6)))
NODES = {"M-1":"STR+VIT","M-2":"STR+COG","M-3":"VIT+COG","M-4":"STR+TAG","M-5":"STR+VIT","M-6":"TAG+STR","M-7":"STR+COO","M-8":"TAG+STR","M-9":"COG+VIT",
 "M-10":"VIT+INT","M-11":"INT+COG","M-12":"INT+COG","M-13":"COG+EGO","M-14":"INT+VIT","M-15":"INT+COO","M-16":"COG+EGO","M-17":"INT+EGO","M-18":"COG+CAR",
 "M-19":"COG+EGO","M-20":"COG+VIT","M-21":"COG+CAR","M-22":"INT+STR","M-23":"INT+COG","M-24":"INT+EGO","M-25":"COO+STR","M-26":"COO+VIT","M-27":"COO+INT",
 "M-28":"COO+TAG","M-29":"COO+COG","M-30":"COO+INT","M-31":"COO+INT","M-32":"COO+INT","M-33":"COO+COG","M-34":"COO+COG","M-35":"COO+INT","M-36":"COO+INT",
 "M-37":"CAR+COG","M-38":"CAR+INT","M-39":"EGO+FAT","M-40":"EGO+CAR","M-41":"CAR+VIT","M-42":"EGO+CAR","M-43":"CAR+INT","M-44":"CAR+COO","M-45":"CAR+STR",
 "M-46":"CAR+INT","M-47":"CAR+COG","M-48":"FAT+COG","M-49":"FAT+CAR","M-50":"FAT+EGO","M-51":"FAT+INT","M-52":"FAT+VIT","M-53":"FAT+INT"}
def cap(p, m):
    a, b = NODES[m].split("+"); return F(p[PIL[a]] + p[PIL[b]], 2)

# ------------------------------------------------------------ motore prove (I.2-I.3) e VI.4.3
@lru_cache(None)
def dist(G):
    """Distribuzione esatta di R con grado netto G in -3..+3 (I.2.2)."""
    n = 3 + abs(G); d = {}
    for r in product(range(1, 7), repeat=n):
        s = sorted(r); k = s[:3] if G > 0 else (s[-3:] if G < 0 else s)
        d[sum(k)] = d.get(sum(k), 0) + 1
    return {R: F(c, 6 ** n) for R, c in d.items()}
CRIT, SUCC, EQUAL, FAIL, FUMB = 1, 3, 4, 5, 7   # gerarchia I.3.2 (2=Succ.Aut., 6=Fall.Aut.)
def outcome(R, T, crit=(3,)):
    if R in crit: return (CRIT, max(0, T - R), R)
    if R == 18: return (FUMB, None, R)
    if R < T: return (SUCC, T - R, R)
    if R == T: return (EQUAL, 0, R)
    return (FAIL, T - R, R)
def prevails(a, d):
    """True se a prevale su d (I.3.2-3); parità persistente => False (favorisce il Difensore, VI.4.3)."""
    if a[0] != d[0]: return a[0] < d[0]
    if a[1] is not None and d[1] is not None and a[1] != d[1]: return a[1] > d[1]
    if a[2] is not None and d[2] is not None and a[2] != d[2]: return a[2] < d[2]
    return False
@lru_cache(None)
def p_hit(Ta, Td=None, Ga=0, crit=(3,), Gd=0):
    p = F(0)
    for Ra, pa in dist(Ga).items():
        a = outcome(Ra, Ta, crit)
        if a[0] not in (CRIT, SUCC, EQUAL): continue
        if Td is None: p += pa; continue
        for Rd, pd in dist(Gd).items():
            if prevails(a, outcome(Rd, Td)): p += pa * pd
    return p

def pool(spec, flat=0):
    d = {flat: F(1)}
    for n, s in spec:
        for _ in range(n):
            nd = {}
            for k, v in d.items():
                for f_ in range(1, s + 1): nd[k + f_] = nd.get(k + f_, 0) + v * F(1, s)
            d = nd
    return d
def net_after_pa(gross, PA, PEN):
    pe = max(0, PA - PEN); return max(0, gross - min(pe, gross // 2))
def net_dist(spec, PA, PEN, flat=0):
    o = {}
    for g, p in pool(spec, flat).items():
        n = net_after_pa(g, PA, PEN); o[n] = o.get(n, 0) + p
    return o
def mean(d): return sum(k * v for k, v in d.items())

# ============================================================ 1. Movimento
section("VI.3 Movimento")
seq = [1 if i % 2 == 0 else 2 for i in range(200)]
for N in range(0, 101):
    ok(sum(seq[:N]) == fl(F(3 * N, 2)), f"diag cumulativa N={N}") if N in (0, 1, 2, 3, 4, 5, 10, 99, 100) else None
ok(all(sum(seq[:N]) == fl(F(3 * N, 2)) for N in range(201)), "diag cumulativa floor(3N/2) per N=0..200")
ok(all(fl(F(3 * (K + N), 2)) - fl(F(3 * K, 2)) == sum(seq[K:K + N]) for K in range(40) for N in range(40)), "diag incrementale K,N in 0..39")
for r in TAB["terrain_step_costs"]["rows"]:
    base = {"ortogonale": 1, "diagonale_dispari": 1, "diagonale_pari": 2}[r["step"]]
    ok(r["ordinary_m"] == base and r["difficult_m"] == 2 * base, f"terreno {r['step']}")
for r in TAB["movement_purchase"]["rows"]:
    ok(all(math.ceil(E / 2) == r["ap"] for E in range(r["E_min"], r["E_max"] + 1)) and r["quota_m"] == 2 * r["ap"], f"acquisto metri E={r['E_min']}-{r['E_max']}")
# Distanza convenzionale = costo minimo del percorso libero con diagonali alterne (Dijkstra con stato parità K)
import heapq
def min_cost(dx, dy):
    start = (0, 0, 0); best = {start: 0}; pq = [(0, start)]
    while pq:
        c, (x, y, k) = heapq.heappop(pq)
        if (x, y) == (dx, dy): return c
        if c > best.get((x, y, k), 1e9): continue
        for sx, sy in ((1,0),(0,1),(1,1),(-1,0),(0,-1),(1,-1),(-1,1),(-1,-1)):
            nx, ny = x + sx, y + sy
            if not (-1 <= nx <= dx + 1 and -1 <= ny <= dy + 1): continue
            if sx and sy: nc, nk = c + (1 if k == 0 else 2), 1 - k
            else: nc, nk = c + 1, k
            if nc < best.get((nx, ny, nk), 1e9):
                best[(nx, ny, nk)] = nc; heapq.heappush(pq, (nc, (nx, ny, nk)))
ok(all(min_cost(dx, dy) == max(dx, dy) + min(dx, dy) // 2 for dx in range(0, 11) for dy in range(0, 11)),
   "VI.3.3 distanza = costo minimo percorso libero (K=0), dx,dy<=10")
# Salti
for r in TAB["jump"]["rows"]:
    c = r["cap_bio_m1"]; run = fl(F(c, 2))
    ok(r["long_run_m"] == run and r["long_standing_m"] == fl(F(run, 2)) and r["ledge_m"] == fl(F(c, 8)), f"VI.3.10 griglia salti CAP {c}")
ok(fl(F(15, 2) / 2) == 3 and fl(F(fl(F(15, 2) / 2), 2)) == 1, "salto con CAP 7,5 (mezzi punti): rincorsa 3, fermo 1")

# ============================================================ 2. Danno
section("VI.6 Danno, PA, PEN, strutture")
for r in TAB["damage"]["grid"]:
    pe = max(0, r["PA"] - r["PEN"]); ab = min(pe, r["gross"] // 2)
    ok((pe, ab, max(0, r["gross"] - ab)) == (r["PA_eff"], r["abs"], r["after"]), f"griglia danno lordo {r['gross']} PA {r['PA']} PEN {r['PEN']}")
ok(all(net_after_pa(g, pa, pen) >= (g + 1) // 2 for g in range(0, 60) for pa in range(0, 20) for pen in range(0, 10)),
   "VI.6.1 netto >= ceil(lordo/2) (un lordo positivo non è annullato dalla sola PA)")
ok(all(net_after_pa(g, pa, pen) >= 1 for g in range(1, 60) for pa in range(0, 30) for pen in range(0, 5)), "lordo>0 => netto>0")
for r in TAB["vehicle_incidents"]["rows"]:
    ok(r["ip_lost"] == fl(F(r["gross_per_occupant"], 2)), f"VI.14.6 incidente grado {r['grade']}: IP = floor(lordo/2) (coerente con VI.6.5 a PA 0)")

# ============================================================ 3. Cadute, coperture, mezzi
section("VI.8 / VI.14 tabelle")
for r in TAB["falls"]["rows"]:
    H = r["H_m"]; g = 2 * max(0, H - 1); Hc = max(0, H - 2); gc = 2 * max(0, Hc - 1)
    ok((g, gc) == (r["gross"], r["gross_controlled"]) and (r["prone_from_impact"] == "evitabile") == (H <= 2), f"VI.8.4 caduta H={H}")
cov = {r["id"]: r["target"] for r in TAB["cover"]["rows"]}
for r in TAB["distance_cover"]["rows"]:
    c = cov[r["id"]]
    ok((c is None and r["within_R"] is None and r["R_to_M"] is None) or (r["within_R"] == c and r["R_to_M"] == c - 2), f"VI.8.2 p=r+c {r['id']}")
ok(all(fl(F(5 * v, 3)) == fl(F(v * 1000 * 6, 3600)) for v in range(0, 301)), "VI.14.3 B_crociera = floor(5v/3) = metri in 6 s")
def integ(I, Imax): return "full" if I > Imax // 3 else ("half" if I >= 1 else "out")
ok([integ(i, 6) for i in range(6, -1, -1)] == ["full"] * 4 + ["half"] * 2 + ["out"], "VI.14.5 fasce IP per Imax 6 = 6-3 / 2-1 / 0 (coerente con VI.16.9.4)")
ok(max(0, 1) == 1 and max(1, fl(F(1, 2))) == 1 and max(1, fl(F(13, 2))) == 6, "VI.8.6 capacità apnea max(1,floor(VIT/2)) (VIT 1 ->1, 13 ->6)")

# ============================================================ 4. VI.15.1 probabilità
section("VI.15.1 probabilità del singolo colpo (enumerazione esatta)")
dts = TAB["hit_single_VI_15_1"]["defense_targets"]
for r in TAB["hit_single_VI_15_1"]["rows"]:
    t = r["attack_target"]
    ok(pct2(p_hit(t)) == r["no_defense"], f"T{t} senza Difesa", f"calc {pct2(p_hit(t))} vs {r['no_defense']}")
    for d, v in zip(dts, r["vs_defense"]):
        ok(pct2(p_hit(t, d)) == v, f"T{t} vs D{d}", f"calc {pct2(p_hit(t, d))} vs {v}")
if os.path.exists(PROB_JSON):
    pj = json.load(open(PROB_JSON, encoding="utf-8"))
    n = 0
    for c in pj["checks"]:
        if c["name"].startswith("hit_") and c.get("details"):
            _, a, d, _g = c["name"].split("_")
            ok(F(c["details"][0]) == p_hit(int(a), int(d)) * 100, f"Controllo/probabilities.json {c['name']} frazione esatta",
               f"{c['details'][0]} vs {p_hit(int(a), int(d)) * 100}"); n += 1
    print(f"  confrontate {n} frazioni con Controllo/probabilities.json")
else:
    print("  (Controllo/probabilities.json non trovato: confronto saltato)")

section("VI.15.2 Dadi Estesi ed espansioni critiche")
for r in TAB["extended_VI_15_2"]["rows"]:
    G = r["G"]
    for key, cr in (("hit_cr3", (3,)), ("hit_cr3_4", (3, 4)), ("hit_cr3_5", (3, 4, 5))):
        ok(pct2(p_hit(12, 12, G, cr)) == r[key], f"{r['config']} {key}", f"calc {pct2(p_hit(12, 12, G, cr))} vs {r[key]}")
    ok(pct2(dist(G).get(3, 0)) == r["natural_3"], f"{r['config']} Critico naturale 3")
ok(p_hit(12, 12, -3, (3, 4, 5)) > p_hit(12, 12, -3, (3,)), "Svantaggio III: CR 3-5 > CR 3 anche se entrambi stampati 8,79% (arrotondamento)")

# ============================================================ 5. VI.15.3 danno medio e cicli
section("VI.15.3 danno medio e costo di ciclo (PA 3)")
wref = TAB["weapon_ref_VIII"]
def cycle_ap(profile):
    base = profile.replace(" raffica", ""); w = wref[base]
    if profile.endswith("raffica"):
        n = w["capacity"] // w["burst_rounds"]; return F(n * w["burst_ap"] + w["mag_swap_ap"], n)
    if "capacity" in w: return F(w["capacity"] * w["attack_ap"] + w["mag_swap_ap"], w["capacity"])
    return F(w["attack_ap"] + w.get("reload_ap_per_shot", 0))
for r in TAB["damage_cycle_VI_15_3"]["rows"]:
    m = mean(net_dist([tuple(x) for x in r["dice"]], 3, r["PEN"]))
    apc = cycle_ap(r["profile"])
    ok(round(float(m), 3) == r["net_mean"], f"{r['profile']} netto medio", f"calc {float(m):.4f} vs {r['net_mean']}")
    ok(apc == F(r["ap_cycle"]), f"{r['profile']} AP medi ciclo", f"calc {apc} vs {r['ap_cycle']}")
    ok(round(float(m / apc), 3) == r["net_per_ap"], f"{r['profile']} netto per AP", f"calc {float(m / apc):.4f} vs {r['net_per_ap']}")

section("VI.15.4 quota offensiva e PF persi (enumerazione esatta)")
hD, hN = p_hit(15, 15), p_hit(15)
def cycle(n_act, n_def, spec, pf=30):
    nd = net_dist(spec, 3, 2); st = {0: F(1)}
    for i in range(n_act):
        ph = hD if i < n_def else hN; ns = {}
        for lost, p in st.items():
            if lost >= pf: ns[lost] = ns.get(lost, 0) + p; continue
            ns[lost] = ns.get(lost, 0) + p * (1 - ph)
            for dmg, q in nd.items():
                L = min(pf, lost + dmg); ns[L] = ns.get(L, 0) + p * ph * q
        st = ns
    return mean(st), st.get(pf, F(0))
for r in TAB["cycle_VI_15_4"]["rows"]:
    apA = 2 if r["ap_attacker"] == 2 else 9
    cost = 1 if r["mode"] == "Singoli" else 2
    n_act = min(3, apA // cost)
    ok(n_act == r["actions"], f"azioni AP{r['ap_attacker']} {r['mode']}")
    n_def = min(n_act, r["ap_defender"])
    m, z = cycle(n_act, n_def, [(1, 10)] if cost == 1 else [(3, 4)])
    ok(round(float(m), 3) == r["pf_lost_mean"] and pct2(z) == r["zero_pf_pct"], f"AP{r['ap_attacker']}/D{r['ap_defender']} {r['mode']}",
       f"calc {float(m):.4f}, {pct2(z)} vs {r['pf_lost_mean']}, {r['zero_pf_pct']}")
ok(max(net_dist([(1, 10)], 3, 2)) * 3 == 27 and max(net_dist([(3, 4)], 3, 2)) * 3 == 33, "max 27 netti (3 singoli) e 33 (3 raffiche)")
ok(cycle_ap("WF-FAS-18 raffica") == F(7, 3) and 20 - 6 * 3 == 2, "raffica 7/3 presuppone di scartare 2 cartucce residue (20 = 6x3 + 2)")

section("VI.15.5 / VI.2.1 primo budget")
def first_turn_ap(budget, surprised, spent): return max(0, budget - (1 if surprised else 0) - spent)
ex = TAB["example_VI_15_5"]
ok(first_turn_ap(ex["B_budget"], False, ex["B_defenses"]) == ex["B_first_turn_AP_expected"], "esempio VI.15.5: B arriva al primo turno con 0 AP")
ok(first_turn_ap(1, True, 0) == 0 and first_turn_ap(0, True, 0) == 0, "sorpresa: -1 con minimo zero")

# ============================================================ 6. Griglia Target 6-16 con Dadi Estesi
section("Griglia esatta P(colpire) Target 6-16, Attacco con G -3..+3, Difesa 3D6")
grid = {}
for G in range(-3, 4):
    for ta in range(6, 17):
        grid[(G, ta, None)] = p_hit(ta, None, G)
        for td in range(6, 17): grid[(G, ta, td)] = p_hit(ta, td, G)
mono_a = all(grid[(G, ta, td)] <= grid[(G, ta + 1, td)] for G in range(-3, 4) for ta in range(6, 16) for td in [None] + list(range(6, 17)))
mono_d = all(grid[(G, ta, td)] >= grid[(G, ta, td + 1)] for G in range(-3, 4) for ta in range(6, 17) for td in range(6, 16))
mono_g = all(grid[(G, ta, td)] <= grid[(G + 1, ta, td)] for G in range(-3, 3) for ta in range(6, 17) for td in [None] + list(range(6, 17)))
dom = all(grid[(G, ta, td)] <= grid[(G, ta, None)] for G in range(-3, 4) for ta in range(6, 17) for td in range(6, 17))
ok(mono_a, "monotonia crescente nel Target d'Attacco"); ok(mono_d, "monotonia decrescente nel Target di Difesa")
ok(mono_g, "monotonia crescente nel Vantaggio dell'Attacco"); ok(dom, "difendersi non aumenta mai la probabilità di essere colpiti")
ok(all(grid[(0, t, t)] < F(1, 2) for t in range(6, 17)), "a Target pari la parità favorisce il Difensore (P<50%)")
flatD = [(G, ta, td) for G in range(-3, 4) for ta in range(4, 18) for td in range(4, 17) if p_hit(ta, td, G) == p_hit(ta, td + 1, G)]
flatA = [(G, ta, td) for G in range(-3, 4) for ta in range(4, 17) for td in range(4, 18) if p_hit(ta, td, G) == p_hit(ta + 1, td, G)]
ok(len(flatD) == 91 and {td - ta for _, ta, td in flatD} == {0},
   "[anomalia di design] P(Ta,Td=Ta) == P(Ta,Td=Ta+1) per ogni Ta 4..17 e G: +1 alla Difesa da Td=Ta è inefficace", f"{len(flatD)}")
ok(not flatA, "nessun piatto analogo per +1 all'Attacco (asimmetria)")
print("  G=0  Att\\Dif   none " + " ".join(f"{d:>6}" for d in range(6, 17)))
for ta in range(6, 17):
    print(f"        T{ta:>2}  {pct2(grid[(0, ta, None)]):6.2f} " + " ".join(f"{pct2(grid[(0, ta, td)]):6.2f}" for td in range(6, 17)))
if "--emit-grid" in sys.argv:
    out = {"_meta": {"source": "Calcolo esatto (I.2-I.3, VI.4.3) - dati DERIVATI, non trascritti", "attack_targets": list(range(6, 17)), "defense_targets": [None] + list(range(6, 17)),
                     "G_attack": list(range(-3, 4)), "defense_dice": "3D6 (G=0)", "crit": "solo R=3", "format": "frazione esatta + percentuale 4 decimali"},
           "rows": [{"G": G, "attack_target": ta, "defense_target": td, "p": str(grid[(G, ta, td)]), "pct": round(float(grid[(G, ta, td)]) * 100, 4)}
                    for (G, ta, td) in sorted(grid, key=lambda k: (k[0], k[1], -1 if k[2] is None else k[2]))]}
    with open(os.path.join(DATA, "hit_probability_grid.json"), "w", encoding="utf-8") as f: json.dump(out, f, ensure_ascii=False, indent=0)
    print("  scritto data/hit_probability_grid.json")

# ============================================================ 7. Catalogo VI.16
section("VI.16 conteggi")
for k, v in ALL["_meta"]["declared_counts"].items():
    ok(ALL["_meta"]["counts"][k] == v, f"conteggio {k}", f"{ALL['_meta']['counts'][k]} vs {v}")

section("VI.16.2/16.8 famigli: derivati, Macro, PWR, Carico")
for f_ in ALL["familiars"]:
    p = f_["pillars"]; d = derived(p); lab = f_["id"]
    ok((d["PF"], d["PS"]) == (f_["PF"], f_["PS"]), f"{lab} PF/PS da II.2", f"calc {d['PF']}/{d['PS']}")
    ok(d["AP"] == f_["ap_nominal"], f"{lab} AP nominali = AP Base II.2.5", f"calc {d['AP']}")
    ok(d["INI"] == f_["auto_ini"], f"{lab} Iniziativa autonoma II.3.1", f"calc {d['INI']}")
    ok(d["MOV"] == f_["move_m"], f"{lab} Movimento II.3.2", f"calc {d['MOV']}")
    ok(p[TAG] == f_["TAG"], f"{lab} TAG coerente con array")
    ok(abs(f_["load_kg"] - f_["mass_kg"] / 4) < 1e-9, f"{lab} Carico utile = massa/4")
    exp = [min(6, fl(cap(p, m))) for m in ALL["familiar_common"]["macro_ids"]]
    ok(exp == f_["macro"], f"{lab} Macro = min(6, floor(CAP)) (regola Custom VI.16.5)", f"calc {exp}")
    ok(3 * sum(x for x in p if x >= 7) + sum(x for x in f_["macro"] if x >= 7) == f_["auto_pwr"], f"{lab} PWR autonomo")
pact = {g["grade"]: g["tag_max"] for g in ALL["pact_grades_VI_16_5"]}
ok(all(f_["TAG"] <= pact[1] for f_ in ALL["familiars"] if f_["id"] != "FAM-CAN"), "Corvo/Gatto/Ratto/Serpe/Rospo entro TAG Patto I")
ok(min(g for g, t in pact.items() if t >= 6) == 4, "Cane (TAG 6) richiede Patto IV")
ok(all(pact[g] <= pact[g + 1] for g in range(1, 8)), "TAG massimo Patto non decrescente")
ok(all(a["pm"] < b["pm"] for a, b in zip(ALL["pact_grades_VI_16_5"], ALL["pact_grades_VI_16_5"][1:])), "PM Patto crescenti")

section("VI.16.3-4 evocazioni")
for b in ALL["evo_bodies"]:
    p = b["pillars"]; d = derived(p); lab = f"Corpo 0{b['body']}"
    ok((d["PF"], d["PS"], d["AP"], d["INI"], d["MOV"]) == (b["PF"], b["PS"], b["ap_nominal"], b["ini_nominal"], b["move_m"]), f"{lab} PF/PS/AP/Ini/Mov da II",
       f"calc {(d['PF'], d['PS'], d['AP'], d['INI'], d['MOV'])}")
    ok(d["LOAD"] == b["load_kg"], f"{lab} Carico utile = Carico Base II.3.3", f"calc {d['LOAD']}")
    exp = [fl(cap(p, m)) for m in ALL["evo_common"]["macro_ids"]]
    ok(exp == b["macro"], f"{lab} Macro = floor(CAP) (nessun tetto 6)", f"calc {exp}")
rg = ALL["recall_grades_VI_16_4"]
ok([r["cap_magic_min"] for r in rg] == list(range(11, 19)), "richiami: CAP magico 11..18")
ok([r["body"] for r in rg] == [1, 1, 2, 2, 3, 4, 4, 5], "richiami: corpo 04 entra al VI, 05 all'VIII, VII riusa 04")
ok(all(a["pm"] < b["pm"] for a, b in zip(rg, rg[1:])) and all(a["duration_min"] <= b["duration_min"] for a, b in zip(rg, rg[1:])), "richiami: PM crescenti, durate non decrescenti")
L = ALL["pwr_lines_VI_16_6"]
ok(L["pwr_per_grade"] * (L["principal_grades"] + L["local_grades"]) == L["declared_total"], "VI.16.6 linea principale+locale = 65 PWR")

section("VI.16.7 PNG civili")
for n in ALL["npcs"]:
    p = n["pillars"]; d = derived(p); lab = n["id"]
    for k_json, k_calc in (("PF","PF"),("PS","PS"),("PM","PM"),("AP","AP"),("initiative","INI"),("move_m","MOV"),("vs_kmh","VS"),("vision_m","VIS"),("PP","PP"),("SPELL","SPELL"),("load_kg","LOAD")):
        ok(n[k_json] == d[k_calc], f"{lab} {k_json} da II", f"calc {d[k_calc]} vs {n[k_json]}")
    pw = n["pwr"]; ps = 3 * sum(x for x in p if x >= 7); ms = sum(v for v in n["macros"].values() if v >= 7)
    ok((ps, ms, ps + ms, ps + ms + pw["E"]) == (pw["pillars"], pw["macro"], pw["I"], pw["total"]), f"{lab} PWR", f"calc {(ps, ms, ps + ms, ps + ms + pw['E'])}")
    ok(round(100 * pw["I"] / pw["total"], 2) == pw["quota_I_pct"] and abs(pw["quota_I_pct"] + pw["quota_E_pct"] - 100) < 1e-9, f"{lab} quote I/E")
    bad = {m: (v, float(cap(p, m))) for m, v in n["macros"].items() if v > cap(p, m)}
    ok(not bad, f"{lab} Macro <= CAP del nodo", f"{bad}")
    ok(all(v <= 11 for v in n["macros"].values()) and all(x <= 11 for x in p), f"{lab} valori entro 11 (limite di creazione II.1.2)")

section("VI.16.9 cavalcature")
for c in ALL["mounts"]:
    p = c["pillars"]; d = derived(p); lab = c["id"]
    for k_json, k_calc in (("PF","PF"),("PS","PS"),("PM","PM"),("AP","AP"),("initiative","INI"),("move_m","MOV"),("vs_kmh","VS"),("vision_m","VIS"),("PP","PP"),("SPELL","SPELL")):
        ok(c[k_json] == d[k_calc], f"{lab} {k_json} da II", f"calc {d[k_calc]} vs {c[k_json]}")
    ok((c["recovery"]["PF_per_4h"], c["recovery"]["PS_per_h"], c["recovery"]["PM_per_h"]) == (d["RPF"], d["RPS"], d["RPM"]), f"{lab} recuperi II.5.1")
    ok(c["C_kg"] == c["mass_kg"] / 4, f"{lab} C = massa/4")
    ok(abs(c["water_hot_L_24h"] - 1.5 * c["water_L_24h"]) < 1e-9, f"{lab} acqua intensa = L24/16*24 = 1,5*L24")
    ok(10 <= p[TAG] <= 15, f"{lab} TAG in 10-15")
    ps = 3 * sum(x for x in p if x >= 7); ms = sum(v for v in c["macros"].values() if v >= 7)
    ok((ps, ms, ps + ms) == (c["pwr"]["pillars"], c["pwr"]["macro"], c["pwr"]["I"]), f"{lab} PWR corpo nudo", f"calc {(ps, ms, ps + ms)}")
    bad = {m: (v, float(cap(p, m))) for m, v in c["macros"].items() if v > cap(p, m)}
    ok(not bad, f"{lab} Macro native <= CAP", f"{bad}")
    ok(c["kick"]["value"] == c["macros"]["M-5"] and c["dodge"]["value"] == c["macros"]["M-31"], f"{lab} calcio/Schivata = Macro native")
mounts = {c["id"]: c for c in ALL["mounts"]}
for s in ALL["mount_setups_VI_16_9_4"]:
    c = mounts[s["cav"]]; lab = f"{s['cav']} {s['mode']}"
    if s["mode"] in ("Monta", "Basto"):
        ok(abs(s["cap_kg"] - (c["C_kg"] - s["harness_kg"])) < 1e-9, f"{lab} capienza = C - finimenti")
        ok(s["total"] == c["pwr"]["I"] + s["E"], f"{lab} PWR totale = I + E")
    else:
        ok(s["harness_kg"] <= c["C_kg"] and s["vehicle_kg"] + s["cargo_kg"] == s["vehicle_loaded_max_kg"] <= c["T_kg"], f"{lab} FIN entro C; veicolo carico entro T")
        ok(s["total"] == c["pwr"]["I"] + s["E_cav"] + s["E_vcl"], f"{lab} somma corpo e dotazioni")
mb = {s["cav"]: {} for s in ALL["mount_setups_VI_16_9_4"]}
for s in ALL["mount_setups_VI_16_9_4"]: mb[s["cav"]][s["mode"]] = s
ok(len({round(v["Monta"]["price_cr"] - v["Basto"]["price_cr"], 2) for v in mb.values()}) == 1, "prezzo monta - basto costante (8 Cr) per tutti i CAV")
for t in ALL["trailer_performance"]:
    c = mounts[t["cav"]]
    ok(t["move_full"] == fl(F(c["move_m"] * 3, 4)) and t["move_low"] == fl(F(c["move_m"] * 3, 8)), f"{t['cav']} movimento assetto tiro")
    ok(t["vs_full"] == c["vs_kmh"] * 3 / 4 and t["vs_low"] == c["vs_kmh"] * 3 / 8, f"{t['cav']} Vs assetto tiro (frazione esatta)")
bar = ALL["bardings"]; deltas = {"BAR-001": set(), "BAR-002": set()}
for b in ALL["barding_combos_VI_16_9_5"]:
    v = mb[b["cav"]]; m = bar[b["bar"]]; lab = f"{b['cav']}+{b['bar']}"
    ok(abs(b["monta_cap"] - (v["Monta"]["cap_kg"] - m["mass_kg"])) < 1e-9 and abs(b["basto_cap"] - (v["Basto"]["cap_kg"] - m["mass_kg"])) < 1e-9, f"{lab} capienze ridotte della massa BAR")
    ok(b["monta_pwr"] == v["Monta"]["total"] + m["pwr"] and b["basto_pwr"] == v["Basto"]["total"] + m["pwr"], f"{lab} PWR = assetto + PWR BAR")
    deltas[b["bar"]].add(round(b["monta_cr"] - v["Monta"]["price_cr"], 2)); deltas[b["bar"]].add(round(b["basto_cr"] - v["Basto"]["price_cr"], 2))
    if "tiro_pwr" in b:
        ok(b["tiro_pwr"] == v["Tiro"]["total"] + m["pwr"] and b["tiro_body_kg"] == v["Tiro"]["harness_kg"] + m["mass_kg"] <= mounts[b["cav"]]["C_kg"], f"{lab} tiro: PWR e massa sul corpo")
        deltas[b["bar"]].add(round(b["tiro_cr"] - v["Tiro"]["price_cr"], 2))
ok(deltas["BAR-001"] == {30.0} and deltas["BAR-002"] == {60.0}, "sovrapprezzo BAR costante (30 / 60 Cr) in tutti gli assetti", f"{deltas}")

# ============================================================ 8. Condizioni e azioni
section("Condizioni e azioni: conteggi e riferimenti")
ids = [c["id"] for c in CON["conditions"]]
exp_ids = [f"COND-{i:03d}" for i in list(range(1, 11)) + list(range(18, 23))]
ok(sorted(ids) == exp_ids, "VI.9.9: 15 COND definite nel Cap. VI (001-010, 018-022)")
aids = [a["id"] for a in ACT["actions"]]
ok(len(aids) == len(set(aids)), "ID azioni unici")
ok(all(a["id"].startswith("SYN-") == a["id_synthetic"] for a in ACT["actions"]), "ID sintetici marcati")
ok(all(a["ap_cost"] is None or (isinstance(a["ap_cost"], int) and a["ap_cost"] >= 0) for a in ACT["actions"]), "costi AP interi non negativi o None")
ok(all(a["ap_cost"] == 0 for a in ACT["actions"] if a["kind"] == "imposed_test"), "prove imposte a 0 AP (VI.2.3)")
ok(all(a["window"] == "reaction" for a in ACT["actions"] if a["kind"] == "reaction"), "reazioni con finestra reaction")
txt = json.dumps(ACT, ensure_ascii=False) + json.dumps(TAB, ensure_ascii=False)
import re
refs = set(re.findall(r"COND-0\d\d", txt))
ok(refs <= set(ids) | {f"COND-{i:03d}" for i in range(11, 18)}, "riferimenti COND nelle azioni/tabelle risolti", f"{refs - set(ids)}")
offensive = [a["id"] for a in ACT["actions"] if a["offensive_quota"] is True]
amb = [a["id"] for a in ACT["actions"] if a["offensive_quota"] == "ambiguous"]
print(f"  azioni: {len(aids)} (offensive {len(offensive)}, quota ambigua {len(amb)}: {amb})")
ok(TAB["run"]["R_m"] / 1 > 2, "Correre (4 m/AP) domina l'acquisto (2 m/AP) quando applicabile [nota di design]")

# ============================================================ riepilogo
print(f"\nRIEPILOGO: {RES['pass']} asserzioni superate, {RES['fail']} fallite")
if FAILS:
    print("Fallite:"); [print(" -", x) for x in FAILS]
sys.exit(1 if RES["fail"] else 0)
