#!/usr/bin/env python3
"""Parser stdlib-only dei cataloghi del Capitolo VIII (LB1, 3D6 ABYSSIS).

Uso:  python3 -I parse_cap08.py [percorso_txt_cap08] [percorso_txt_sez01] [percorso_txt_sez02]
Scrive data/*.json accanto a questo script.
Il parser legge il testo plain (una riga = un paragrafo, campi " | ").
Non interpreta: conserva i valori fedeli e aggiunge solo campi derivati
dichiarati come tali (prefisso "derived_").
"""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap08_equipaggiamento')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import json
import os
import re
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
SP = FONTI
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SP, "txtA", "3D6_ABYSSIS_Sezione_04_Capitolo_VIII.txt")
SRC1 = sys.argv[2] if len(sys.argv) > 2 else os.path.join(SP, "txtA", "3D6_ABYSSIS_Sezione_01_Capitoli_I_IV.txt")
SRC2 = sys.argv[3] if len(sys.argv) > 3 else os.path.join(SP, "txtA", "3D6_ABYSSIS_Sezione_02_Capitoli_V_VI.txt")
OUT = DATA_DIR
os.makedirs(OUT, exist_ok=True)

with open(SRC, encoding="utf-8") as fh:
    LINES = fh.read().split("\n")

DASH = " — "  # em dash separator


# ----------------------------------------------------------------- helpers
def num(s):
    """'0,3 kg' -> 0.3 ; '2250,00 Cr' -> 2250.0 ; '—' -> None"""
    if s is None:
        return None
    m = re.search(r"-?\d+(?:[.,]\d+)?", s.replace("−", "-"))
    if not m:
        return None
    t = m.group(0).replace(",", ".")
    return float(t) if "." in t else int(t)


def to_micro(cr):
    """Cr (float) -> microcrediti interi (1 Cr = 100 µ, VIII.8.1)."""
    return None if cr is None else int(round(cr * 100))


def split_text(v):
    """separa 'valore — testo' nel primo em dash."""
    if DASH in v:
        a, b = v.split(DASH, 1)
        return a.strip(), b.strip()
    return v.strip(), None


def parse_fields(line):
    """Restituisce (head, dict campi, testo note, lista campi raw)."""
    parts = line.split(" | ")
    head = parts[0]
    fields, notes, raw = {}, [], []
    for p in parts[1:]:
        raw.append(p)
        val, txt = split_text(p)
        if txt:
            notes.append(txt)
        if ": " in val:
            k, v = val.split(": ", 1)
            fields[k.strip()] = v.strip()
        else:
            fields.setdefault("_free", []).append(val)
    return head, fields, (" ".join(notes) if notes else None), raw


def parse_pwr(raw_line):
    m = re.search(r"PWR base (dedicato )?(\d+); proprietà aggiuntive (\d+); PWR proprio (\d+)", raw_line)
    if not m:
        m2 = re.search(r"Base PWR dedicato (\d+); PWR proprio (\d+)", raw_line)
        if m2:
            return {"pwr_base": int(m2.group(1)), "pwr_base_dedicated": True,
                    "pwr_additional": 0, "pwr_own": int(m2.group(2))}
        return None
    return {"pwr_base": int(m.group(2)), "pwr_base_dedicated": bool(m.group(1)),
            "pwr_additional": int(m.group(3)), "pwr_own": int(m.group(4))}


DICE_TERM = re.compile(r"^(\d+)D(\d+)$")


def dice_stats(expr):
    """'1D2 + 1D3' -> dict(min,max,mean as Fraction str, exact distribution keys).
    Dado nDk = somma di n dadi uniformi 1..k (VI.6.2: 1 e 2 fissi)."""
    expr = expr.strip()
    terms = [t.strip() for t in expr.split("+")]
    dist = {0: Fraction(1)}
    for t in terms:
        m = DICE_TERM.match(t)
        if m:
            n, k = int(m.group(1)), int(m.group(2))
            for _ in range(n):
                nd = {}
                for v, p in dist.items():
                    for f in range(1, k + 1):
                        nd[v + f] = nd.get(v + f, 0) + p / k
                dist = nd
        elif re.fullmatch(r"\d+", t):
            c = int(t)
            dist = {v + c: p for v, p in dist.items()}
        else:
            return None
    mean = sum(v * p for v, p in dist.items())
    return {"formula": expr, "min": min(dist), "max": max(dist),
            "mean": float(mean), "mean_exact": str(mean),
            "is_fixed": len(dist) == 1}


def parse_components(s):
    """'MET × 31; MEC × 4' / 'TES ×26; STR ×20' / 'CMP-MET-01 × 6' -> [{code,qty}]"""
    out = []
    for part in re.split(r";\s*", s):
        part = part.strip().rstrip(",")
        m = re.match(r"(?:CMP-)?([A-Z]+(?:-MAG)?)(?:-01)?\s*×\s*(\d+)", part)
        if m:
            out.append({"code": m.group(1), "qty": int(m.group(2))})
    return out


def time_min(s):
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*(min|minuti|h|s)\b", s)
    if not m:
        return None
    v = float(m.group(1).replace(",", "."))
    unit = m.group(2)
    return v * 60 if unit == "h" else (v / 60 if unit == "s" else v)


def find_section(lineno):
    sec = None
    for i in range(lineno, -1, -1):
        m = re.match(r"^(VIII\.\d+(?:\.\d+)?) ", LINES[i])
        if m:
            return m.group(1)
    return sec


