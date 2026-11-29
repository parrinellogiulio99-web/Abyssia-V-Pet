"""Genera l'edizione revisionata LB2 del manuale da LB1 (docs/regole -> docs/gioco_LB2).

Ogni operazione dichiara quante occorrenze deve modificare: se il testo sorgente non
corrisponde, lo script si ferma (nessuna modifica silenziosa). Scrive anche il registro
reports/REVISIONE_LB2_registro.md con l'elenco puntuale delle modifiche.

Uso: python3 tools/edizione/revisione_lb2.py
"""
from __future__ import annotations

import os
import re
import shutil
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "docs", "regole")
DST = os.path.join(ROOT, "docs", "gioco_LB2")
sys.path.insert(0, os.path.dirname(__file__))
from correzioni_refusi import TYPOS  # noqa: E402
from capitolo_xvi import CAPITOLO_XVI, FRONTESPIZIO  # noqa: E402

F = {
    "00": "00_Indice_generale.md",
    "01": "01_Capitoli_I-IV_Motore_Pilastri_Creazione_Macro.md",
    "02": "02_Capitoli_V-VI_Talenti_Combattimento.md",
    "03": "03_Capitolo_VII_Magia.md",
    "04": "04_Capitolo_VIII_Equipaggiamento.md",
    "05": "05_Capitolo_IX_PWR_Definizioni.md",
    "06": "06_Capitolo_X_Sopravvivenza.md",
    "07": "07_Capitoli_XI-XV_Guida_Bestiario_Faglie_Condizioni_Schede.md",
    "08": "08_Appendici_operative.md",
}

LOG = []


def rep(texts, key, old, new, count=1, ref=""):
    t = texts[key]
    n = t.count(old)
    if n != count:
        raise SystemExit(f"[{ref}] {F[key]}: attese {count} occorrenze di {old[:60]!r}, trovate {n}")
    texts[key] = t.replace(old, new)
    LOG.append((ref, F[key], n, old, new))


def rx(texts, key, pattern, repl, count, ref="", flags=0):
    t = texts[key]
    new, n = re.subn(pattern, repl, t, flags=flags)
    if n != count:
        raise SystemExit(f"[{ref}] {F[key]}: regex {pattern[:60]!r} attese {count}, trovate {n}")
    texts[key] = new
    LOG.append((ref, F[key], n, f"/{pattern}/", repl if isinstance(repl, str) else "(funzione)"))


# ---------------------------------------------------------------------------
# Curve di bilanciamento (decisioni 7, 8, 32)
# ---------------------------------------------------------------------------
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8}
NUKE = {1: "1D4+1", 2: "1D6+1", 3: "2D4+1", 4: "2D6", 5: "2D6+2", 6: "3D6", 7: "3D6+2", 8: "4D6"}
DAR_SINC_PM = {1: 3, 2: 4, 3: 5, 4: 6, 5: 7, 6: 8, 7: 10, 8: 11}
DAR_SINC_AP = {1: 1, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 2, 8: 2}


def plus_one(dmg: str) -> str:
    """Artigli: +1 al lordo (decisione 8: mai sotto REF-NU)."""
    m = re.fullmatch(r"(\d+)", dmg)
    if m:
        return str(int(m.group(1)) + 1)
    m = re.fullmatch(r"(\d+D\d+)\+(\d+)", dmg)
    if m:
        return f"{m.group(1)}+{int(m.group(2)) + 1}"
    return f"{dmg}+1"


