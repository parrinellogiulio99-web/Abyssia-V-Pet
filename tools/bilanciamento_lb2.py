"""Verifica del bilanciamento LB2: magia offensiva contro armi, lanciatori nelle simulazioni.

Uso: python3 tools/bilanciamento_lb2.py  -> reports/BILANCIAMENTO_LB2.md
"""
from __future__ import annotations

import importlib.util
import os
import random
import statistics
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
from abyssis.combat import (Attack, Combatant, DamageProfile, OFFENSIVE_QUOTA, expected_net_damage,  # noqa: E402
                            hit_probability, run_battle)
from abyssis.pressure import catalog_ipc  # noqa: E402

_spec = importlib.util.spec_from_file_location("sb", os.path.join(ROOT, "tools", "simula_bestiario.py"))
sb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sb)

LB1_DAR = {1: "2", 2: "1D4", 3: "1D6", 4: "1D6", 5: "2D4", 6: "2D4", 7: "2D6", 8: "2D6"}
LB2_DAR = {1: "1D4+1", 2: "1D6+1", 3: "2D4+1", 4: "2D6", 5: "2D6+2", 6: "3D6", 7: "3D6+2", 8: "4D6"}
DAR_PM = {1: 2, 2: 3, 3: 4, 4: 5, 5: 6, 6: 8, 7: 10, 8: 11}     # principali I-V, Sub VI-VIII
DAR_AP = {1: 1, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 2, 8: 2}

# (nome, Target, AP, PM, grado incantesimo, arma marziale, PEN arma, difensore: Schivata, PA)
TIERS = [
    ("Creazione (Grado PG I)", 10, 2, 10, 1, "1D6", 0, 10, 1),
    ("Intermedio (Grado PG ~XII)", 13, 3, 15, 3, "1D8", 1, 12, 2),
    ("Avanzato (Grado PG ~XXV)", 15, 4, 20, 5, "1D10", 2, 13, 3),
    ("Vertice (Grado PG XXXIII)", 17, 4, 25, 8, "1D10", 2, 14, 3),
]
# PM con XVI.4.8: +1 per livello di Lancio posseduto (I..VIII = grado), tetto 25
PM_LB1 = [t[3] for t in TIERS]
TIERS = [(n, T, ap, min(25, pm + g), g, wd, pen, Td, pa) for (n, T, ap, pm, g, wd, pen, Td, pa) in TIERS
]