def meta(source, count, notes, declared=None):
    d = {"source": "LB1 Cap. VIII " + source, "count": count, "notes": notes}
    if declared is not None:
        d["declared_count"] = declared
        d["count_matches_declared"] = (declared == count)
    return d


def dump(name, obj):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)


REC_HEAD = re.compile(r"^([A-Z]{2,4}(?:-[A-Z0-9]+)+)(?: / ([A-Z]{2,4}(?:-[A-Z0-9]+)+))?(?:—| — | \|)")

# ----------------------------------------------------------------- recipes
recipes = []
for i, ln in enumerate(LINES):
    if not ln.startswith("RCF-"):
        continue
    rid = ln.split(" | ")[0].strip()
    rec = {"id": rid, "product_id": rid[4:], "line": i + 1, "section": find_section(i), "raw": ln}
    m = re.search(r"\b(LAV-[A-Z0-9-]+)", ln)
    rec["lav"] = m.group(1) if m else None
    m = re.search(r"Macro e ambito: ([^|]+)", ln) or re.search(r"Accesso: ([^|]+)", ln)
    rec["access_text"] = m.group(1).strip() if m else None
    m = (re.search(r"Gate CAP di fabbricazione(?: M-\d+)?:? (\d+|—)", ln)
         or re.search(r"\bCAP (\d+)", ln))
    g = m.group(1) if m else None
    rec["gate_fab"] = None if g in (None, "—") else int(g)
    rec["gate_fab_raw"] = g
    m = re.search(r"\bQ([1-4])\b", ln)
    rec["quality"] = int(m.group(1)) if m else None
    m = re.search(r"[Rr]isultato:? (\d+) (unità|set)", ln)
    if m:
        rec["result_qty"] = int(m.group(1))
    elif re.search(r"[Rr]isultato:? un supporto", ln):
        rec["result_qty"] = 1
    else:
        rec["result_qty"] = 1 if rid == "RCF-ALI-01" else None
    m = re.search(r"Tempo:? ([^|]+)", ln)
    rec["time_min"] = time_min(m.group(1)) if m else None
    m = re.search(r"Componenti(?: Q1)?:? ([^|—]+)", ln)
    rec["components"] = parse_components(m.group(1)) if m else []
    m = re.search(r"Scarto:? (\d+) g", ln)
    rec["scrap_g"] = int(m.group(1)) if m else None
    m = re.search(r"Materiali(?: al listino)? (\d+(?:,\d+)?) Cr", ln)
    rec["declared_material_cost_cr"] = num(m.group(1)) if m else None
    m = re.search(r"Postazione: ([^|]+)", ln)
    rec["station_text"] = m.group(1).strip() if m else None
    if rid == "RCF-ALI-01":
        rec["declared_outputs"] = [
            {"variant": "COP-ALI-01..04,06..10", "useful_kg": 1.8, "scrap_kg": 0.05},
            {"variant": "COP-ALI-05", "useful_kg": 1.6, "scrap_kg": 0.25}]
        rec["scrap_g"] = None
    recipes.append(rec)

# --------------------------------------------------------------- components
components = []
for i, ln in enumerate(LINES):
    if not ln.startswith("CMP-") or "| Famiglia" not in ln:
        continue
    head, f, note, raw = parse_fields(ln)
    cid = re.match(r"(CMP-[A-Z]+(?:-MAG)?-01)", head).group(1)
    code = cid[4:-3]
    unit = f.get("Unità") or ""
    massu = f.get("Massa per unità")
    if "unità 10 g" in head:
        unit = "10 g"
    # massa in grammi dell'unita'
    if code == "ACQ":
        unit_g = 1000
    elif code == "CAR":
        unit_g = 800
    elif massu:
        unit_g = int(round(num(massu) * 1000))
    else:
        unit_g = int(num(unit) if "kg" not in unit else num(unit) * 1000)
    price = f.get("Prezzo Q1")
    pv, ptxt = split_text(price) if price else (None, None)
    components.append({"id": cid, "code": code, "family": f.get("Famiglia"),
                       "unit": unit, "unit_mass_g": unit_g,
                       "price_q1_cr": num(pv), "price_q1_micro": to_micro(num(pv)),
                       "name": head.split(DASH, 1)[1] if DASH in head else None,
                       "text": note or ptxt, "line": i + 1})
families = []
for i, ln in enumerate(LINES):
    m = re.match(r"^(MAT-[A-Z]+) — (.+)$", ln)
    if m:
        families.append({"id": m.group(1), "name": m.group(2).rstrip(".")})
lavs = []
for i, ln in enumerate(LINES):
    if re.match(r"^LAV-[A-Z0-9-]+ \|", ln):
        head, f, note, raw = parse_fields(ln)
        lavs.append({"id": head.strip(), "macro_text": f.get("Macro e ambito"),
                     "station_text": f.get("Postazione"), "text": note, "line": i + 1})

