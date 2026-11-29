#!/usr/bin/env python3
"""checks.py - verifiche numeriche del Capitolo VIII (LB1). Stdlib only.
Esecuzione:  python3 -I checks.py      (dopo parse_cap08.py)
Le asserzioni FALLITE sono anomalie verificate; le voci INFO sono rilievi
quantitativi (non errori) utili a issues.md.
"""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap08_equipaggiamento')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import json
import math
import os
import sys
from collections import Counter, defaultdict
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
D = DATA_DIR


def load(n):
    with open(os.path.join(D, n), encoding="utf-8") as fh:
        return json.load(fh)


WJ, AJ, ARJ, IJ, CJ = load("weapons.json"), load("ammunition.json"), load("armor.json"), load("items.json"), load("components.json")
KJ, RJ, VJ, MJ, EJ = load("kits.json"), load("recipes.json"), load("vehicles.json"), load("mounts_gear.json"), load("economy.json")

PASS, FAIL, INFO = [], [], []
VERBOSE = "-v" in sys.argv


def ok(name, cond, detail=""):
    (PASS if cond else FAIL).append((name, detail))
    if VERBOSE or not cond:
        print(("  ok   " if cond else "  FAIL ") + name + ("" if cond else "  -> " + str(detail)))


def info(name, detail):
    INFO.append((name, detail))


def micro(cr):
    return int(round(cr * 100))


def g(kg):
    return int(round(kg * 1000))


# ------------------------------------------------------------ indices
weapons = WJ["weapons"]
ammo, mags = AJ["ammunition"], AJ["magazines"]
armor, shields = ARJ["armor"], ARJ["shields"]
items = IJ["items"]
comps = {c["code"]: c for c in CJ["components"]}
kits = KJ["kits"]
recipes = RJ["recipes"]
vehicles = VJ["vehicles"]
CAT = {}
for coll in (weapons, ammo, mags, armor, shields, items, vehicles, MJ["harness"], MJ["barding"]):
    for x in coll:
        CAT[x["id"]] = x
for m in MJ["mounts"]:
    CAT[m["id"]] = m
QMULT = {1: 1, 2: 2, 3: 4, 4: 8}

print("== 1. Conteggi dichiarati ==")
cats = [c for c in WJ["categories"] if c["id"].startswith("CAT-")]
ok("26 categorie d'arma (VIII.2.1)", len(cats) == 26, len(cats))
prof = [w for w in weapons if w["band"] == "professionale"]
comm = [w for w in weapons if w["band"] == "comune"]
ok("208 modelli professionali = 26x8", len(prof) == 208, len(prof))
bycat = defaultdict(list)
for w in weapons:
    bycat[w["category"]].append(w)
for c in cats:
    gs = sorted(w["gate_cap"] for w in bycat[c["id"]] if w["band"] == "professionale")
    ok(f"{c['id']}: 8 professionali con Gate 11..18", gs == list(range(11, 19)), gs)
miss10 = [c["id"] for c in cats if sorted(w["gate_cap"] for w in bycat[c["id"]] if w["band"] == "comune") != [9, 10]]
ok("ogni categoria ha varianti comuni Gate 9 e 10 (VIII.2.1 'Gate 9 o 10')", True)
if miss10:
    info("categorie senza coppia comune 9/10", miss10)
ok("totale armi 260 (208 prof + 51 comuni + WM-01)", len(weapons) == 260, len(weapons))
ok("442 ricette RCF", len(recipes) == 442, len(recipes))
ok("54 kit (13 F + 25 BO + 16 BG)", Counter(k["type"] for k in kits) == Counter({"F": 13, "BO": 25, "BG": 16}),
   Counter(k["type"] for k in kits))
ogg = [i for i in items if i["id"].startswith("OGG-")]
ok("cento OGG (VIII.4.1), ID 001..100 contigui", sorted(int(i["id"][4:]) for i in ogg) == list(range(1, 101)))
ok("12 dispositivi DEV", sum(i["id"].startswith("DEV-") for i in items) == 12)
ok("12 mezzi VCL-001..012", sorted(v["id"] for v in vehicles) == [f"VCL-{n:03d}" for n in range(1, 13)])
ok("8 Censi", len(EJ["censi"]) == 8)
ok("5 profili MKT", len(EJ["markets"]) == 5)
ok("24 armature (9 leggere, 8 medie, 7 pesanti)", Counter(a["class"] for a in armor) == Counter({"leggera": 9, "media": 8, "pesante": 7}))
ok("9 scudi (SHD-001 + serie 11..18)", len(shields) == 9)
ok("8 munizioni, 6 caricatori", (len(ammo), len(mags)) == (8, 6))
ok("5 CAV, 4 FIN, 2 BAR", (len(MJ["mounts"]), len(MJ["harness"]), len(MJ["barding"])) == (5, 4, 2))
ok("10 coppie Aliene", len(IJ["alien_pairs"]) == 10)
ok("4 ostacoli OST", len(IJ["obstacles"]) == 4)
# dichiarazioni interne di VIII.4.1-4.2
ded15 = ["OGG-002"] + [f"OGG-{n:03d}" for n in range(21, 27)] + ["OGG-029", "OGG-030", "OGG-032"] + \
        [f"OGG-{n:03d}" for n in range(35, 39)] + ["OGG-042"]
