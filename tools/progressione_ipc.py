"""IPC dei PG di riferimento per Grado (Talenti, Sub-Talenti, incantesimi) e ranghi consigliati.

Uso: python3 tools/progressione_ipc.py -> reports/PROGRESSIONE_IPC.md (+ JSON)
"""
import json, os, statistics, sys, importlib.util
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
from abyssis.reference_pg import reference_pc, reference_party  # noqa: E402
from abyssis.pressure import catalog_ipc, unit_terms, apply_threat_rank, encounter_grade  # noqa: E402
_s = importlib.util.spec_from_file_location("sb", os.path.join(ROOT, "tools", "simula_bestiario.py"))
sb = importlib.util.module_from_spec(_s); _s.loader.exec_module(sb)

GRADES = (1, 5, 9, 13, 17, 21, 25, 29, 33)
ROMAN = {1: "I", 5: "V", 9: "IX", 13: "XIII", 17: "XVII", 21: "XXI", 25: "XXV", 29: "XXIX", 33: "XXXIII"}
EPIC = {"OST-G16", "OST-G17", "OST-G18", "OST-G19", "OST-G20", "OST-MB09", "OST-MB10", "OST-B10"}


def main():
    out = ["# Progressione dei PG e IPC (LB2)", "",
           "Generato da `tools/progressione_ipc.py`. PG di riferimento costruiti con `abyssis/reference_pg.py` dalle matrici "
           "di III.4: combattente (BO-01, mischia M-7), tiratore (BO-25, M-27), lanciatore (BO-09, Scuola Bianca). Includono "
           "Talenti principali, Sub-Talenti, Talenti di Difesa, passivi di PF, incantesimi d'attacco con le curve LB2, bonus di "
           "mischia (XVI.6.8), conversione del Target oltre 18 (XVI.6.9) e Maestrie magiche (XVI.4.9). PM e AP ripartiti in modo "
           "ottimale su 3 round.", "",
           "## Offesa e tenuta per ruolo (unità del Combattente R = 1)", "",
           "| Grado | Combattente off/ten | Tiratore off/ten | Lanciatore off/ten | IPC gruppo (2 comb. + tir. + lanc.) |",
           "|---|---|---|---|---|"]
    party_ipc = {}
    for g in GRADES:
        cells = []
        for r in ("combattente", "tiratore", "lanciatore"):
            o, t = unit_terms(reference_pc(r, g))
            cells.append(f"{o:.2f} / {t:.2f}")
        party_ipc[g] = catalog_ipc(reference_party(g))
        out.append(f"| {ROMAN[g]} | " + " | ".join(cells) + f" | {party_ipc[g]:.0f} |")
    types = [t for t in sb.TYPES if t["id"] not in EPIC]
    ipc = {}
    for t in types:
        units = [sb.build_body(sb.BODIES[b], i) for i, b in enumerate(t["body_ids"])]
        ipc[t["id"]] = [catalog_ipc([apply_threat_rank(u, r) for u in units]) for r in range(4)]
    out += ["", "## Rango consigliato: Grado d'incontro della tipologia mediana di ogni classe", "",
            "| Grado PG | Classe | Base | Veterano | Élite | Leggendario |", "|---|---|---|---|---|---|"]
    table = []
    for g in GRADES:
        P = party_ipc[g]
        for cls in ("Singolo", "Gruppo", "Mini Boss", "Boss"):
            med = [statistics.median(ipc[t["id"]][r] for t in types if t["class"] == cls) for r in range(4)]
            gr = [encounter_grade(m / P) for m in med]
            if all(x == 16 for x in gr) or all(x == 1 for x in gr):
                continue
            table.append((ROMAN[g], cls, gr))
            out.append(f"| {ROMAN[g]} | {cls} | " + " | ".join(str(x) for x in gr) + " |")
    with open(os.path.join(ROOT, "reports", "PROGRESSIONE_IPC.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    with open(os.path.join(ROOT, "reports", "progressione_ipc.json"), "w", encoding="utf-8") as fh:
        json.dump({"party_ipc": {ROMAN[g]: round(v, 1) for g, v in party_ipc.items()},
                   "rank_table": [{"grade": a, "class": b, "grades": c} for a, b, c in table]}, fh, ensure_ascii=False, indent=1)
    print("\n".join(out))


if __name__ == "__main__":
    main()