# --------------------------------------------------------------- weapons
weapons, categories = [], []
cur_cat = None
for i, ln in enumerate(LINES[:1210]):
    m = re.match(r"^VIII\.2\.\d+ (CAT-[MDF]\d\d) (.+)$", ln)
    if m:
        cur_cat = {"id": m.group(1), "name": m.group(2), "section": ln.split(" ")[0]}
        categories.append(cur_cat)
        continue
    if ln.startswith("Profilo comune di categoria") and cur_cat:
        head, f, note, raw = parse_fields(ln)
        cur_cat["macro_text"] = f.get("Macro e ambito")
        mm = re.search(r"(M-\d+)", f.get("Macro e ambito", ""))
        cur_cat["macro"] = mm.group(1) if mm else None
        ha = f.get("Mani e attacco")
        if ha:
            cur_cat["hands"] = num(ha.split(";")[0])
            cur_cat["ap"] = num(ha.split(";")[1])
        else:  # spada versatile: due assetti
            cur_cat["hands"] = [1, 2]
            cur_cat["ap"] = [1, 2]
            cur_cat["macro"] = ["M-7", "M-4"]
        cur_cat["damage_type"] = f.get("Tipo")
        rng = f.get("Portata", "")
        rr = re.findall(r"\d+", rng)
        cur_cat["range_m"] = [int(x) for x in rr]
        cur_cat["ammo"] = f.get("Munizione")
        cur_cat["capacity"] = f.get("Capacità")
        cur_cat["magazine"] = f.get("Caricatore incluso")
        cur_cat["text"] = note
        continue
    if re.match(r"^(WM|WC|WD|WF)-", ln):
        head, f, note, raw = parse_fields(ln)
        hp = head.split(DASH)
        wid = hp[0].strip()
        cat = cur_cat
        if wid == "WM-01":
            cat = {"id": "WM-01-IMPROV", "name": "Randello (impiego improvvisato)",
                   "macro": "M-5", "macro_text": f.get("Macro e ambito"), "hands": num(f.get("Mani")),
                   "ap": num(f.get("Attacco")), "damage_type": "Contundente",
                   "range_m": [1], "ammo": None, "capacity": None, "magazine": None,
                   "section": "VIII.2.28"}
            categories.append(cat)
        gate = f.get("Gate CAP") or f.get("Gate CAP M-5")
        dmg_raw = f.get("Danno", "")
        dmg_clean = dmg_raw.replace(" Contundente", "")
        modes = [x.strip() for x in dmg_clean.split("/")]
        dm = [dice_stats(x) for x in modes]
        w = {"id": wid, "name": DASH.join(x.strip() for x in hp[1:]), "category": cat["id"],
             "category_name": cat["name"], "section": cat.get("section"),
             "band": f.get("Fascia"), "gate_cap": num(gate), "macro": cat.get("macro"),
             "macro_text": cat.get("macro_text"),
             "hands": cat.get("hands"), "ap": cat.get("ap"),
             "damage_type": cat.get("damage_type"), "range_m": cat.get("range_m"),
             "ammo": cat.get("ammo"), "capacity": num(cat.get("capacity")) if cat.get("capacity") else None,
             "magazine_included": cat.get("magazine"),
             "damage_raw": dmg_raw, "damage_modes": dm,
             "pen": num(split_text(f.get("PEN", ""))[0]),
             "ip_max": 6, "mass_kg": num(f.get("Massa")),
             "price_cr": num(f.get("Prezzo")), "price_micro": to_micro(num(f.get("Prezzo"))),
             "text": note, "line": i + 1}
        w.update(parse_pwr(ln) or {})
        w["recipe_id"] = "RCF-" + wid
        weapons.append(w)

# ammo + magazines
ammo, mags = [], []
for i, ln in enumerate(LINES):
    if ln.startswith("AMM-") and " | Massa:" in ln:
        head, f, note, raw = parse_fields(ln)
        aid, name = head.split(DASH, 1)
        ammo.append({"id": aid.strip(), "name": name.strip(), "mass_per_round_kg": num(f["Massa"]),
                     "price_per_lot_cr": num(f["Prezzo"]), "price_per_lot_micro": to_micro(num(f["Prezzo"])),
                     "lot_size": 10, "compatibility": [x.strip() for x in f["Compatibilità"].split(";")],
                     "price_unit_text": f.get("Unità di prezzo"), **(parse_pwr(ln) or {}),
                     "recipe_id": "RCF-" + aid.strip(), "line": i + 1})
    if re.match(r"^CMG-[A-Z0-9]+ \| Massa", ln):
        head, f, note, raw = parse_fields(ln)
        mags.append({"id": head.strip(), "mass_kg": num(f["Massa"]), "price_cr": num(f["Prezzo"]),
                     "price_micro": to_micro(num(f["Prezzo"])),
                     "capacity": num(f["Capacità"]), "ammo": f["Munizione"], "category": f["Categoria"],
                     "ip_max": 3, **(parse_pwr(ln) or {}), "recipe_id": "RCF-" + head.strip(), "line": i + 1})

