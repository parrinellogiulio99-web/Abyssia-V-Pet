"""Esegue tutte le verifiche: test del motore (pytest) e checks.py di ogni area di analisi.

Uso: python3 tools/verifica_tutto.py
Le asserzioni fallite dei checks.py corrispondono ad anomalie del manuale documentate
in analisi/<area>/anomalie.md (attese finche' l'autore non corregge il testo).
"""
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EXPECTED_FAILS = {  # anomalie note del testo LB1 (vedi reports/VALIDAZIONE.md)
    "cap03-04_creazione_macro": 1, "cap05_talenti": 0, "cap06_combattimento": 0, "cap07_magia": 0,
    "cap08_equipaggiamento": 1, "cap09-12_pwr_bestiario": 7, "cap10-15_sopravvivenza_campagna_condizioni": 7,
}


def parse_counts(text):
    m = re.search(r"superate[:\s]+(\d+)[^\d]+(\d+)\s*fallit", text, re.I) or \
        re.search(r"(\d+)\s+asserzioni superate,\s*(\d+)\s+fallite", text, re.I) or \
        re.search(r"superate:\s*(\d+)\s+fallite:\s*(\d+)", text, re.I) or \
        re.search(r"(\d+)\s+superate,\s*(\d+)\s+fallite", text, re.I)
    if m:
        return int(m.group(1)), int(m.group(2))
    p = re.search(r"superate:\s*(\d+)", text, re.I)
    f = re.search(r"fallite:\s*(\d+)", text, re.I)
    return (int(p.group(1)) if p else None, int(f.group(1)) if f else None)


def main():
    ok = True
    print("== Test del motore (pytest)")
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", os.path.join(ROOT, "tests")], capture_output=True, text=True)
    print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr)
    ok &= r.returncode == 0
    tot_p = tot_f = 0
    for area in sorted(EXPECTED_FAILS):
        d = os.path.join(ROOT, "analisi", area)
        r = subprocess.run([sys.executable, "-I", "checks.py"], cwd=d, capture_output=True, text=True)
        p, f = parse_counts(r.stdout)
        status = "OK" if f == EXPECTED_FAILS[area] else "DIVERSO DALL'ATTESO"
        ok &= f == EXPECTED_FAILS[area]
        tot_p += p or 0
        tot_f += f or 0
        print(f"== {area}: superate {p}, fallite {f} (attese {EXPECTED_FAILS[area]}) -> {status}")
    print(f"\nTOTALE checks: {tot_p} superate, {tot_f} fallite (tutte anomalie note del testo)")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