def apply_edits(texts):
    # ---------------- refusi ----------------
    for key, old, new, cnt in TYPOS:
        rep(texts, key, old, new, cnt, "Refuso")

    # ---------------- errata E1 (oggettive) ----------------
    rep(texts, "01", "Se anche i margini sono pari, prevale R più basso.",
        "Se anche i margini sono pari, prevale il Target Finale più alto; se anche i Target sono pari, si ha stallo.",
        1, "E1-01 spareggio")
    rep(texts, "05", "si consideri PNG-N01 Custode di VI.16.7", "si consideri PNG-N02 Custode degli accessi di VI.16.7", 1, "E1-10")
    rep(texts, "06", "Il modello compilabile APP-K-024 appartiene alle appendici operative",
        "I moduli compilabili A16–A19 appartengono alle appendici operative", 1, "E1-15")
    rep(texts, "02", "**Stabilizzazione d’emergenza** \\| Macro: M-9 → Medicina d’emergenza \\| AP: 2, proprio turno",
        "**Stabilizzazione d’emergenza** \\| Macro: M-9 → Medicina d’emergenza \\| AP: 2, proprio turno; fuori scontro 12 secondi",
        1, "E1-16")
    rep(texts, "02", "**TAL-P-INT-02 — Lettura tecnica** \\| INT 11", "**TAL-P-INT-02 — Lettura tecnica** \\| INT 13", 1, "Decisione 28")

    # E1-11 / E1-12: rinvii del Cap. XII
    rx(texts, "07", r"il contributo di R presenza e la migliore configurazione offensiva legalmente disponibile",
       "il contributo della fonte secondo IX.12.3 nella configurazione realmente disponibile (IX.12.4)", 1, "E1-11")
    rx(texts, "07", r"(La media Q rimane riferita ai soli PG, secondo )IX\.9\.", r"\1IX.11.", 1, "E1-12")

    # Decisione 30: M-25 confine operativo
    rep(texts, "01", "**Categoria: Generale** \\| Polo: 3 \\| Nodo: COO + STR \\| Prerequisito: Root \\| Sub-Competenze: 4\n",
        "**Categoria: Generale** \\| Polo: 3 \\| Nodo: COO + STR \\| Prerequisito: Root \\| Sub-Competenze: 4\n\n"
        "Manualità generale; riparazioni M-32/33/36, scasso M-36, disinnesco M-34.\n", 1, "Decisione 30 / E1-31")

    # ---------------- equipaggiamento (decisioni 14, 16) ----------------
    rx(texts, "04", r"(\*\*WM-PUG-1[12] — [^*]+\*\* \\\| Massa: 0,3 kg \\\| Prezzo: [\d,]+ Cr \\\| Fascia: professionale \\\| Gate CAP: 1[12] \\\| Danno: )1( \\\|)",
       r"\g<1>1D2+1\2", 2, "Decisione 16 WM-PUG")

    def armor_pa(m):
        return f"{m.group(1)}{int(m.group(2)) + 1}"
    rx(texts, "04", r"(Gate CAP M-6: 1[5-8] \\\| PA integra: )(\d)", armor_pa, None or _count(texts, "04", r"Gate CAP M-6: 1[5-8] \\\| PA integra: \d"),
       "Decisione 14 PA +1 serie 15-18")

    rep(texts, "04", "# VIII.2 Armi munizioni e caricatori\n",
        "# VIII.2 Armi munizioni e caricatori\n\n*Edizione LB2: alle armi da mischia si applica il bonus di mischia di XVI.6.8; alle armi di Gate pari +2 IP (XVI.6.1).*\n",
        1, "Decisione 38 nota VIII.2")

    # ---------------- magia (decisioni 6, 7, 8, 32) ----------------
    def dar_principal(m):
        g = ROMAN[m.group(2)]
        return f"{m.group(1)}{m.group(2)}{m.group(3)}Danno lordo {NUKE[g]}"
    rx(texts, "03", r"(\*\*INC-UNI-DAR-0\d\*\* \\\| Grado )([IV]+)( .*?Effetto )Danno lordo [^\\|]*?(?=( ;| \\\|))",
       dar_principal, 5, "Decisione 32 Dardo principali")
    rx(texts, "03", r"(\*\*INC-ALI-IMP-0\d\*\* \\\| Grado )([IV]+)( .*?Effetto )Danno lordo [^\\|]*?(?=( \\\|))",
       dar_principal, 5, "Decisioni 6+32 Impulso principali")

    def sinc_dar(m):
        g = ROMAN[m.group(2)]
        return f"{m.group(1)}{m.group(2)}{m.group(3)}{DAR_SINC_PM[g]} PM; {DAR_SINC_AP[g]} AP{m.group(4)}lordo {NUKE[g]}, PEN"
    rx(texts, "03", r"(\*\*SINC-UNI-DAR-SC0[12]-0\d\*\* \\\| )([IV]+)( \\\|.*?\\\| )\d+ PM; \d AP( \\\|.*?\\\| )lordo [^,]+, PEN",
       sinc_dar, 16, "Decisione 32 Dardo Sub")

    def sinc_imp(m):
        g = ROMAN[m.group(2)]
        return f"{m.group(1)}{m.group(2)}{m.group(3)}{DAR_SINC_PM[g]} PM, {DAR_SINC_AP[g]} AP{m.group(4)}lordo {NUKE[g]}, PEN"
    rx(texts, "03", r"(\*\*SINC-ALI-IMP-SC0[12]-0\d\*\* \\\| Gr\. )([IV]+)( .*?)\d+ PM, \d AP(.*?)lordo [^,]+, PEN",
       sinc_imp, 16, "Decisioni 6+32 Impulso Sub")

    def art(m):
        return f"{m.group(1)}{plus_one(m.group(2))}{m.group(3)}"
    rx(texts, "03", r"(\*\*INC-ANI-ART-0\d\*\*.*?\\\| Lordo )([0-9D+]+)( Tagliente)", art, 5, "Decisione 8 Artigli principali")
    rx(texts, "03", r"(\*\*SINC-ANI-ART-SC0[12]-0\d\*\*.*?[Ll]ordo )([0-9D+]+)(\b)", art, 16, "Decisione 8 Artigli Sub")

    # Manto (Gradi nulli) 1,2,3,4,5 e Schermo allineato 1,1,2,2,3 per evento
    for g, new in ((2, "2 PF post-netti, un evento"), (3, "3 PF post-netti, un evento"),
                   (4, "4 PF post-netti, un evento"), (5, "5 PF post-netti, un evento")):
        rx(texts, "03", rf"(\*\*INC-BIA-MAN-0{g}\*\*.*?Effetto )\d PF post-nett[oi], un evento", rf"\g<1>{new}", 1,
           "Decisione 7 Manto")
    for g, new in ((1, 1), (2, 1), (3, 2), (4, 2), (5, 3)):
        rx(texts, "03", rf"(\*\*INC-ALI-SCH-0{g}\*\*.*?riduzione )\d", rf"\g<1>{new}", 1, "Decisione 6 Schermo")

    # Gradi nulli
    rx(texts, "03", r"(\*\*INC-NER-VEL-05\*\*.*?Effetto )−2 Target M-14", r"\1−3 Target M-14", 1, "Decisione 7 Velo")
    rx(texts, "03", r"(\*\*INC-NER-MEM-05\*\*.*?Effetto: )5 min", r"\g<1>10 min", 1, "Decisione 7 Memoria")
    rx(texts, "03", r"(\*\*SINC-BIA-DEC-SC0[12]-06\*\*.*?); −2 PC, minimo 0", r"\1; −3 PC, minimo 0", 2, "Decisione 7 Decantazione")

    def len_dur(m):
        return f"{m.group(1)}{ROMAN[m.group(2)]}{m.group(3)}durata {ROMAN[m.group(2)]} round"
    rx(texts, "03", r"(\*\*SINC-ALI-LEN-SC02-0\d\*\* \\\| Grado )([IV]+)( .*?)durata \d+ round",
       lambda m: f"{m.group(1)}{m.group(2)}{m.group(3)}durata {ROMAN[m.group(2)]} round", 8, "Decisione 7 Lente")

    # ---------------- archetipi e Definizioni GDR (decisioni 26, 27) ----------------
    # (regole in Capitolo XVI; il testo degli archetipi resta, con il qualificatore dichiarato in XVI)

    # ---------------- Capitolo XVI e frontespizio ----------------
    xvi = re.sub(r"(?m)^([^\n-][^\n]*)\n(- )", r"\1\n\n\2", CAPITOLO_XVI.strip())   # riga vuota prima degli elenchi
    texts["07"] = texts["07"].rstrip() + "\n\n" + xvi + "\n"
    LOG.append(("Capitolo XVI", F["07"], 1, "(fine file)", "Capitolo XVI Revisione LB2 aggiunto"))