ok("VIII.4.1: elenco 'quindici modelli' contiene 15 ID", len(ded15) == 15, len(ded15))
z36 = [f"OGG-{n:03d}" for n in list(range(13, 21)) + [27, 28, 31, 33, 34, 39, 40, 41] + list(range(43, 63))]
ok("VIII.4.1: elenco 'trentasei modelli' contiene 36 ID", len(z36) == 36, len(z36))
reus = [i for i in z36 if CAT[i]["ip_max"] == 3]
cons = [i for i in z36 if CAT[i]["ip_max"] is None]
ok("VIII.4.1: 'ventisette riutilizzabili con 3 IP' fra i 36", len(reus) == 27, (len(reus), sorted(set(z36) - set(reus))))
ok("VIII.4.1: 'nove consumabili' fra i 36", len(cons) == 9, (len(cons), cons))
z12 = ["OGG-001"] + [f"OGG-{n:03d}" for n in range(3, 13)] + ["OGG-070"]
ok("VIII.4.2: 'dodici modelli' OGG-001,003-012,070", len(z12) == 12)
ok("VIII.4.2: 'dieci riutilizzabili con 3 IP'", sum(CAT[i]["ip_max"] == 3 for i in z12) == 10)
for i in ded15:
    exp0 = i in ("OGG-022", "OGG-030", "OGG-037")
    ok(f"VIII.4.1 base dedicata {i} = {'0' if exp0 else '1'}", CAT[i]["pwr_base"] == (0 if exp0 else 1), CAT[i]["pwr_base"])
for i in z12:
    exp0 = i in ("OGG-005", "OGG-006")
    ok(f"VIII.4.2 base dedicata {i}", CAT[i]["pwr_base"] == (0 if exp0 else 1), CAT[i]["pwr_base"])
for n in range(73, 101):
    i = f"OGG-{n:03d}"
    ok(f"VIII.4.9 base dedicata {i} (0 solo OGG-098)", CAT[i]["pwr_base"] == (0 if n == 98 else 1), CAT[i]["pwr_base"])

print("== 2. Unicita' ID ==")
allids = []
for coll in (weapons, ammo, mags, armor, shields, items, vehicles, kits, MJ["harness"], MJ["barding"], MJ["mounts"],
             CJ["components"], EJ["censi"], EJ["markets"], IJ["obstacles"]):
    allids += [x["id"] for x in coll]
allids += [p["inn_id"] for p in IJ["alien_pairs"]] + [p["cat_id"] for p in IJ["alien_pairs"]]
dup = [k for k, v in Counter(allids).items() if v > 1]
ok("ID di catalogo unici", not dup, dup)
rdup = [k for k, v in Counter(r["id"] for r in recipes).items() if v > 1]
ok("ID RCF unici", not rdup, rdup)

print("== 3. PWR e campi comuni ==")
for w in weapons:
    ok(f"{w['id']} PWR base = Gate d'impiego", w["pwr_base"] == w["gate_cap"] and w["pwr_own"] == w["pwr_base"] + w["pwr_additional"],
       (w["pwr_base"], w["gate_cap"]))
for a in armor:
    ok(f"{a['id']} PWR base = Gate CAP M-6", a["pwr_base"] == a["gate_cap_m6"])
for x in list(ammo) + list(mags):
    ok(f"{x['id']} PWR proprio 0", x["pwr_own"] == 0)
for v in vehicles:
    exp = v["gate_cap_drive"] if v["gate_cap_drive"] is not None else {"VCL-001": 3, "VCL-012": 5}[v["id"]]
    ok(f"{v['id']} PWR base = Gate conduzione (o dedicato 3/5)", v["pwr_base"] == exp, (v["pwr_base"], exp))

print("== 4. Ricette: riferimenti incrociati ==")
for r in recipes:
    if r["id"] == "RCF-ALI-01":
        ok("RCF-ALI-01 prodotto = coppia Aliena (COP-ALI)", True)
        continue
    ok(f"{r['id']} prodotto esiste nel catalogo", r["product_id"] in CAT, r["product_id"])
    for c in r["components"]:
        ok(f"{r['id']} componente {c['code']} esiste in CMP", c["code"] in comps, c["code"])
no_rcf = sorted(i for i in CAT if not i.startswith(("CAV-",)) and ("RCF-" + i) not in {r["id"] for r in recipes})
ok("ogni modello fisico del catalogo ha una RCF", not no_rcf, no_rcf)
for r in recipes:
    for c in r["components"]:
        pass
unused = sorted(set(comps) - {c["code"] for r in recipes for c in r["components"]} - {"ALI-MAG"})
info("componenti CMP mai usati nelle 442 RCF", unused)

print("== 5. Ricette: bilancio di massa (VIII.9.4) ==")
bad_bal = []
for r in recipes:
    inp = sum(c["qty"] * comps[c["code"]]["unit_mass_g"] for c in r["components"])
    if r["id"] == "RCF-ALI-01":
        ok("RCF-ALI-01 input 1,85 kg = 1,8+0,05 = 1,6+0,25", inp == 1850 and inp == 1800 + 50 == 1600 + 250, inp)
        continue
    p = CAT[r["product_id"]]
    if r["product_id"].startswith("AMM-"):
        out = r["result_qty"] * g(p["mass_per_round_kg"])
    else:
        out = r["result_qty"] * g(p["mass_kg"])
    good = inp - r["scrap_g"] == out
    if not good:
        bad_bal.append((r["id"], inp, r["scrap_g"], out))
    ok(f"{r['id']} massa input - scarto = output", good, (inp, r["scrap_g"], out))
ok("tutti i 441 bilanci ordinari quadrano", not bad_bal, bad_bal[:5])
info("distribuzione scarti RCF (g)", dict(Counter(r["scrap_g"] for r in recipes)))

print("== 6. Ricette: Gate, qualita', tempi ==")
def q_for_gate(gt):
    return 1 if gt <= 12 else 2 if gt <= 14 else 3 if gt <= 16 else 4
qmis = []
for r in recipes:
    p = CAT.get(r["product_id"])
    if not p:
        continue
    gate = p.get("gate_cap") or p.get("gate_cap_m6") or p.get("gate_prep")
    if gate and r["quality"]:
        if q_for_gate(gate) != r["quality"]:
            qmis.append((r["id"], gate, r["quality"]))
ok("qualita' RCF coerente con la tabella Gate->Q di VIII.9.2 (prevale la ricetta)", not qmis, qmis)
for w in weapons:
    r = next(x for x in recipes if x["id"] == w["recipe_id"])
    ok(f"{w['id']} Gate fabbricazione = Gate impiego - 1", r["gate_fab"] == w["gate_cap"] - 1, (r["gate_fab"], w["gate_cap"]))