def per_fight(T, ap, pm, grade, dmg, rounds=3, Td=12, pa=2):
    p = (float(hit_probability(T, Td)) + float(hit_probability(T))) / 2
    per_hit = float(expected_net_damage(DamageProfile.parse(dmg), pa))
    casts_round = min(OFFENSIVE_QUOTA, ap // DAR_AP[grade])
    casts = min(rounds * casts_round, pm // DAR_PM[grade])
    return casts * p * per_hit, casts


def martial_fight(T, ap, dmg, pen, rounds=3, Td=12, pa=2):
    p = (float(hit_probability(T, Td)) + float(hit_probability(T))) / 2
    per_hit = float(expected_net_damage(DamageProfile.parse(dmg, pen=pen), pa))
    return rounds * min(OFFENSIVE_QUOTA, ap) * p * per_hit


def caster_attack(a, lb2=True):
    names = [s["spell"] for s in a.get("spells", [])]
    m = sb.arch_macros(a)
    if "INC-UNI-DAR-01" in names or "INC-ALI-IMP-01" in names:
        dmg = LB2_DAR[1] if lb2 else LB1_DAR[1]
        return Attack("Dardo I", m.get("M-MGK1", 7), DamageProfile.parse(dmg), ap=1, pm_cost=2, can_be_parried=False)
    return None


SIMPLE = {"WM-01", "WM-02"}
SIMPLE_PREFIX = ("WC-F01", "WC-D07")


def arma_base(a):
    """XVI.6.6: arma nei kit che non ne avevano."""
    pist = {"BO-03", "BO-04", "BO-05", "BO-06", "BO-07", "BO-12", "BO-15", "BO-16", "BO-19", "BO-20", "BO-21", "BO-23"}
    rand = {"BO-08", "BO-09", "BO-10", "BO-17", "BO-18", "BO-22", "BO-24"}
    if a["id"] in pist:
        return sb.WEAP["WC-F01-9"]
    if a["id"] in rand:
        return sb.WEAP["WM-01"]
    return None


def build_pc(a, idx, lb2=True):
    c = sb.build_pc(a, idx)
    if lb2:
        w = arma_base(a)
        m = sb.arch_macros(a)
        if w is not None:
            mode = w["damage_modes"][0]
            macro = w["macro"]
            T = m.get(macro, 8)                       # XVI.6.7: armi semplici a Target 8
            c.attacks.append(Attack(w["id"], T, DamageProfile.parse(mode["formula"], pen=w.get("pen") or 0),
                                    ap=w.get("ap") or 1))
    c.pm = a["published_params"]["PM"]
    sp = caster_attack(a, lb2)
    if sp:
        c.attacks.append(sp)
    return c


def sim(lb2, trials=200, seed=11):
    rng = random.Random(seed)
    singles = [t for t in sb.TYPES if t["class"] == "Singolo"]
    casters = [a for a in sb.ARCH if caster_attack(a)]
    res = []
    for t in singles:
        w = 0
        for _ in range(trials):
            party = [build_pc(a, i, lb2) for i, a in enumerate(rng.sample(casters, 2) + rng.sample(
                [a for a in sb.ARCH if sb.armed(a)], 2))]
            foes = [sb.build_body(sb.BODIES[b], i) for i, b in enumerate(t["body_ids"])]
            w += run_battle(party + foes, rng)["winner"] == "PG"
        res.append(w / trials)
    return statistics.mean(res)


def sim_random(lb2, trials=150, seed=5):
    rng = random.Random(seed)
    res = {}
    for t in sb.TYPES:
        w = 0
        for _ in range(trials):
            party = [build_pc(a, i, lb2) for i, a in enumerate(rng.sample(sb.ARCH, 4))]
            foes = [sb.build_body(sb.BODIES[b], i) for i, b in enumerate(t["body_ids"])]
            w += run_battle(party + foes, rng)["winner"] == "PG"
        res.setdefault(t["class"], []).append(w / trials)
    return {k: statistics.mean(v) for k, v in res.items()}


def main():
    out = ["# Bilanciamento LB2 — magia offensiva e lanciatori", "",
           "Generato da `tools/bilanciamento_lb2.py`. Scontro di riferimento: 3 round contro un difensore con Schivata e PA "
           "crescenti; P(colpo) = media fra colpo difeso e non difeso; la magia è limitata dai PM disponibili.", "",
           "## Danno per scontro: incantesimo d'attacco migliore contro arma", "",
           "| Livello | Arma (danno, PEN) | Danno arma | Incantesimo | Danno LB1 | Danno LB2 | LB2 / arma |",
           "|---|---|---|---|---|---|---|"]
    for (name, T, ap, pm, g, wd, pen, Td, pa), pm1 in zip(TIERS, PM_LB1):
        mart = martial_fight(T, ap, wd, pen, Td=Td, pa=pa)
        d1, c1 = per_fight(T, ap, pm1, g, LB1_DAR[g], Td=Td, pa=pa)
        d2, c2 = per_fight(T, ap, pm, g, LB2_DAR[g], Td=Td, pa=pa)
        out.append(f"| {name} | {wd} PEN {pen} | {mart:.1f} | Grado {['I','II','III','IV','V','VI','VII','VIII'][g-1]} ({c2} lanci, {pm} PM) "
                   f"| {d1:.1f} | {d2:.1f} | {d2 / mart:.0%} |")
    out += ["", "Obiettivo della decisione 32: lanciatore offensivo al 50-60% del danno marziale per scontro, a cui si aggiungono "
            "gittata (6-24 m), assenza di Parata, aree e controllo. Alla creazione il mago resta comparabile al combattente.", ""]
    # IPC degli archetipi lanciatori
    out += ["## IPC degli archetipi lanciatori alla creazione", "", "| Archetipo | IPC LB1 | IPC LB2 |", "|---|---|---|"]
    for a in sb.ARCH:
        if caster_attack(a):
            out.append(f"| {a['id']} {a['name']} | {catalog_ipc([build_pc(a, 0, False)]):.2f} | {catalog_ipc([build_pc(a, 0, True)]):.2f} |")
    w1, w2 = sim(False), sim(True)
    out += ["", "## Simulazione: 2 lanciatori + 2 combattenti contro i 40 Singoli", "",
            f"- Vittoria media del gruppo con le regole LB1: **{w1:.0%}**",
            f"- Vittoria media del gruppo con le regole LB2: **{w2:.0%}**", "",
            "Alla creazione la differenza è contenuta (Grado I: 1D4+1 contro 2): la revisione agisce soprattutto ai Gradi alti, "
            "dove LB1 lasciava la magia offensiva a circa un quarto del danno marziale.", ""]
    r1, r2 = sim_random(False), sim_random(True)
    out += ["## Simulazione: gruppi di 4 archetipi casuali (armi base e Target 8 in LB2) contro tutto il Bestiario", "",
            "| Classe | Vittoria media LB1 | Vittoria media LB2 |", "|---|---|---|"]
    for k in ("Singolo", "Gruppo", "Mini Boss", "Boss"):
        out.append(f"| {k} | {r1[k]:.0%} | {r2[k]:.0%} |")
    out += ["", "Mini Boss e Boss restano fuori portata per PG appena creati: si affrontano più avanti o con i ranghi "
            "di minaccia (XVI.7) scelti in base all'IPC del gruppo.", ""]
    with open(os.path.join(ROOT, "reports", "BILANCIAMENTO_LB2.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