# --------------------------------------------------------------- armor/shields
armor, shields = [], []
for i, ln in enumerate(LINES):
    if re.match(r"^ARM-[A-Z0-9-]+ —", ln):
        head, f, note, raw = parse_fields(ln)
        aid, name = head.split(DASH, 1)
        cls = "leggera" if "leggera" in name else ("media" if "media" in name else "pesante")
        armor.append({"id": aid.strip(), "name": name.strip(), "class": cls,
                      "mass_kg": num(f["Massa"]), "ip_max": num(f["IP massimi"]),
                      "price_cr": num(f["Prezzo"]), "price_micro": to_micro(num(f["Prezzo"])),
                      "gate_cap_m6": num(f["Gate CAP M-6"]), "pa": num(f["PA integra"]),
                      "encumbrance_penalty": None, "movement_penalty": None,
                      "donning_s": {"leggera": [60, 30], "media": [180, 60], "pesante": [300, 90]}[cls],
                      **(parse_pwr(ln) or {}), "recipe_id": "RCF-" + aid.strip(), "line": i + 1})
    if re.match(r"^SHD-[A-Z0-9-]+ —", ln):
        head, f, note, raw = parse_fields(ln)
        sid, name = head.split(DASH, 1)
        shields.append({"id": sid.strip(), "name": name.strip(), "category": "CAT-S01",
                        "mass_kg": num(f["Massa"]), "ip_max": num(f["IP massimi"]),
                        "price_cr": num(f["Prezzo"]), "price_micro": to_micro(num(f["Prezzo"])),
                        "gate_cap_m6": num(f.get("Gate CAP M-6")), "pa_passive": 0, "hands": 1,
                        **(parse_pwr(ln) or {}), "recipe_id": "RCF-" + sid.strip(), "line": i + 1})

# --------------------------------------------------------------- items
items = []
ITEM_RE = re.compile(r"^((?:OGG|DEV|FOC|DOS|LAB)-[A-Z0-9-]+) — ([^|]+?) \|")
for i, ln in enumerate(LINES):
    m = ITEM_RE.match(ln)
    if not m:
        continue
    head, f, note, raw = parse_fields(ln)
    iid = m.group(1)
    it = {"id": iid, "name": m.group(2).strip(), "section": find_section(i),
          "mass_kg": num(f.get("Massa")), "ip_max": num(f.get("IP massimi")),
          "price_cr": num(f.get("Prezzo")), "price_micro": to_micro(num(f.get("Prezzo"))),
          "materials": [x.strip() for x in f["Materiali"].split(";")] if "Materiali" in f else None,
          "hands_or_position": f.get("Mani o posizione") or f.get("Mani o impiego") or f.get("Posizione"),
          "consumption": f.get("Consumo"), "text": note, "line": i + 1}
    it.update(parse_pwr(ln) or {})
    if iid.startswith("DEV-"):
        g = f["Gate preparazione/ricerca/disinnesco"].split("/")
        lp = f["Lordo/PEN"].split("/")
        it.update({"family": f.get("Famiglia"), "gate_prep": num(g[0]), "gate_search": num(g[1]),
                   "gate_disarm": num(g[2]), "search_mod": num(f.get("Ricerca")),
                   "prep_time_min": time_min(f.get("Preparazione", "")),
                   "activation": f.get("Attivazione"), "damage_raw": lp[0].strip(),
                   "damage": dice_stats(lp[0].strip()) if lp[0].strip() != "0" else
                   {"formula": "0", "min": 0, "max": 0, "mean": 0.0, "mean_exact": "0", "is_fixed": True},
                   "pen": num(lp[1]), "damage_type": f.get("Tipo"),
                   "radius_text": split_text(f.get("Raggio o bersaglio", ""))[0]})
    if iid == "OGG-061" or iid == "OGG-062":
        it["pa"] = 0
    if "IP massimi" not in f and iid.startswith("OGG"):
        it["ip_max"] = None
    rcf = "RCF-" + iid
    it["recipe_id"] = rcf if any(r["id"] == rcf for r in recipes) else None
    items.append(it)
# improvised profiles
use_imp = []
for it in items:
    if it["text"] and "Profilo USE-IMP" in it["text"]:
        mm = re.search(r"Profilo (USE-IMP-\d+): (M-\d+) → ([^,]+), (\d) man[oi], (\d) AP, portata (\d+) m, lordo (\d+) (\w+), PEN (\d+)", it["text"])
        use_imp.append({"id": mm.group(1), "item": it["id"], "macro": mm.group(2), "scope": mm.group(3),
                        "hands": int(mm.group(4)), "ap": int(mm.group(5)), "range_m": int(mm.group(6)),
                        "damage": int(mm.group(7)), "damage_type": mm.group(8), "pen": int(mm.group(9))})
obstacles = []
for i, ln in enumerate(LINES):
    m = re.match(r"^(OST-\d+) — ([^|]+) \| PA strutturale: (\d+) \| IP massimi: (\d+)(?: — (.*))?$", ln)
    if m:
        obstacles.append({"id": m.group(1), "name": m.group(2).strip(), "pa_structural": int(m.group(3)),
                          "ip_max": int(m.group(4)), "text": m.group(5)})
alien_pairs = []
for i, ln in enumerate(LINES):
    if ln.startswith("INN-ALI-"):
        head, f, note, raw = parse_fields(ln)
        ids, name = head.split(DASH, 1)
        inn, cat = [x.strip() for x in ids.split("/")]
        alien_pairs.append({"inn_id": inn, "cat_id": cat, "name": name.strip(), "model": f["Modello"],
                            "mass_inn_kg": num(f["Massa INN"]), "mass_cat_kg": num(f["Massa CAT"]),
                            "ip_max_each": num(f["IP massimi di ciascuna parte"]), "pwr_own": 0})