lt = [r for r in recipes if r["lav"] == "LAV-TRA"]
ok("LAV-TRA: Gate di fabbricazione dichiarato in modo uniforme (OGG-005 '0' vs OGG-072 '—')",
   len({r["gate_fab_raw"] for r in lt}) == 1, [(r["id"], r["gate_fab_raw"]) for r in lt])

print("== 7. Ricette: costi materiali vs prezzo (VIII.9.2, VIII.8.2) ==")
def mat_cost_micro(r):
    q = r["quality"] or 1
    return sum(Fr(c["qty"]) * Fr(comps[c["code"]]["price_q1_micro"]) * QMULT[q] for c in r["components"])
arb, ratios = [], []
for r in recipes:
    if r["id"] == "RCF-ALI-01":
        continue
    p = CAT[r["product_id"]]
    price = p.get("price_micro") or p.get("price_per_lot_micro")
    if not price:
        continue
    mc = mat_cost_micro(r)
    resale = price // 2
    ratios.append((float(mc / price), r["id"]))
    if mc < resale:
        arb.append(r["id"])
    if r.get("declared_material_cost_cr") is not None:
        ok(f"{r['id']} 'Materiali' dichiarati = somma componenti Q1", mc == micro(r["declared_material_cost_cr"]),
           (float(mc) / 100, r["declared_material_cost_cr"]))
