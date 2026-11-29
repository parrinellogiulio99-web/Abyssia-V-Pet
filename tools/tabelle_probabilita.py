"""Genera reports/probabilita.md: tabelle esatte di riuscita, Critico, Fumble e contrapposte.

Uso: python3 tools/tabelle_probabilita.py
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from abyssis import dice  # noqa: E402
from abyssis.resolution import Outcome, contest_distribution, outcome_distribution, success_probability  # noqa: E402

GS = (-3, -2, -1, 0, 1, 2, 3)
LAB = {-3: "Sv III", -2: "Sv II", -1: "Sv I", 0: "Neutro", 1: "Va I", 2: "Va II", 3: "Va III"}


def pct(x: Fraction) -> str:
    return f"{float(x) * 100:.2f}%"


def main() -> str:
    out = ["# Tabelle di probabilità esatte — 3D6 ABYSSIS (LB1)", "",
           "Generate da `tools/tabelle_probabilita.py` per enumerazione completa (frazioni esatte). "
           "Includono Critico naturale su 3, Fumble su 18, Equal riuscito (Cap. I).", ""]
    out += ["## 1. Riuscita per Target Finale e grado netto", "",
            "| T | " + " | ".join(LAB[g] for g in GS) + " |", "|---|" + "---|" * len(GS)]
    for T in range(3, 21):
        out.append(f"| {T} | " + " | ".join(pct(success_probability(T, g)) for g in GS) + " |")
    out += ["", "G ≥ +4: Successo Automatico (100%). G ≤ −4: Fallimento Automatico (0%).", ""]

    out += ["## 2. Probabilità di Critico (R ≤ soglia) e Fumble (R = 18)", "",
            "| Grado | Critico 3 | Critico 3–4 | Critico 3–5 | Fumble | R medio |", "|---|---|---|---|---|---|"]
    for g in GS:
        d = dice.sum_distribution(g)
        c3 = d[3]; c4 = c3 + d[4]; c5 = c4 + d[5]
        mean = sum(r * p for r, p in d.items())
        out.append(f"| {LAB[g]} | {pct(c3)} | {pct(c4)} | {pct(c5)} | {pct(d.get(18, Fraction(0)))} | {float(mean):.3f} |")
    out += [""]

    out += ["## 3. Valore di +1 al Target vs 1 grado di Vantaggio (base neutra)", "",
            "| T | P(T) | P(T+1) | Δ +1 Target | P(T, Va I) | Δ Va I | Equivalente in Target |", "|---|---|---|---|---|---|---|"]
    for T in range(5, 18):
        p0 = success_probability(T); p1 = success_probability(T + 1); pa = success_probability(T, 1)
        eq = next((k for k in range(0, 10) if success_probability(T + k) >= pa), None)
        out.append(f"| {T} | {pct(p0)} | {pct(p1)} | {pct(p1 - p0)} | {pct(pa)} | {pct(pa - p0)} | {('≈ +' + str(eq)) if eq is not None else 'oltre il tetto 99,54%'} |")
    out += ["", "Lettura: al centro della scala un grado di Vantaggio vale circa +2 al Target; agli estremi vale di più "
            "in termini relativi. Utile per tarare talenti e IA.", ""]

    out += ["## 4. Contrapposte generiche (I.3) a gradi neutri: P(vince A) / P(stallo)", "",
            "Righe: Target di A; colonne: Target di B. Regola generale di I.3 con lo spareggio dell'errata E1-01 (a MdS pari prevale il Target più alto), senza la parità favorevole al Difensore del Cap. VI.", "",
            "| A \\ B | " + " | ".join(str(t) for t in range(6, 17, 2)) + " |", "|---|" + "---|" * 6]
    for Ta in range(6, 17, 2):
        cells = []
        for Tb in range(6, 17, 2):
            d = contest_distribution(Ta, 0, Tb, 0)
            cells.append(f"{pct(d[1])} / {pct(d[0])}")
        out.append(f"| {Ta} | " + " | ".join(cells) + " |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    text = main()
    path = os.path.join(os.path.dirname(__file__), "..", "reports", "probabilita.md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"Scritto {os.path.normpath(path)}")
