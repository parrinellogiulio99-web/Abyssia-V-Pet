"""Genera il PDF del gioco completo LB2 da docs/gioco_LB2.

Pipeline: Markdown (capitoli promossi a titoli di primo livello) -> HTML (pandoc, indice
automatico) -> PDF A4 (Chromium via Playwright, numeri di pagina).
Uso: python3 tools/edizione/genera_pdf.py
"""
from __future__ import annotations

import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "docs", "gioco_LB2")
OUT_PDF = os.path.join(ROOT, "docs", "3D6_ABYSSIS_LB2_Gioco_completo.pdf")
BUILD = os.path.join(ROOT, "build")

PARTS = [
    ("01_Capitoli_I-IV_Motore_Pilastri_Creazione_Macro.md", None),
    ("02_Capitoli_V-VI_Talenti_Combattimento.md", None),
    ("03_Capitolo_VII_Magia.md", None),
    ("04_Capitolo_VIII_Equipaggiamento.md", None),
    ("05_Capitolo_IX_PWR_Definizioni.md", None),
    ("06_Capitolo_X_Sopravvivenza.md", None),
    ("07_Capitoli_XI-XV_Guida_Bestiario_Faglie_Condizioni_Schede.md", None),
    ("08_Appendici_operative.md", "Appendici operative"),
]

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
html { font-family: 'DejaVu Serif', serif; font-size: 9.6pt; line-height: 1.38; color: #111; }
body { margin: 0; }
h1 { font-family: 'DejaVu Sans', sans-serif; font-size: 20pt; color: #3a1d5c; border-bottom: 2px solid #3a1d5c;
     page-break-before: always; margin-top: 0; padding-top: 4mm; }
h2 { font-family: 'DejaVu Sans', sans-serif; font-size: 13pt; color: #3a1d5c; margin-top: 7mm; page-break-after: avoid; }
h3 { font-family: 'DejaVu Sans', sans-serif; font-size: 11pt; color: #222; margin-top: 5mm; page-break-after: avoid; }
h4 { font-family: 'DejaVu Sans', sans-serif; font-size: 10pt; margin-top: 4mm; page-break-after: avoid; }
p { margin: 0 0 2.2mm 0; text-align: justify; hyphens: auto; orphans: 2; widows: 2; }
strong { color: #2a1240; }
table { border-collapse: collapse; width: 100%; margin: 3mm 0; font-size: 8.8pt; page-break-inside: auto; }
th, td { border: 0.4pt solid #999; padding: 1.2mm 1.8mm; vertical-align: top; }
th { background: #ece6f3; }
tr { page-break-inside: avoid; }
pre { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.6pt; white-space: pre-wrap; background: #f6f4f9;
      padding: 3mm; border: 0.4pt solid #ccc; }
ul, ol { margin: 0 0 2.2mm 0; }
.cover { page-break-after: always; text-align: center; padding-top: 55mm; }
.cover h1 { page-break-before: avoid; border: none; font-size: 34pt; }
.cover .sub { font-size: 14pt; color: #444; margin-top: 8mm; }
nav#TOC { page-break-before: always; page-break-after: always; font-family: 'DejaVu Sans', sans-serif; font-size: 9pt; }
nav#TOC > ul { list-style: none; padding-left: 0; }
nav#TOC ul ul { list-style: none; padding-left: 6mm; font-size: 8.4pt; }
nav#TOC a { color: #111; text-decoration: none; }
nav#TOC::before { content: 'Indice'; display: block; font-size: 20pt; color: #3a1d5c; font-weight: bold;
                  border-bottom: 2px solid #3a1d5c; margin-bottom: 4mm; }
a { color: #3a1d5c; }
"""

CHAPTER_RE = re.compile(r"^(Capitolo [IVXL]+ .+)$")


def promote(md: str, title_if_none: str | None = None) -> str:
    """Capitoli (righe 'Capitolo N ...') -> h1; titoli esistenti scendono di un livello."""
    out = []
    first_chapter_seen = False
    for line in md.splitlines():
        m = CHAPTER_RE.match(line.strip())
        if m and not line.startswith("#") and len(line) < 120:
            out.append("# " + m.group(1))
            first_chapter_seen = True
            continue
        if line.startswith("#"):
            line = "#" + line
        elif re.match(r"^BO-\d\d [A-ZÀ-Ý][^|]{2,40}$", line.strip()):
            line = "### " + line.strip()          # archetipi prefabbricati come sottotitoli
        out.append(line)
    text = "\n".join(out)
    if title_if_none and not first_chapter_seen:
        text = f"# {title_if_none}\n\n" + text
    return text


def _wrap(x: str) -> str:
    x = x.strip()
    return f"({x})" if re.search(r"[ +−\-×·]", x) else x


def tex_to_text(tex: str) -> str:
    """Converte le formule LaTeX semplici del manuale in testo tipografico leggibile."""
    t = tex
    for _ in range(4):
        t = re.sub(r"\\text\{([^{}]*)\}", r"\1", t)
    for _ in range(4):
        t = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", lambda m: f"{_wrap(m.group(1))}/{_wrap(m.group(2))}", t)
    t = t.replace("\\left\\lfloor", "⌊").replace("\\right\\rfloor", "⌋")
    t = t.replace("\\lfloor", "⌊").replace("\\rfloor", "⌋").replace("\\times", "×").replace("\\%", "%")
    t = t.replace("\\left(", "(").replace("\\right)", ")").replace("\\cdot", "·")
    t = re.sub(r"\s+", " ", t).strip()
    return t


def demath(md: str) -> str:
    return re.sub(r"\$\$?([^$]+?)\$\$?", lambda m: "**" + tex_to_text(m.group(1)) + "**" if "\\" in m.group(1) else m.group(0), md)


def build_markdown() -> str:
    front = open(os.path.join(SRC, "00_Frontespizio_LB2.md"), encoding="utf-8").read()
    front = re.sub(r"(?m)^# .*\n", "", front, count=1)
    front = re.sub(r"(?m)^## (.*)$", r"# Nota sull'edizione\n\n**\1**", front, count=1)
    front = re.sub(r"(?m)^([^\n-][^\n]*)\n(- )", r"\1\n\n\2", front)
    chunks = [front]
    for fname, title in PARTS:
        chunks.append(demath(promote(open(os.path.join(SRC, fname), encoding="utf-8").read(), title)))
    scr = open(os.path.join(SRC, "09_Schermo_della_Guida.txt"), encoding="utf-8").read()
    chunks.append("# Schermo della Guida\n\n```\n" + scr.strip() + "\n```\n")
    return "\n\n".join(chunks)


def main():
    os.makedirs(BUILD, exist_ok=True)
    md_path = os.path.join(BUILD, "LB2.md")
    html_path = os.path.join(BUILD, "LB2.html")
    css_path = os.path.join(BUILD, "LB2.css")
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(build_markdown())
    with open(css_path, "w", encoding="utf-8") as fh:
        fh.write(CSS)
    cover = os.path.join(BUILD, "cover.html")
    with open(cover, "w", encoding="utf-8") as fh:
        fh.write('<div class="cover"><h1>3D6 ABYSSIS</h1><div class="sub">Gioco completo — Edizione LB2<br/>'
                 'revisionata e ottimizzata<br/><br/>29 novembre 2026</div></div>')
    subprocess.run(["pandoc", md_path, "-f", "markdown-implicit_figures", "-t", "html5", "-s", "--toc", "--toc-depth=2",
                    "--metadata", "title=3D6 ABYSSIS — Gioco completo LB2", "--metadata", "lang=it",
                    "-B", cover, "-c", "LB2.css", "-o", html_path], check=True)
    # nasconde il titolo generato da pandoc (la copertina lo sostituisce)
    html = open(html_path, encoding="utf-8").read()
    html = re.sub(r'<header id="title-block-header">.*?</header>', "", html, flags=re.S)
    with open(html_path, "w", encoding="utf-8") as fh:
        fh.write(html)
    js = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stampa_pdf.js")
    subprocess.run(["node", js, html_path, OUT_PDF], check=True, cwd=BUILD)
    from pypdf import PdfReader
    n = len(PdfReader(OUT_PDF).pages)
    print(f"PDF scritto: {OUT_PDF} ({n} pagine, {os.path.getsize(OUT_PDF) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