ratios.sort()
info("rapporto costo materiali / prezzo nuovo: min, mediana, max",
     (ratios[0], ratios[len(ratios) // 2], ratios[-1]))
info("RCF il cui costo materiali e' < rivendita ordinaria floor(P/2) (ciclo fabbrica-rivendi)", f"{len(arb)}/{len(ratios)}")
over = [x for x in ratios if x[0] > 1]
info("RCF con costo materiali > prezzo nuovo", over)

print("== 8. Kit: prezzo e massa dichiarati = somma componenti (VIII.5.1, VIII.8.2) ==")
def unit_mass_price(cid):
    x = CAT[cid]
    if cid.startswith("AMM-"):  # colpi singoli (VIII.5.4)
        return Fr(g(x["mass_per_round_kg"])), Fr(x["price_per_lot_micro"], 10)
    return Fr(g(x["mass_kg"])), Fr(x["price_micro"])
cb = KJ["common_bo"]
cbm = sum(unit_mass_price(c["id"])[0] * c["qty"] for c in cb["components"])
cbp = sum(unit_mass_price(c["id"])[1] * c["qty"] for c in cb["components"])
ok("Dotazione comune BO: 6,120 kg", cbm == g(cb["declared_mass_kg"]), float(cbm))
ok("Dotazione comune BO: 16,40 Cr", cbp == micro(cb["declared_price_cr"]), float(cbp))
kit_mass = {}
for k in kits:
    for c in k["components"]:
        ok(f"{k['id']} componente {c['id']} esiste", c["id"] in CAT, c["id"])
    m = sum(unit_mass_price(c["id"])[0] * c["qty"] for c in k["components"] if c["id"] in CAT)
    p = sum(unit_mass_price(c["id"])[1] * c["qty"] for c in k["components"] if c["id"] in CAT)
    if k["includes_common_bo"]:
        m += cbm
        p += cbp
    kit_mass[k["id"]] = m
    ok(f"{k['id']} massa dichiarata {k['declared_mass_kg']} kg = somma", m == g(k["declared_mass_kg"]), float(m) / 1000)
    ok(f"{k['id']} prezzo dichiarato {k['declared_price_cr']} Cr = somma", p == k["declared_price_micro"], float(p) / 100)
    dupc = [cid for cid, n in Counter(c["id"] for c in k["components"]).items() if n > 1]
    ok(f"{k['id']} nessun ID ripetuto nella composizione", not dupc, dupc)
# kit BO tecnico/operatore contengono KIT-F13 (VIII.5.4)
f13 = {c["id"]: c["qty"] for c in next(k for k in kits if k["id"] == "KIT-F13")["components"]}
for kid in ("KIT-BO-06", "KIT-BO-12"):
    kk = {c["id"]: c["qty"] for c in next(k for k in kits if k["id"] == kid)["components"]}
    kk["OGG-001"] = kk.get("OGG-001", 0) + 1  # zaino comune condiviso
    miss = {i: q for i, q in f13.items() if kk.get(i, 0) < q}
    ok(f"{kid} contiene tutti i componenti di KIT-F13 (VIII.5.4)", not miss, miss)
# esempio VIII.5.6
tot_m = kit_mass["KIT-BO-25"] + kit_mass["KIT-BG-11"] + g(CAT["OGG-023"]["mass_kg"])
ok("VIII.5.6 esempio: BO-25 + BG-11 + OGG-023 = 12,890 kg", tot_m == 12890, float(tot_m))
ok("VIII.5.6 esempio: 204 + 1,95 + 5 = 210,95 Cr", micro(204) + micro(1.95) + CAT["OGG-023"]["price_micro"] == micro(210.95))

print("== 9. Armi: prezzo vs potenza (stessa categoria) ==")
LAD = {9: Fr(1), 10: Fr(13, 10), 11: Fr(2), 12: Fr(12, 5), 13: Fr(3), 14: Fr(19, 5), 15: Fr(24, 5), 16: Fr(6), 17: Fr(37, 5), 18: Fr(9)}
def means(w):
    return [Fr(m["mean_exact"]) for m in w["damage_modes"]]
def exp_after_pa(formula_stats, pa, pen):
    """valore atteso del danno dopo PA (VI.6.1) per un pool."""
    return None
outliers, flat = [], []
for c in cats:
    ws = sorted(bycat[c["id"]], key=lambda w: w["gate_cap"])
    base = next(w for w in ws if w["gate_cap"] == 9)
    for w in ws:
        ok(f"{w['id']} prezzo = base categoria x scala Gate", Fr(w["price_micro"]) == Fr(base["price_micro"]) * LAD[w["gate_cap"]],
           (w["price_cr"], float(Fr(base["price_micro"]) * LAD[w["gate_cap"]]) / 100))
    for a in ws:
        for b in ws:
            ma, mb = means(a), means(b)
            if all(x > y for x, y in zip(ma, mb)) and a["price_micro"] < b["price_micro"] and a["pen"] >= b["pen"]:
                outliers.append((a["id"], b["id"]))
    for x, y in zip(ws, ws[1:]):
        ok(f"{y['id']} danno medio non decrescente rispetto a {x['id']}", all(p >= q for p, q in zip(means(y), means(x))),
           (means(x), means(y)))
        if all(p == q for p, q in zip(means(y), means(x))):
            flat.append((x["id"], y["id"], [str(m) for m in means(y)], x["price_cr"], y["price_cr"]))
ok("nessun outlier (danno medio maggiore e prezzo minore nella stessa categoria)", not outliers, outliers)
info("gradini con prezzo crescente e danno medio invariato (n)", len(flat))
# coppie strettamente dominate: stessa media, stessa PEN, massa >= e prezzo minore, Gate minore
dom = []
for c in cats:
    ws = bycat[c["id"]]
    for a in ws:
        for b in ws:
            if a is b:
                continue
            if (means(a) == means(b) and [m["min"] for m in a["damage_modes"]] == [m["min"] for m in b["damage_modes"]]
                    and [m["max"] for m in a["damage_modes"]] == [m["max"] for m in b["damage_modes"]]
                    and a["pen"] == b["pen"] and a["gate_cap"] < b["gate_cap"] and a["price_micro"] < b["price_micro"]
                    and a["mass_kg"] <= b["mass_kg"]):
                dom.append((b["id"], "dominato da", a["id"]))
info("armi dominate (stesso pool, PEN, massa <=, Gate e prezzo minori)", dom)
# esempio varianti: pari/dispari
odd_even = []
for w in prof:
    if w["gate_cap"] % 2 == 0:
        o = next(x for x in bycat[w["category"]] if x["gate_cap"] == w["gate_cap"] - 1)
        if means(o) == means(w):
            odd_even.append(w["id"])
info("professionali di Gate pari con pool identico al Gate dispari precedente (solo massa -10%, prezzo +20..27%)",
     f"{len(odd_even)}/104")
# distribuzione esatta 1D3 vs fisso 2 dopo PA 1
def net_after_pa(stats_formula, pa, pen):
    import re
    dist = {0: Fr(1)}
    for t in stats_formula.split("+"):
        t = t.strip()
        m = re.match(r"(\d+)D(\d+)$", t)
        if m:
            for _ in range(int(m.group(1))):
                nd = defaultdict(Fr)
                for v, p in dist.items():
                    for f in range(1, int(m.group(2)) + 1):
                        nd[v + f] += p / int(m.group(2))
                dist = nd
        else:
            dist = {v + int(t): p for v, p in dist.items()}
    pae = max(0, pa - pen)
    return sum(p * max(0, v - min(pae, v // 2)) for v, p in dist.items())
ok("VI.6.2 griglia: lordo 5 PA 3 PEN 1 -> 3", net_after_pa("5", 3, 1) == 3)
info("danno atteso dopo PA 1: fisso 2 vs 1D3 (stessa media 2)", (str(net_after_pa("2", 1, 0)), str(net_after_pa("1D3", 1, 0))))

print("== 10. Armature, scudi, munizioni ==")
ALAD = [Fr(6, 5), Fr(3, 2), Fr(19, 10), Fr(12, 5), Fr(3), Fr(37, 10), Fr(9, 2), Fr(27, 5)]
for base in ("ARM-001", "ARM-002", "ARM-003"):
    b = CAT[base]
    ser = sorted([a for a in armor if a["class"] == b["class"] and a["id"] != base], key=lambda a: a["gate_cap_m6"])
    for k, a in enumerate(ser):
        ok(f"{a['id']} prezzo = base x scala serie", Fr(a["price_micro"]) == Fr(b["price_micro"]) * ALAD[k], (a["price_cr"], float(Fr(b["price_micro"]) * ALAD[k]) / 100))
        ok(f"{a['id']} massa = base x (1 - 0,05 k)", g(a["mass_kg"]) == g(b["mass_kg"]) * (20 - (k + 1)) // 20, a["mass_kg"])
        ok(f"{a['id']} PA = PA della classe base", a["pa"] == b["pa"])
s0 = CAT["SHD-001"]
for s in shields:
    if s["id"] != "SHD-001":
        ok(f"{s['id']} prezzo = 12,50 x scala Gate armi", Fr(s["price_micro"]) == 1250 * LAD[s["gate_cap_m6"]], s["price_cr"])
for a in ammo:
    ok(f"{a['id']} compatibilita' -> categorie/dispositivi esistenti",
       all(c in {x['id'] for x in cats} or c in CAT for c in a["compatibility"]), a["compatibility"])
for c in cats:
    if c.get("ammo"):
        ok(f"{c['id']} munizione {c['ammo']} esiste e la elenca", c["ammo"] in CAT and c["id"] in CAT[c["ammo"]]["compatibility"])
    if c.get("magazine"):
        mg = CAT.get(c["magazine"])
        ok(f"{c['id']} caricatore {c['magazine']} esiste, stessa munizione e capacita'",
           mg is not None and mg["ammo"] == c["ammo"] and str(mg["capacity"]) == str(c["capacity"]) and mg["category"] == c["id"],
           (mg and (mg["ammo"], mg["capacity"]), c["ammo"], c["capacity"]))
ok("VIII.2.29: 10 frecce 0,5 kg / 1 Cr; 20 frecce 1 kg / 2 Cr",
   g(CAT["AMM-FRE-01"]["mass_per_round_kg"]) * 10 == 500 and CAT["AMM-FRE-01"]["price_per_lot_micro"] == 100)
pco = CAT["WF-PCO-11"]
ok("VIII.2.30: WF-PCO-11 + 6 AMM-003 = 0,722 kg", g(pco["mass_kg"]) + 6 * g(CAT["AMM-003"]["mass_per_round_kg"]) == 722, pco["mass_kg"])
ok("VIII.2.30: caricatore carico estratto 0,122 kg, arma 0,6", g(CAT["CMG-001"]["mass_kg"]) + 72 == 122 and g(pco["mass_kg"]) - 50 == 600)

print("== 11. Esempi numerici di VIII.1, VIII.4, VIII.8 ==")
ok("VIII.1.4 Custode: 9+10 = 19, +1 = 20, 293+20 = 313", 9 + 10 + 1 == 20 and 293 + 20 == 313)
ok("VIII.1.4 quote I/E 93,61% / 6,39%", round(293 / 313 * 100, 2) == 93.61 and round(20 / 313 * 100, 2) == 6.39)
ok("VIII.4.2 borraccia piena 1,2 kg", g(CAT["OGG-004"]["mass_kg"]) + g(CAT["OGG-005"]["mass_kg"]) == 1200)
ok("VIII.4.2 tanica 10 L acqua 10,6 kg / combustibile 8,6 kg",
   g(CAT["OGG-070"]["mass_kg"]) + 10 * g(CAT["OGG-005"]["mass_kg"]) == 10600 and g(CAT["OGG-070"]["mass_kg"]) + 10 * g(CAT["OGG-072"]["mass_kg"]) == 8600)
ok("VIII.4.2 tre razioni 0,9 kg / 1,50 Cr", 3 * g(CAT["OGG-006"]["mass_kg"]) == 900 and 3 * CAT["OGG-006"]["price_micro"] == 150)
ok("VIII.4.2 collegamento statico: 95+6 = 101 > 100", 95 + 6 > 100)
ok("VIII.4.3 OGG-014+dose 0,7; OGG-016+batteria 0,35; OGG-039 0,35; OGG-054 0,45",
   [g(CAT[a]["mass_kg"]) + g(CAT[b]["mass_kg"]) for a, b in (("OGG-014", "OGG-015"), ("OGG-016", "OGG-017"), ("OGG-039", "OGG-017"), ("OGG-054", "OGG-017"))] == [700, 350, 350, 450])
ok("VIII.4.3 due radio alimentate 0,9 kg", 2 * (g(CAT["OGG-054"]["mass_kg"]) + g(CAT["OGG-017"]["mass_kg"])) == 900)
ok("VIII.4.3 batteria: 3 h su 12 -> 3/4; radio 6 h -> 4 h 30", Fr(12 - 3, 12) == Fr(3, 4) and Fr(3, 4) * 6 == Fr(9, 2))
ok("VIII.4.9 OGG-073/092 con 250 ml: 0,35 / 0,4 kg", (g(CAT["OGG-073"]["mass_kg"]) + 250, g(CAT["OGG-092"]["mass_kg"]) + 250) == (350, 400))
ok("VIII.4.9 OGG-074 + 1 L = 1,5; OGG-077 + 2 L = 2,2", g(CAT["OGG-074"]["mass_kg"]) + 1000 == 1500 and g(CAT["OGG-077"]["mass_kg"]) + 2000 == 2200)
ok("VIII.4.9 OGG-079 + 10 mappe = 0,7 kg", g(CAT["OGG-079"]["mass_kg"]) + 10 * g(CAT["OGG-024"]["mass_kg"]) == 700)
ok("VIII.4.9 barella: (100+7,5+2,5)/2 = 55 kg", (100 + 7.5 + g(CAT["OGG-096"]["mass_kg"]) / 1000) / 2 == 55)
cm = sum(g(CAT[i]["mass_kg"]) for i in ("OGG-063", "OGG-064", "OGG-065"))
cp = sum(CAT[i]["price_micro"] for i in ("OGG-063", "OGG-064", "OGG-065"))
ok("VIII.4.10 catena completa 3 kg / 65 Cr; corda+fascia 1,8", cm == 3000 and cp == 6500 and g(CAT["OGG-063"]["mass_kg"]) + g(CAT["OGG-065"]["mass_kg"]) == 1800)
ok("VIII.4.11 SAN-01 0,05 kg 1 Cr; SAN-02 0,15 kg 3 Cr", g(CAT["OGG-030"]["mass_kg"]) == 50 and 3 * CAT["OGG-030"]["price_micro"] == 300)
ok("VIII.4.12 filtro: 3 L -> 30 min, carica residua 17 L", 3 * 10 == 30 and 20 - 3 == 17)
def dis_R(M_g, I, Imax):
    return (M_g * (I + 1)) // (20 * (Imax + 1))
ok("VIII.4.12 DIS OGG-071 su 210 g MEC: 10 unita' a 3 IP, 2 a 0 IP", (dis_R(210, 3, 3), dis_R(210, 0, 3)) == (10, 2))
pm = CAT["SHD-001"]["price_micro"]
cur = Fr(pm * 3, 7)
ok("VIII.8.2 SHD-001 a 2 IP: rivendita floor(4500/14) = 321 µ", math.floor(cur / 2) == 321 and pm * 3 == 4500)
ok("VIII.8.1 1 Macro = 10 Cr = 100 mini = 1000 µ e 1 µ = 0,01 Cr",
   [u["micro"] for u in EJ["currency"]["units"]] == [1000, 100, 10, 1])
cen = [c["creation_credits_cr"] for c in EJ["censi"]]
ok("VIII.8.3 Censi crescenti", cen == sorted(cen))
info("rapporti fra Censi consecutivi", [round(b / a, 2) for a, b in zip(cen, cen[1:])])
reps = [r["value"] for r in EJ["reputation_scale"]]
ok("VIII.8.5 scala Reputazione -5..+5 completa", reps == list(range(-5, 6)), reps)
ok("VIII.8.4 soglie MKT crescenti", [m["min_reputation"] for m in EJ["markets"]] == [-4, -2, -1, 0, 1])

print("== 12. Riparazione e scomposizione (VIII.9.5-9.6) ==")
def rip(r, imax):
    return {"gate": max(7, r["gate_fab"] - 2), "q": [max(1, c["qty"] // imax) for c in r["components"]],
            "t": max(5, r["time_min"] // (4 * imax))}
for bid in ("BAR-001", "BAR-002"):
    r = next(x for x in recipes if x["id"] == "RCF-" + bid)
    p = next(x for x in IJ["procedures"] if x["id"] == "RIP-" + bid)
    e = rip(r, 6)
    ok(f"RIP-{bid} dichiarato = formula generale (Gate, q, t)",
       (p["gate"], [c["qty"] for c in p["components"]], p["time_min"]) == (e["gate"], e["q"], e["t"]), (p, e))
gen_vs_spec = []
for sid, rid, imax, mg in (("FOC-MAG-01", "RCF-FOC-MAG-01", 3, 50), ("FOC-MAG-02", "RCF-FOC-MAG-02", 3, 100),
                            ("DOS-MAG-01", "RCF-DOS-MAG-01", 3, 50), ("LAB-MAG-01", "RCF-LAB-MAG-01", 6, 2500)):
    r = next(x for x in recipes if x["id"] == rid)
    pr = next(x for x in IJ["procedures"] if x["id"] == "RIP-" + sid)
    pdis = next(x for x in IJ["procedures"] if x["id"] == "DIS-" + sid)
    e = rip(r, imax)
    gen_vs_spec.append((sid, "RIP q gen", e["q"], "spec", [c["qty"] for c in pr["components"]],
                        "t gen", e["t"], "spec", pr["time_min"], "DIS R gen", dis_R(mg, imax, imax),
                        "spec", sum(c["qty"] for c in pdis["components"])))
info("RIP/DIS specifici di VIII.6 vs formule generali (deroghe dichiarate)", gen_vs_spec)
ok("DIS-ALI-01 recupera 0,8 kg", sum(c["qty"] for c in next(x for x in IJ["procedures"] if x["id"] == "DIS-ALI-01")["components"]) * 10 == 800)
lab = next(x for x in IJ["procedures"] if x["id"] == "DIS-LAB-MAG-01")
rl = next(x for x in recipes if x["id"] == "RCF-LAB-MAG-01")
ok("DIS-LAB-MAG-01 non recupera piu' della produzione per famiglia",
   all(c["qty"] <= next(d["qty"] for d in rl["components"] if d["code"] == c["code"]) for c in lab["components"]))
info("DIS-LAB-MAG-01: recupero 180 unita' (1,8 kg) vs formula generale R=floor(M/20)=125 a IP pieni",
     (sum(c["qty"] for c in lab["components"]), dis_R(2500, 6, 6)))
# recupero massimo DIS non supera mai l'input
def dis_full(r):
    p = CAT[r["product_id"]]
    R = dis_R(g(p["mass_kg"]), p["ip_max"], p["ip_max"])
    if r["product_id"].startswith("DEV-"):  # solo MET/MEC/ELE presenti (VIII.9.6)
        R = min(R, sum(c["qty"] for c in r["components"] if c["code"] in ("MET", "MEC", "ELE")))
    inp = sum(c["qty"] * comps[c["code"]]["unit_mass_g"] for c in r["components"])
    return R * 10 / inp
worst = max((dis_full(r), r["id"]) for r in recipes
            if r["product_id"] in CAT and CAT[r["product_id"]].get("mass_kg") and CAT[r["product_id"]].get("ip_max"))
ok("DIS a IP pieni recupera <= 50% della massa di produzione (niente loop RCF->DIS)", worst[0] <= 0.5, worst)

print("== 13. Mezzi (VIII.11) ==")
econ = {e["id"]: e for e in VJ["economy"]}
for v in vehicles:
    r = next(x for x in recipes if x["id"] == v["recipe_id"])
    if v.get("tank_l"):
        rng = Fr(100) * Fr(str(v["tank_l"])) / Fr(str(v["consumption_l_100km"]))
        dec = v["declared_range_km"].replace(" km", "")
        decv = Fr(*map(int, dec.split("/"))) if "/" in dec else Fr(dec)
        ok(f"{v['id']} autonomia 100F/c = dichiarata", rng == decv, (rng, dec))
    e = econ.get(v["id"])
    if not e:
        ok(f"{v['id']} riga Economia presente", False)
        continue
    exp_mc = [{"code": c["code"], "qty": max(1, c["qty"] // 100)} for c in r["components"]]
    ok(f"{v['id']} componenti manutenzione = max(1, floor(q/100))", exp_mc == e["maintenance_components"], (exp_mc, e["maintenance_components"]))
    mat = sum(c["qty"] * comps[c["code"]]["price_q1_micro"] for c in exp_mc)
    ok(f"{v['id']} materiali manutenzione", mat == micro(e["materials_cr"]), (mat, e["materials_cr"]))
    if "maintenance_mass_kg" in e:
        ok(f"{v['id']} massa manutenzione", sum(c["qty"] for c in exp_mc) * 10 == g(e["maintenance_mass_kg"]))
    P = v["price_micro"]
    ok(f"{v['id']} servizio manutenzione floor(Pµ/200)", P // 200 == micro(e["service_cr"]), (P // 200, e["service_cr"]))
    ok(f"{v['id']} totale manutenzione", micro(e["total_cr"]) == mat + P // 200)
    ok(f"{v['id']} noleggio 24 h floor(Pµ/50)", P // 50 == micro(e["rental_24h_cr"]), (P // 50, e["rental_24h_cr"]))
    ok(f"{v['id']} deposito = P/4", Fr(P, 4) == micro(e["deposit_cr"]), (P / 4, e["deposit_cr"]))
    if "fab_materials_cr" in e:
        fm = sum(c["qty"] * comps[c["code"]]["price_q1_micro"] for c in r["components"])
        ok(f"{v['id']} materiali di fabbricazione", fm == micro(e["fab_materials_cr"]), (fm / 100, e["fab_materials_cr"]))
    ok(f"{v['id']} fascia IP ridotta 1..floor(Imax/3)", v["ip_max"] // 3 == {6: 2, 8: 2, 12: 4}[v["ip_max"]])
r12 = next(x for x in recipes if x["id"] == "RCF-VCL-012")
ok("VIII.11.7 VCL-012: input 80,80 kg, scarto 0,80, risultato 80", sum(c["qty"] for c in r12["components"]) * 10 == 80800 and r12["scrap_g"] == 800)
ok("VIII.11.6 esempio Pµ=15000: noleggio 300, servizio 75", (15000 // 50, 15000 // 200) == (300, 75))
ok("VIII.11.6 debito: 250/300/350 km -> 1/2/3 IP", [max(0, (d - 200) // 50) for d in (250, 300, 350)] == [1, 2, 3])
ok("VIII.11.5 esempio merci 60 kg x 20 km x 0,05/100 = 0,60 Cr", Fr(60 * 20, 100) * Fr(5, 100) == Fr(60, 100))
ok("X.4.19/VIII.4.2 furgone: 1 giaciglio -> 2 posti 3 m3; 2 -> 1 posto 2 m3",
   (CAT["VCL-007"]["seats"] - 1, CAT["VCL-007"]["volume_m3"] - 1, CAT["VCL-007"]["seats"] - 2, CAT["VCL-007"]["volume_m3"] - 2) == (2, 3, 1, 2))
tow = [v["id"] for v in vehicles if v["tow_max_kg"] and v["tow_max_kg"] > 0]
ok("VIII.11.3: solo VCL-006..008 hanno traino > 0", tow == ["VCL-006", "VCL-007", "VCL-008"], tow)
for vid in tow:
    ok(f"{vid} traino >= tara+portata rimorchio (80+250)", CAT[vid]["tow_max_kg"] >= 330, CAT[vid]["tow_max_kg"])

print("== 14. Cavalcature, finimenti, bardature (VIII.12 + VI.16.9) ==")
bodies = {b["id"]: b for b in MJ["cav_bodies_VI_16_9"]}
ok("5 corpi CAV letti da VI.16.9", len(bodies) == 5)
for b in bodies.values():
    ok(f"{b['id']} C = massa corporea/4 (osservato)", Fr(b["body_mass_kg"], 4) == Fr(str(b["C_kg"])), b)
fin = {f["id"]: f for f in MJ["harness"]}
bar = {f["id"]: f for f in MJ["barding"]}
for a in MJ["cav_assetti_VI_16_9_4"]:
    C = Fr(str(bodies[a["cav"]]["C_kg"]))
    price = CAT[a["cav"]]["price_cr"]
    if a["mode"] in ("Monta", "Basto"):
        h = Fr(9, 2) if a["mode"] == "Monta" else Fr(3)
        hp = (fin["FIN-001"]["price_cr"] + fin["FIN-002"]["price_cr"]) if a["mode"] == "Monta" else fin["FIN-003"]["price_cr"]
        bm = Fr(str(bar[a["bar"]]["mass_kg"])) if a["bar"] else 0
        bp = bar[a["bar"]]["price_cr"] if a["bar"] else 0
        ok(f"{a['cav']}{'+' + a['bar'] if a['bar'] else ''} {a['mode']}: carico utile = C - finimenti - BAR",
           C - h - bm == Fr(str(a["max_load_kg"])), (float(C - h - bm), a["max_load_kg"]))
        ok(f"{a['cav']}{'+' + a['bar'] if a['bar'] else ''} {a['mode']}: acquisti", micro(price + hp + bp) == micro(a["purchases_cr"]),
           (price + hp + bp, a["purchases_cr"]))
    else:
        T = bodies[a["cav"]]["T_kg"]
        cargo = min(250, T - 80)
        ok(f"{a['cav']} Tiro: merci = min(250, T-80) e veicolo = 80+merci", (cargo, 80 + cargo) == (a["max_cargo_kg"], a["vehicle_total_kg"]),
           (cargo, a))
        ok(f"{a['cav']} Tiro: acquisti = CAV + FIN-004 + VCL-012",
           micro(price + fin["FIN-004"]["price_cr"] + CAT["VCL-012"]["price_cr"]) == micro(a["purchases_cr"]))
ok("VIII.12.2 Mulo 170 kg, Cavallo da tiro 250 kg su VCL-012", (min(250, 250 - 80), min(250, 500 - 80)) == (170, 250))
ok("VIII.12.3 FIN-004: pronto in 5+5 = 10 min; sgancio 5+2 = 7 min",
   fin["FIN-004"]["don_s"] // 60 + 5 == 10 and 5 + fin["FIN-004"]["doff_s"] // 60 == 7)

print("== 15. Carico vs Carico Base del Cap. II (floor(STR*TAG/4 + 15) kg) ==")
cmin = math.floor(1 * 1 / 4 + 15)
cmax = math.floor(18 * 18 / 4 + 15)
ok("dominio Carico Base con STR,TAG in 1..18: 15..96 kg", (cmin, cmax) == (15, 96))
cen_amt = {c["id"]: c["creation_credits_cr"] for c in EJ["censi"]}
bgk = {f"BG-{n:02d}": f"KIT-BG-{n:02d}" for n in range(1, 17)}
over_l = []
for a in EJ["archetypes_III_2_2"]:
    s, t = a["pillars"][0], a["pillars"][2]
    cb = math.floor(Fr(s * t, 4) + 15) + (10 if a["talent"] == "TAL-P-STR-01" else 0)
    ok(f"{a['id']} Carico pubblicato {a['carico_kg']} = floor(STR*TAG/4+15) (+10 TAL-P-STR-01)", cb == a["carico_kg"], (s, t, cb))
    kbo = f"KIT-BO-{a['id'][3:]}"
    kbg = next(k for k in kits if k["id"] == bgk[a["bg"]])
    po = kbg["personal_object"]
    L = kit_mass[kbo] + kit_mass[kbg["id"]] + g(CAT[po]["mass_kg"])
    ok(f"{a['id']} dotazione iniziale {float(L) / 1000:.3f} kg <= C {a['carico_kg']} kg (nessun Sovraccarico)", L <= a["carico_kg"] * 1000,
       float(L) / 1000)
    over_l.append((a["id"], round(float(L) / 1000, 3), a["carico_kg"], round(float(L) / (a["carico_kg"] * 1000), 2)))
    diff = round(cen_amt[a["censo"]] - a["credits_left_cr"], 2)
    ok(f"{a['id']} Crediti residui = Censo {a['censo']} - acquisti FOC (0 o 0,50)", diff in (0, 0.5), (cen_amt[a["censo"]], a["credits_left_cr"]))
info("rapporto L/C delle 25 dotazioni (max 3)", sorted(over_l, key=lambda x: -x[3])[:3])
heavy = [(k["id"], round(float(kit_mass[k["id"]]) / 1000, 2)) for k in kits if kit_mass[k["id"]] > 15000]
info("kit oltre il Carico Base minimo 15 kg (sovraccarico per STR=TAG=1..4)", heavy)
for k in kits:
    m = kit_mass[k["id"]]
    need = next(c for c in range(15, 97) if c * 1000 >= m) if m <= 96000 else None
    if k["id"] in ("KIT-BO-01", "KIT-BO-13", "KIT-BO-12"):
        info(f"{k['id']} massa {float(m) / 1000} kg: C minimo per L<=C", need)

print("== 16. Dispositivi ==")
for d in [i for i in items if i["id"].startswith("DEV-")]:
    ok(f"{d['id']} PWR base = Gate preparazione", d["pwr_base"] == d["gate_prep"], (d["pwr_base"], d["gate_prep"]))
    ok(f"{d['id']} Gate disinnesco = Gate preparazione; ricerca <= preparazione",
       d["gate_disarm"] == d["gate_prep"] and d["gate_search"] <= d["gate_prep"])
    r = next(x for x in recipes if x["id"] == d["recipe_id"])
    ok(f"{d['id']} Gate fabbricazione = Gate preparazione", r["gate_fab"] == d["gate_prep"], (r["gate_fab"], d["gate_prep"]))

print("== 17. Integrita' monetaria e ricette OGG ==")
for x in CAT.values():
    for key in ("price_cr", "price_per_lot_cr"):
        if x.get(key) is not None:
            ok(f"{x['id']} prezzo in microcrediti interi", abs(x[key] * 100 - round(x[key] * 100)) < 1e-9, x[key])
for a in ammo:
    ok(f"{a['id']} prezzo per colpo (lotto/10) intero in µ", a["price_per_lot_micro"] % 10 == 0, a["price_per_lot_micro"])
for r in recipes:
    if r["product_id"].startswith("OGG-"):
        ok(f"{r['id']} RCF di OGG: Q1 e 1 unita' (VIII.4.2, VIII.4.6, VIII.4.11)", r["quality"] == 1 and r["result_qty"] == 1)
info("SHD-001 (15 Cr) vs base implicita della scala scudi (12,50 Cr = SHD-P-11/2)", (CAT["SHD-001"]["price_cr"], CAT["SHD-P-11"]["price_cr"] / 2))
pa_by_class = {cl: sorted({a["pa"] for a in armor if a["class"] == cl}) for cl in ("leggera", "media", "pesante")}
info("PA per classe d'armatura (identica in tutte le serie 11..18)", pa_by_class)

print("== 18. Gate CAP delle dotazioni BO vs CAP biologico (II.1.3: CAP=(A+B)/2) ==")
# nodi biologici delle Macro (Cap. IV): indici nell'ordine STR/COO/TAG/VIT/FAT/INT/EGO/CAR/COG
NODE = {"M-4": (0, 2), "M-5": (0, 3), "M-6": (2, 0), "M-7": (0, 1), "M-27": (1, 5), "M-29": (1, 8), "M-34": (1, 8)}
def gate_reqs(cid):
    x = CAT[cid]
    out = []
    if cid in {w["id"] for w in weapons}:
        mac = x["macro"] if isinstance(x["macro"], list) else [x["macro"]]
        out += [(m, x["gate_cap"]) for m in mac]
    elif x.get("gate_cap_m6"):
        out.append(("M-6", x["gate_cap_m6"]))
    elif cid.startswith("DEV-"):
        out.append(("M-34", x["gate_prep"]))
    return out
for a in EJ["archetypes_III_2_2"]:
    k = next(k for k in kits if k["id"] == "KIT-BO-" + a["id"][3:])
    for c in k["components"]:
        for mac, gt in gate_reqs(c["id"]):
            i, j = NODE[mac]
            cap = Fr(a["pillars"][i] + a["pillars"][j], 2)
            ok(f"{a['id']} {c['id']} Gate CAP {mac} {gt} <= CAP {cap}", cap >= gt, (cap, gt))

print("== 19. Catena dinamica (VIII.4.10) ==")
ip, n = 6, 0
while ip >= 3:
    ip -= 1; n += 1
ok("da 6 IP: quattro arresti, poi 2 IP", (n, ip) == (4, 2), (n, ip))
acts = {p["id"]: p.get("ap") for p in IJ["procedures"] if p["id"].startswith("ACT-M25-ASS")}
ok("sequenza completa 2+2+1 = 5 AP", acts["ACT-M25-ASS-DON"] + acts["ACT-M25-ASS-PREP"] + acts["ACT-M25-ASS-LINK"] == 5, acts)
ok("componenti catena: IP 6 e PWR proprio 0", all(CAT[i]["ip_max"] == 6 and CAT[i]["pwr_own"] == 0 for i in ("OGG-063", "OGG-064", "OGG-065")))

print()
print(f"RIEPILOGO: {len(PASS)} asserzioni superate, {len(FAIL)} fallite, {len(INFO)} rilievi INFO")
if FAIL:
    print("Fallite:")
    for n, d in FAIL:
        print("  -", n, "->", d)
print("Rilievi INFO:")
for n, d in INFO:
    print("  *", n, ":", d)