procedures = []  # RIP/DIS specifici, SAN, ACT, sostituzione carica, operazioni Aliene
for i, ln in enumerate(LINES):
    if re.match(r"^(RIP|DIS|REM|CAL)-[A-Z0-9-]+ \|", ln) or (re.match(r"^(SAN-0\d|ACT-[A-Z0-9-]+)[ |]", ln) and " | " in ln) \
            or ln.startswith("Sostituzione della carica di OGG-071"):
        head, f, note, raw = parse_fields(ln)
        pid = head.split(" ")[0] if not head.startswith("Sostituzione") else "OGG-071-RECHARGE"
        p = {"id": pid, "head": head, "fields": {k: v for k, v in f.items() if k != "_free"},
             "free": f.get("_free"), "text": note, "line": i + 1, "section": find_section(i)}
        mm = re.search(r"(?:Componenti|Recupero riuscito):? ([^|—]+)", ln)
        if mm:
            p["components"] = parse_components(mm.group(1))
        mm = re.search(r"Tempo:? ([^|]+)", ln)
        if mm:
            p["time_min"] = time_min(mm.group(1))
        mm = re.search(r"\| (?:Gate )?CAP:? (\d+)", ln)
        if mm:
            p["gate"] = int(mm.group(1))
        mm = re.search(r"\| AP: (\d+)", ln)
        if mm:
            p["ap"] = int(mm.group(1))
        procedures.append(p)

# --------------------------------------------------------------- kits
kits = []
for i, ln in enumerate(LINES):
    m = re.match(r"^(KIT-(?:F\d+|BO-\d+|BG-\d+)) — ([^|]+) \|", ln)
    if not m:
        continue
    head, f, note, raw = parse_fields(ln)
    kid = m.group(1)
    mass = f.get("Massa iniziale") or f.get("Massa totale") or f.get("Massa del kit")
    comp_line = None
    for j in range(i + 1, min(i + 4, len(LINES))):
        if LINES[j].startswith("Composizione:") or LINES[j].startswith("Aggiunte alla dotazione comune:"):
            comp_line = LINES[j]
            break
    comps = []
    if comp_line:
        body = comp_line.split(":", 1)[1]
        for part in body.split(";"):
            mm = re.match(r"\s*([A-Z]{2,4}(?:-[A-Z0-9]+)+) × (\d+)", part)
            comps.append({"id": mm.group(1), "qty": int(mm.group(2))})
    kits.append({"id": kid, "name": m.group(2).strip(), "type": "F" if kid.startswith("KIT-F") else kid.split("-")[1],
                 "declared_mass_kg": num(mass), "declared_price_cr": num(split_text(f.get("Prezzo completo", ""))[0]),
                 "declared_price_micro": to_micro(num(split_text(f.get("Prezzo completo", ""))[0])),
                 "macro_ref": f.get("Raccordo") or f.get("Macro di riferimento"),
                 "personal_object": f.get("Oggetto personale separato"),
                 "includes_common_bo": kid.startswith("KIT-BO"),
                 "components": comps, "text": note, "line": i + 1})
common_bo = None
for i, ln in enumerate(LINES):
    if ln.startswith("Dotazione comune BO |"):
        head, f, note, raw = parse_fields(ln)
        body = ln.split(DASH, 1)[1]
        cc = []
        for part in body.split(";"):
            mm = re.match(r"\s*([A-Z]{2,4}(?:-[A-Z0-9]+)+) × (\d+)", part)
            cc.append({"id": mm.group(1), "qty": int(mm.group(2))})
        common_bo = {"id": "BO-COMMON", "declared_mass_kg": num(f["Massa"]),
                     "declared_price_cr": num(split_text(f["Valore"])[0]), "components": cc, "line": i + 1}

# --------------------------------------------------------------- vehicles
vehicles = []
for i, ln in enumerate(LINES):
    m = re.match(r"^(VCL-\d{3}) — ([^|]+) \|", ln)
    if not m:
        continue
    head, f, note, raw = parse_fields(ln)
    vid = m.group(1)
    sag = [num(x) for x in re.findall(r"\d+(?:,\d+)?", f["Sagoma L × l × h"])]
    g = f["Gate CAP conduzione"]
    v = {"id": vid, "name": m.group(2).strip(), "mass_kg": num(f["Massa"]), "ip_max": num(f["IP massimi"]),
         "price_cr": num(f["Prezzo"]), "price_micro": to_micro(num(f["Prezzo"])),
         "propulsion_env": f["Propulsione e ambiente"], "gate_cap_drive": None if g == "—" else num(g),
         "possession_m35": {"Sì": True, "No": False}.get(f["Possesso M-35"]), "shape_m": sag,
         "seats": num(f["Posti"]), "payload_kg": num(f["Portata"]), "volume_m3": num(f["Volume utile"]),
         "tow_max_kg": num(f["Traino massimo"]), "pa_structural": 0, **(parse_pwr(ln) or {}),
         "recipe_id": "RCF-" + vid, "line": i + 1}
    for j in range(i + 1, i + 4):
        if LINES[j].startswith("Prestazioni " + vid):
            h2, f2, n2, r2 = parse_fields(LINES[j])
            v["sustained_speed"] = f2.get("Velocità sostenuta")
            v["maneuver"] = f2.get("Manovra")
            v["consumption_l_100km"] = num(f2.get("Consumo")) if f2.get("Consumo") else None
            v["tank_l"] = num(f2.get("Serbatoio")) if f2.get("Serbatoio") else None
            v["declared_range_km"] = f2.get("Autonomia con pieno")
            v["performance_text"] = n2
    vehicles.append(v)
