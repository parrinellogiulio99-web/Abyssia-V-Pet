"""Calibrazione e confronto PWR vs IPC come predittori dell'esito degli scontri.

Per ogni scontro simulato (gruppi di 2-6 PG prefabbricati contro le 80 tipologie del
Bestiario) registra: ρ_PWR = T/G (G = 359·n, PWR di creazione di ogni BO, IX.6.1),
ρ_IPC di confronto diretto e ρ_IPC di catalogo, ed esito. Stima la pendenza k di
P(vittoria) = 1/(1+ρ^k) per massima verosimiglianza e confronta i predittori con
log-loss, accuratezza e Brier score. Scrive data/cap09-12_pwr_bestiario/ipc_bestiary.json
e reports/pwr_calibrazione.json, usati da reports/PWR_REVISIONE.md.

Uso: python3 tools/calibra_ipc.py [scontri_per_tipologia] [seed]
"""
from __future__ import annotations

import importlib.util
import json
import math
import os
import random
import statistics
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
from abyssis.combat import run_battle  # noqa: E402
from abyssis.pressure import catalog_ipc, encounter_grade, matchup_ratio, unit_terms  # noqa: E402

_spec = importlib.util.spec_from_file_location("sb", os.path.join(ROOT, "tools", "simula_bestiario.py"))
sb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sb)

PG_PWR = 359   # IX.6.1: tutti i 25 BO hanno lo stesso subtotale Pilastri + Macro


def loglik(records, key, k):
    s = 0.0
    for r in records:
        rho = max(1e-9, r[key])
        p = 1.0 / (1.0 + rho ** k)
        p = min(1 - 1e-9, max(1e-9, p))
        s += math.log(p) if r["win"] else math.log(1 - p)
    return s


def fit_k(records, key):
    lo, hi = 0.01, 20.0
    for _ in range(80):     # ricerca ternaria (log-verosimiglianza concava in k)
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if loglik(records, key, m1) < loglik(records, key, m2):
            lo = m1
        else:
            hi = m2
    return (lo + hi) / 2


def metrics(records, key, k):
    n = len(records)
    ll = loglik(records, key, k) / n
    brier = acc = 0.0
    for r in records:
        p = 1.0 / (1.0 + max(1e-9, r[key]) ** k)
        brier += (p - r["win"]) ** 2
        acc += (p >= 0.5) == bool(r["win"])
    return {"k": round(k, 3), "logloss": round(-ll, 4), "brier": round(brier / n, 4), "accuracy": round(acc / n, 4)}


def main(trials=120, seed=7):
    rng = random.Random(seed)
    armed = [a for a in sb.ARCH if sb.armed(a)]
    records = []
    for t in sb.TYPES:
        foes_proto = [sb.build_body(sb.BODIES[b], i) for i, b in enumerate(t["body_ids"])]
        ipc_enemy = catalog_ipc(foes_proto)
        for _ in range(trials):
            n = rng.randint(2, 6)
            pool = armed if rng.random() < 0.5 else sb.ARCH
            party = [sb.build_pc(a, i) for i, a in enumerate(rng.sample(pool, min(n, len(pool))))]
            foes = [sb.build_body(sb.BODIES[b], i) for i, b in enumerate(t["body_ids"])]
            rho_m = matchup_ratio(party, foes)
            rho_c = ipc_enemy / max(1e-9, catalog_ipc(party))
            rho_p = t["published_pwr"]["total"] / (PG_PWR * len(party))
            out = run_battle(party + foes, rng)
            records.append({"type": t["id"], "class": t["class"], "n": len(party),
                            "rho_pwr": rho_p, "rho_ipc": rho_m, "rho_cat": rho_c,
                            "win": 1 if out["winner"] == "PG" else 0,
                            "down": sum(not c.active for c in party) / len(party)})
    res = {}
    for key in ("rho_pwr", "rho_cat", "rho_ipc"):
        k = fit_k(records, key)
        res[key] = metrics(records, key, k)
        res[key]["by_class_accuracy"] = {}
        for cls in ("Singolo", "Gruppo", "Mini Boss", "Boss"):
            sub = [r for r in records if r["class"] == cls]
            res[key]["by_class_accuracy"][cls] = metrics(sub, key, k)["accuracy"]
    # tabella dei Gradi IPC (catalogo) con esito osservato
    grades = {}
    for r in records:
        g = encounter_grade(r["rho_cat"])
        e = grades.setdefault(g, {"n": 0, "win": 0, "down": 0.0})
        e["n"] += 1
        e["win"] += r["win"]
        e["down"] += r["down"]
    grade_table = {g: {"battles": e["n"], "p_win": round(e["win"] / e["n"], 3), "down_share": round(e["down"] / e["n"], 3)}
                   for g, e in sorted(grades.items())}
    # IPC di catalogo per tipologia
    cat = []
    for t in sb.TYPES:
        units = [sb.build_body(sb.BODIES[b], i) for i, b in enumerate(t["body_ids"])]
        terms = [unit_terms(u) for u in units]
        cat.append({"id": t["id"], "name": t["name"], "class": t["class"], "members": len(units),
                    "pwr_total": t["published_pwr"]["total"],
                    "offense_rel": round(sum(o for o, _ in terms), 3),
                    "toughness_rel": round(sum(x for _, x in terms), 3),
                    "ipc": round(catalog_ipc(units), 3)})
    pcs = []
    for a in sb.ARCH:
        c = sb.build_pc(a, 0)
        o, x = unit_terms(c)
        pcs.append({"id": a["id"], "name": a["name"], "pwr_subtotal": PG_PWR, "offense_rel": round(o, 3),
                    "toughness_rel": round(x, 3), "ipc": round(o * x, 3)})
    meta = {"source": "Calcolato da abyssis.pressure (proposta PWR-2) su dati XII.14 e III.2.2/VIII.5",
            "reference": "Combattente R: Attacco 10, Schivata 10, PA 1, 1D6 PEN 0, PF 10, AP 2; IPC(R)=1",
            "model_limits": "niente incantesimi, Talenti attivi, facolta' NAT, seconde fasi, movimento",
            "count_types": len(cat), "count_pcs": len(pcs)}
    with open(os.path.join(ROOT, "data", "cap09-12_pwr_bestiario", "ipc_bestiary.json"), "w", encoding="utf-8") as fh:
        json.dump({"_meta": meta, "types": cat, "archetypes": pcs}, fh, ensure_ascii=False, indent=1)
    out = {"trials_per_type": trials, "seed": seed, "battles": len(records), "predictors": res,
           "grade_table_ipc_catalog": grade_table,
           "win_rate_overall": round(statistics.mean(r["win"] for r in records), 3)}
    with open(os.path.join(ROOT, "reports", "pwr_calibrazione.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(json.dumps(out["predictors"], indent=1))
    print(json.dumps(grade_table, indent=0))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 120, int(sys.argv[2]) if len(sys.argv) > 2 else 7)