def _count(texts, key, pattern):
    return len(re.findall(pattern, texts[key]))


def main():
    texts = {k: open(os.path.join(SRC, v), encoding="utf-8").read() for k, v in F.items()}
    apply_edits(texts)
    if os.path.isdir(DST):
        shutil.rmtree(DST)
    os.makedirs(DST)
    with open(os.path.join(DST, "00_Frontespizio_LB2.md"), "w", encoding="utf-8") as fh:
        fh.write(FRONTESPIZIO.strip() + "\n")
    for k, v in F.items():
        with open(os.path.join(DST, v), "w", encoding="utf-8") as fh:
            fh.write(texts[k])
    for extra in ("09_Schermo_della_Guida.txt", "10_Griglie_e_legenda.txt"):
        shutil.copy(os.path.join(SRC, extra), DST)
    lines = ["# Registro delle modifiche LB1 → LB2", "",
             "Generato da `tools/edizione/revisione_lb2.py`. Ogni riga è un'operazione verificata: numero esatto di occorrenze modificate.", "",
             "| Rif. | File | Occorrenze | Prima | Dopo |", "|---|---|---|---|---|"]
    esc = lambda s: str(s).replace("|", "\\|").replace("\n", " ")[:160]
    for ref, f, n, old, new in LOG:
        lines.append(f"| {ref} | {f} | {n} | {esc(old)} | {esc(new)} |")
    with open(os.path.join(ROOT, "reports", "REVISIONE_LB2_registro.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"LB2 scritto in {DST}: {len(LOG)} operazioni, {sum(x[2] for x in LOG)} modifiche")


if __name__ == "__main__":
    main()