veh_econ = []
for i, ln in enumerate(LINES):
    m = re.match(r"^Economia (VCL-\d{3}) \| Componenti manutenzione ([^|]+) \| Massa ([^|]+) \| Materiali ([\d,]+) Cr; servizio ([\d,]+) Cr; totale ([\d,]+) Cr \| Noleggio ([\d,]+) Cr/24 h; deposito ([\d,]+) Cr \| Materiali fabbricazione ([\d,]+) Cr", ln)
    if m:
        veh_econ.append({"id": m.group(1), "maintenance_components": parse_components(m.group(2)),
                         "maintenance_mass_kg": num(m.group(3)), "materials_cr": num(m.group(4)),
                         "service_cr": num(m.group(5)), "total_cr": num(m.group(6)),
                         "rental_24h_cr": num(m.group(7)), "deposit_cr": num(m.group(8)),
                         "fab_materials_cr": num(m.group(9))})
    if ln.startswith("Economia VCL-012 nuovo"):
        veh_econ.append({"id": "VCL-012", "purchase_cr": 150.0, "rental_24h_cr": 3.0, "deposit_cr": 37.5,
                         "materials_cr": 0.80, "service_cr": 0.75, "total_cr": 1.55,
                         "maintenance_components": [{"code": "MET", "qty": 48}, {"code": "STR", "qty": 32}]})
services = []
for i, ln in enumerate(LINES):
    m = re.match(r"^(SRV-TR-\d\d) ([^|]+) \| Tariffa: ([\d,]+) Cr per ([^—]+) — (.*)$", ln)
    if m:
        services.append({"id": m.group(1), "name": m.group(2).strip(), "rate_cr": num(m.group(3)),
                         "rate_unit": m.group(4).strip(), "text": m.group(5)})

# --------------------------------------------------------------- mounts
mounts, harness, barding = [], [], []
for i, ln in enumerate(LINES):
    m = re.match(r"^(CAV-00\d) — (.+) \| Prezzo ([\d,]+) Cr per animale", ln)
    if m:
        mounts.append({"id": m.group(1), "name": m.group(2).strip(), "price_cr": num(m.group(3)),
                       "price_micro": to_micro(num(m.group(3)))})
    m = re.match(r"^(FIN-00\d|BAR-00\d) — ([^|]+) \|", ln)
    if m:
        head, f, note, raw = parse_fields(ln)
        free = " | ".join(raw)
        d = {"id": m.group(1), "name": m.group(2).strip(), "line": i + 1}
        d["recipients"] = re.search(r"Destinatario ([^|]+)", free).group(1).strip()
        d["mass_kg"] = num(re.search(r"Massa ([\d,]+) kg", free).group(1))
        d["price_cr"] = num(re.search(r"Prezzo ([\d,]+) Cr", free).group(1))
        d["price_micro"] = to_micro(d["price_cr"])
        d["ip_max"] = int(re.search(r"\| IP (\d+)", ln).group(1))
        mm = re.search(r"\| PA ([^|]+)", ln)
        d["pa_text"] = mm.group(1).strip()
        nums = re.findall(r"PA (\d)", ln)
        if m.group(1).startswith("BAR"):
            pa = re.findall(r"(\d) a 6–3 IP; (\d) a 2–1; (\d) a 0", ln)[0]
            d["pa_by_ip"] = {"6-3": int(pa[0]), "2-1": int(pa[1]), "0": int(pa[2])}
        else:
            d["pa"] = 0
        mm = re.search(r"Allestimento (\d+) s; rimozione (\d+) s", ln)
        d["don_s"], d["doff_s"] = int(mm.group(1)), int(mm.group(2))
        d.update(parse_pwr(ln) or {})
        d["recipe_id"] = "RCF-" + m.group(1)
        if j := i + 1:
            if LINES[j + 1] and not LINES[j + 1].startswith("RCF"):
                d["text"] = LINES[j + 1]
        (harness if m.group(1).startswith("FIN") else barding).append(d)
# CAV corporei da VI.16.9 (fonte esterna: solo per controlli di carico)
cav_bodies = []
if os.path.exists(SRC2):
    with open(SRC2, encoding="utf-8") as fh:
        for ln in fh:
            m = re.match(r"^Corpo (CAV-00\d) \| Massa (\d+) kg .*Carico specifico C ([\d,]+) kg .*Traino T (\d+) kg", ln)
            if m:
                cav_bodies.append({"id": m.group(1), "body_mass_kg": int(m.group(2)),
                                   "C_kg": num(m.group(3)), "T_kg": int(m.group(4)), "source": "VI.16.9"})
cav_assetti = []
if os.path.exists(SRC2):
    with open(SRC2, encoding="utf-8") as fh:
        for ln in fh:
            m = re.match(r"^(CAV-00\d) \| (Monta|Basto): finimenti ([\d,]+) kg; (?:cavaliere e suoi beni|merci) ≤([\d,]+) kg.*Acquisti ([\d,]+) Cr", ln)
            if m:
                cav_assetti.append({"cav": m.group(1), "mode": m.group(2), "harness_kg": num(m.group(3)),
                                    "max_load_kg": num(m.group(4)), "purchases_cr": num(m.group(5)), "bar": None})
            m = re.match(r"^(CAV-00\d) \+ (BAR-00\d) \| Monta: cavaliere e beni ≤([\d,]+) kg; acquisti ([\d,]+) Cr.*\| Basto: merci ≤([\d,]+) kg; acquisti ([\d,]+) Cr", ln)
            if m:
                cav_assetti.append({"cav": m.group(1), "mode": "Monta", "bar": m.group(2),
                                    "max_load_kg": num(m.group(3)), "purchases_cr": num(m.group(4))})
                cav_assetti.append({"cav": m.group(1), "mode": "Basto", "bar": m.group(2),
                                    "max_load_kg": num(m.group(5)), "purchases_cr": num(m.group(6))})
            m = re.match(r"^(CAV-00\d) \| Tiro: FIN-004 5 kg .*merci ≤(\d+) kg; veicolo carico massimo (\d+) kg entro T (\d+) \| Acquisti ([\d,]+) Cr", ln)
            if m:
                cav_assetti.append({"cav": m.group(1), "mode": "Tiro", "bar": None, "max_cargo_kg": int(m.group(2)),
                                    "vehicle_total_kg": int(m.group(3)), "T_kg": int(m.group(4)),
                                    "purchases_cr": num(m.group(5))})

# --------------------------------------------------------------- economy
censi, markets = [], []
for ln in LINES:
    m = re.match(r"^(CEN-0\d) — ([^|]+) \| Crediti di creazione: ([\d,]+) Cr — (.*)$", ln)
    if m:
        censi.append({"id": m.group(1), "name": m.group(2).strip(), "creation_credits_cr": num(m.group(3)),
                      "creation_credits_micro": to_micro(num(m.group(3))), "text": m.group(4)})
    m = re.match(r"^(MKT-0\d) — ([^|]+) \| Reputazione minima: ([−+\-]?\d+) — (.*)$", ln)
    if m:
        markets.append({"id": m.group(1), "name": m.group(2).strip(),
                        "min_reputation": int(m.group(3).replace("−", "-")), "assortment": m.group(4)})
rep = []
for ln in LINES:
    if ln.startswith("Reputazione −5 —"):
        for mm in re.finditer(r"Reputazione ([−+]?\d) — ([^.]+)\.", ln):
            rep.append({"value": int(mm.group(1).replace("−", "-")), "label": mm.group(2)})
magic_services = []
for i, ln in enumerate(LINES[2370:2395], start=2370):
    m = re.match(r"^(.+?) \| Prezzo: ([\d,]+) Cr( per [^—]+)? — (.*)$", ln)
    if m:
        magic_services.append({"id": m.group(1).strip(), "price_cr": num(m.group(2)),
                               "price_unit": (m.group(3) or "").strip() or "unità", "text": m.group(4)})

# archetipi III.2.2 (fonte esterna, per il controllo di carico)
archetypes = []
if os.path.exists(SRC1):
    with open(SRC1, encoding="utf-8") as fh:
        L1 = fh.read().split("\n")
    cur = None
    for ln in L1:
        m = re.match(r"^(BO-\d\d) (.+)$", ln)
        if m and int(m.group(1)[3:]) <= 25 and "Custom" not in ln:
            cur = {"id": m.group(1), "name": m.group(2)}
            archetypes.append(cur)
            continue
        if cur is None:
            continue
        m = re.match(r"^Pilastri: ([\d/]+)\.", ln)
        if m and "pillars" not in cur:
            cur["pillars"] = [int(x) for x in m.group(1).split("/")]
        m = re.match(r"^Fonti: .*?(BG-\d\d)", ln)
        if m and "bg" not in cur:
            cur["bg"] = m.group(1)
        m = re.match(r"^Talento: ([A-Z0-9-]+)", ln)
        if m and "talent" not in cur:
            cur["talent"] = m.group(1)
        m = re.search(r"Carico: (\d+) kg \| Crediti residui: ([\d,]+) Cr", ln)
        if m and "carico_kg" not in cur:
            cur["carico_kg"] = int(m.group(1))
            cur["credits_left_cr"] = num(m.group(2))
    bg_censo = {}
    for ln in L1:
        m = re.match(r"^(BG-\d\d) \| [^|]+ \| [^|]+ \| [^|]+ \| (CEN-0\d)", ln)
        if m:
            bg_censo[m.group(1)] = m.group(2)
    for a in archetypes:
        a["censo"] = bg_censo.get(a.get("bg"))

# --------------------------------------------------------------- write
WCAT_DECL = 26
dump("weapons.json", {
    "_meta": meta("VIII.2.1–VIII.2.28", len(weapons),
                  "Danno lordo; damage_modes nell'ordine delle modalità (spada versatile: 1 mano/2 mani; CAT-F07/F08: singolo/raffica). "
                  "Medie esatte con dadi nDk uniformi 1..k (VI.6.2). IP massimi 6 per tutte (VIII.2.1). "
                  "Massa = arma scarica con un caricatore vuoto incluso.",
                  declared=26 * 8 + 25 * 2 + 1 + 1),
    "categories": categories, "weapons": weapons,
    "declared": {"categories": 26, "professional_per_category": 8, "gate_range_professional": [11, 18],
                 "common_variant_gates": [9, 10]}})
dump("ammunition.json", {
    "_meta": meta("VIII.2.29–VIII.2.30", len(ammo) + len(mags),
                  "Munizioni: massa per colpo, prezzo per lotto di 10. Caricatori: 3 IP, PWR 0."),
    "ammunition": ammo, "magazines": mags})
dump("armor.json", {
    "_meta": meta("VIII.3", len(armor) + len(shields),
                  "Set completo 8 pezzi; nessun ingombro/malus a Movimento, Schivata o Target (VIII.3.1): campi encumbrance/movement_penalty = null per dichiarazione. "
                  "Soglie IP: 6–3 PA integra; 2–1 PA−1 (min 0); 0 → PA 0."),
    "armor": armor, "shields": shields})
dump("items.json", {
    "_meta": meta("VIII.4, VIII.6.1–6.3", len(items),
                  "OGG-001–100 (dichiarati cento), DEV 12, FOC 2, DOS 1, LAB 1. Ostacoli OST e coppie Aliene a parte.",
                  declared=100 + 12 + 2 + 1 + 1),
    "items": items, "improvised_profiles": use_imp, "obstacles": obstacles,
    "alien_pairs": alien_pairs, "procedures": procedures})
dump("components.json", {
    "_meta": meta("VIII.9.1–9.3", len(components),
                  "Componenti CMP (unità e prezzo Q1), famiglie MAT, profili LAV. Moltiplicatori qualità Q1..Q4 = 1,2,4,8."),
    "components": components, "families": families, "lav_profiles": lavs,
    "quality_multipliers": {"1": 1, "2": 2, "3": 4, "4": 8},
    "quality_by_gate": {"Q1": [None, 12], "Q2": [13, 14], "Q3": [15, 16], "Q4": [17, 18]}})
dump("kits.json", {
    "_meta": meta("VIII.5", len(kits),
                  "13 funzionali + 25 BO + 16 BG = 54. I kit BO includono la Dotazione comune BO. "
                  "Munizioni nei kit = colpi singoli (prezzo lotto/10).", declared=54),
    "kits": kits, "common_bo": common_bo})
dump("recipes.json", {
    "_meta": meta("VIII.2–VIII.12 (RCF accanto ai modelli), procedure VIII.9.4–9.6", len(recipes),
                  "Bilancio di massa: Σ(q·massa_unità) − scarto = quantità_risultato · massa_prodotto (VIII.9.4). "
                  "Il Target usa il valore operativo della Macro di lavorazione con I (VIII.9.4).", declared=442),
    "recipes": recipes,
    "formulas": {
        "rip_gate": "max(7, Gfab - 2)", "rip_qty": "max(1, floor(q / Imax))",
        "rip_time_min": "max(5, floor(tprod / (4 * Imax)))",
        "rip_service_micro": "max(1, floor(Pmicro / (3 * Imax)))",
        "dis_time_min": "max(5, floor(tprod / 4))",
        "dis_R": "floor(M_g * (I + 1) / (20 * (Imax + 1)))",
        "dis_quality": "max(1, Q - 1)",
        "fail_recovery": "floor(q / 2) per componente; Fumble 0"}})
dump("vehicles.json", {
    "_meta": meta("VIII.11", len(vehicles), "VCL-001–012 (dodici dichiarati).", declared=12),
    "vehicles": vehicles, "economy": veh_econ, "transport_services": services,
    "terrain_factors": {"regolare": "1", "difficile": "3/4", "molto difficile": "1/2", "impraticabile": "0"},
    "formulas": {"range_km": "100*F/c", "fuel_l_for_d": "d*c/100", "tow_consumption_mult": "5/4 (VCL-006..008)",
                 "idle_hour_consumption": "consumo per 10 km", "ip_reduced_band": "1..floor(Imax/3): v e manovra x1/2, -1 Target",
                 "maintenance_qty": "max(1, floor(q/100)) per componente", "rental_24h_micro": "floor(Pmicro/50)",
                 "deposit": "P/4", "maintenance_service_micro": "floor(Pmicro/200)",
                 "maintenance_debt": "a 200 km debito; -1 IP per ogni blocco completo di 50 km oltre",
                 "fuel_mass_kg_per_l": 0.8, "refuel_min_per_l": 1}})
dump("mounts_gear.json", {
    "_meta": meta("VIII.12 (+ corpi CAV da VI.16.9 solo per controlli)", len(mounts) + len(harness) + len(barding),
                  "CAV 5, FIN 4, BAR 2."),
    "mounts": mounts, "harness": harness, "barding": barding,
    "cav_bodies_VI_16_9": cav_bodies, "cav_assetti_VI_16_9_4": cav_assetti})
dump("economy.json", {
    "_meta": meta("VIII.8, VIII.6.4, VIII.9.5, VIII.11.6", len(censi), "Otto Censi; unità intera = microcredito.", declared=8),
    "currency": {"units": [{"name": "Macrocredito", "micro": 1000}, {"name": "Credito (Cr)", "micro": 100},
                           {"name": "minicredito", "micro": 10}, {"name": "microcredito", "micro": 1}],
                 "statement": "1 Macrocredito = 10 Crediti = 100 minicrediti = 1000 microcrediti; 1 µ = 0,01 Cr"},
    "censi": censi, "markets": markets, "reputation_scale": rep, "magic_services": magic_services,
    "formulas": {"current_price_micro": "Pmicro*(I+1)/(Imax+1) (senza floor anticipato)",
                 "resale_micro": "floor(Pcurrent_micro/2)", "kit_price": "somma dei componenti"},
    "archetypes_III_2_2": archetypes})
print("weapons", len(weapons), "ammo", len(ammo), "mags", len(mags), "armor", len(armor), "shields", len(shields),
      "items", len(items), "kits", len(kits), "recipes", len(recipes), "vehicles", len(vehicles),
      "mounts", len(mounts), "harness", len(harness), "barding", len(barding), "components", len(components),
      "censi", len(censi), "archetypes", len(archetypes), "procedures", len(procedures))
