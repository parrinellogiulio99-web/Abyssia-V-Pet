"""PG di riferimento per Grado (I-XXXIII) con Talenti, Sub-Talenti e incantesimi (LB2).

Servono a stimare l'IPC dei gruppi a ogni livello di carriera (XVI.7.5) e a scegliere i
ranghi di minaccia. Le scelte seguono regole deterministiche e dichiarate (vedi
reports/PROGRESSIONE_IPC.md); i dati vengono da data/ (matrici di III.4, armi VIII.2,
Talenti V.3/V.7, incantesimi VII.13 con le curve LB2).

Ruoli: 'combattente' (BO-01, Architettura I, spade corte M-7 + Parata M-6),
'tiratore' (BO-25, armi da fuoco M-27 + Schivata M-31),
'lanciatore' (BO-09, Architettura V, Scuola Bianca, Dardo di risonanza).
"""
from __future__ import annotations

import json
import math
import os
from collections import Counter
from functools import lru_cache
from typing import Dict, List, Tuple

from .combat import Attack, Combatant, DamageProfile
from .pillars import PILLARS, Pillars, SCHOOL_NODES, base_ap, base_pf, base_pm, cap_casting, pm_casting_level_bonus

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
NUKE = {1: "1D4+1", 2: "1D6+1", 3: "2D4+1", 4: "2D6", 5: "2D6+2", 6: "3D6", 7: "3D6+2", 8: "4D6"}
DAR_PM = {1: 2, 2: 3, 3: 4, 4: 5, 5: 6, 6: 8, 7: 10, 8: 11}
DAR_AP = {1: 1, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 2, 8: 2}
LANCIO_MIN_GRADE = {1: 1, 2: 5, 3: 9, 4: 13, 5: 17, 6: 21, 7: 26, 8: 31}


def _load(rel):
    with open(os.path.join(ROOT, "data", rel), encoding="utf-8") as fh:
        return json.load(fh)


@lru_cache(maxsize=None)
def _data():
    arch = {a["id"]: a for a in _load("cap03-04_creazione_macro/archetypes.json")["records"] if "pillars" in a}
    prog = _load("cap03-04_creazione_macro/progression.json")
    weapons = {w["id"]: w for w in _load("cap08_equipaggiamento/weapons.json")["weapons"]}
    return arch, prog, weapons


def grants(arch_class: str, grade: int) -> Counter:
    """Concessioni maturate dopo la creazione fino al Grado indicato (III.4)."""
    _, prog, _ = _data()
    c = Counter()
    if arch_class == "V":
        for g in prog["matrix_V"]:
            if 2 <= g["n"] <= grade:
                for part in ("class", "school"):
                    for k, v in g[part].items():
                        if isinstance(v, int):
                            c[k] += v
    else:
        for g in prog["matrix_I_IV"]:
            if 2 <= g["n"] <= grade:
                for k, v in g[arch_class].items():
                    c[k] += v
    return c


def _macros(a) -> Dict[str, float]:
    m = {x["id"]: x["value"] for x in a["professional"]}
    for s in a["sources"]:
        for x in s["macros"]:
            m[x["id"]] = max(m.get(x["id"], 0), x["value"])
    return m


def _raise_pillars(p: Dict[str, int], order: List[str], n: int) -> None:
    for _ in range(n):
        for k in order:
            if p[k] < 18:
                p[k] += 1
                break


def _raise_macros(m: Dict[str, float], p: Dict[str, int], plan: List[Tuple[str, Tuple[str, str]]], n: int) -> None:
    for _ in range(n):
        for mid, (a, b) in plan:
            cap = math.floor((p[a] + p[b]) / 2)
            if m.get(mid, 0) < cap:
                m[mid] = m.get(mid, 6) + 1 if mid in m else 7
                break


def _weapon(category: str, gate: int):
    """Arma della categoria con il Gate piu' alto non superiore al valore della Macro."""
    _, _, w = _data()
    cands = [x for x in w.values() if x["category"] == category and x["gate_cap"] <= max(9, gate)]
    if not cands:
        raise KeyError(category)
    return max(cands, key=lambda x: (x["gate_cap"], x["price_cr"]))


def _armor_pa(class_pa: int, gate: int) -> int:
    return class_pa + (1 if gate >= 15 else 0) if gate >= 10 else 0


def _cap_target(target: int, damage: DamageProfile):
    """XVI.6.9: ogni punto di bonus al Target da Talenti oltre 18 diventa +1 danno lordo."""
    if target <= 18:
        return target, damage
    return 18, DamageProfile(damage.dice, damage.bonus + (target - 18), damage.pen, damage.admits_pa)


def _talent_attacks(base: Attack, line_grade: int, sub_grade: int, sub_kind: str) -> List[Attack]:
    """Varianti d'attacco concesse dai Talenti (una sola abilità per attacco):
    linea principale A: +1 Target (I), +2 (II); B: +1/+2 PEN a 2 PM (1 PM dal V);
    Sub-Talento A: +1/+2/+3 danno (spade corte) o +1/+2/+3 Target (armi da fuoco)."""
    out = []
    if line_grade >= 1:
        t = 2 if line_grade >= 2 else 1
        tt, dd = _cap_target(base.target + t, base.damage)
        out.append(Attack(base.name + "+A", tt, dd, base.ap, pm_cost=1))
    if line_grade >= 3 and sub_kind == "damage":
        pen = 2 if line_grade >= 4 else 1
        d = base.damage
        out.append(Attack(base.name + "+B", base.target, DamageProfile(d.dice, d.bonus, d.pen + pen, d.admits_pa),
                          base.ap, pm_cost=1 if line_grade >= 5 else 2))
    if sub_grade >= 1:
        k = 3 if sub_grade >= 5 else (2 if sub_grade >= 2 else 1)
        d = base.damage
        if sub_kind == "damage":
            out.append(Attack(base.name + "+SubA", base.target,
                              DamageProfile(d.dice, d.bonus + k, d.pen, d.admits_pa), base.ap, pm_cost=1))
        else:
            tt, dd = _cap_target(base.target + k, base.damage)
            out.append(Attack(base.name + "+SubA", tt, dd, base.ap, pm_cost=1))
    return out


def reference_pc(role: str, grade: int) -> Combatant:
    arch, _, _ = _data()
    if role in ("combattente", "tiratore"):
        a = arch["BO-01" if role == "combattente" else "BO-25"]
        cls = a["architecture"]
        g = grants(cls, grade)
        p = dict(zip(PILLARS, a["pillars"]))
        m = _macros(a)
        if role == "combattente":
            _raise_pillars(p, ["STR", "COO", "TAG", "VIT", "INT"], g["P"])
            _raise_macros(m, p, [("M-7", ("STR", "COO")), ("M-6", ("TAG", "STR")), ("M-31", ("COO", "INT"))], g["M"])
            wmacro, cat, kind, def_macro = "M-7", "CAT-M07", "damage", "M-6"
        else:
            _raise_pillars(p, ["COO", "INT", "VIT", "STR", "TAG"], g["P"])
            _raise_macros(m, p, [("M-27", ("COO", "INT")), ("M-31", ("COO", "INT")), ("M-6", ("TAG", "STR"))], g["M"])
            wmacro, cat, kind, def_macro = "M-27", "CAT-F05", "target", "M-31"
        val = m.get(wmacro, 6)
        # accesso economico: Gate dell'arma <= min(valore Macro, 9 + floor((Grado-1)/3))
        w = _weapon(cat, int(min(val, 9 + (grade - 1) // 3)))
        mode = w["damage_modes"][0]
        dp = DamageProfile.parse(mode["formula"], pen=w.get("pen") or 0)
        if role == "combattente":                     # XVI.6.8 bonus di mischia (una mano)
            from .profile import melee_bonus
            b, pb = melee_bonus(w["gate_cap"], False)
            dp = DamageProfile(dp.dice, dp.bonus + b, dp.pen + pb, dp.admits_pa)
        base = Attack(w["id"], int(val), dp, ap=1)
        # Talenti: T totali = 1 iniziale + maturati; ordine: linea principale I-V, Sub I-VIII, Difesa I-V, passivi PF
        T = 1 + g["T"]
        S = g.get("S", 0) + 1
        line_g = min(5, T, max(0, int(val) - 10))
        T -= line_g
        sub_cap = 8 if S >= 2 else 5
        sub_g = min(sub_cap, T, max(0, int(val) - 10))
        T -= sub_g
        dv = m.get(def_macro, 6)
        def_g = min(5, T, max(0, int(dv) - 10))
        T -= def_g
        pf_bonus = (3 if T >= 1 else 0) + (1 if T >= 2 else 0)        # TAL-P-TAG-01, TAL-P-COR-00 (si sommano)
        attacks = [base] + _talent_attacks(base, line_g, sub_g, kind)
        pil = Pillars(**p)
        armor_gate = int(min(18, (p["TAG"] + p["STR"]) // 2))
        c = Combatant(f"{role}-{grade}", "PG", min(60, base_pf(pil) + pf_bonus), base_ap(pil), (p["COG"] + p["COO"]) // 2,
                      attacks, pa=_armor_pa(2, armor_gate),
                      dodge_target=int(m.get("M-31", 6)), parry_target=int(m.get("M-6", 6)) if role == "combattente" else None,
                      pillars=p)
        c.pm = base_pm(pil)
        if def_g:
            c.defense_talent = (2 if def_g >= 5 else 1, 1)
        c.meta = {"T_line": line_g, "T_sub": sub_g, "T_def": def_g, "weapon": w["id"], "macro": val, "pillars": p}
        return c
    if role == "lanciatore":
        a = arch["BO-09"]
        g = grants("V", grade)
        p = dict(zip(PILLARS, a["pillars"]))
        _raise_pillars(p, ["FAT", "INT", "EGO", "COO", "VIT"], g["P"] + g.get("P3", 0))
        pil = Pillars(**p)
        levels = max(L for L, mg in LANCIO_MIN_GRADE.items() if grade >= mg)
        cap = cap_casting(pil, "SCU-01", levels)
        target = max(10, cap - 1) + 1                           # vicino al CAP con gli M; +1 Talento di accesso (XVI.4.9)
        h = 1 if levels <= 5 else (2 if levels <= 7 else 3)    # Maestrie H sulla Sub-Qualita' d'attacco
        spell_grade = levels                                    # principali I-V, poi Sub VI-VIII
        def dardo(k):
            d = DamageProfile.parse(NUKE[k])
            tt, dd = _cap_target(target, DamageProfile(d.dice, d.bonus + h, d.pen, d.admits_pa))
            return Attack(f"Dardo {k}", tt, dd, ap=DAR_AP[k], pm_cost=DAR_PM[k], can_be_parried=False)
        spell = dardo(spell_grade)
        lower = [dardo(k) for k in range(1, spell_grade)]
        club = Attack("WM-01", 8, DamageProfile.parse("2"), ap=1)
        c = Combatant(f"lanciatore-{grade}", "PG", base_pf(pil), base_ap(pil), (p["COG"] + p["COO"]) // 2,
                      [club, spell] + lower, pa=0, dodge_target=6, pillars=p)
        c.pm = min(25, base_pm(pil) + pm_casting_level_bonus(levels))
        c.meta = {"lancio": levels, "target": target, "pm": c.pm, "pillars": p}
        return c
    raise ValueError(role)


def reference_party(grade: int) -> List[Combatant]:
    """Gruppo tipico di 4: due combattenti, un tiratore, un lanciatore."""
    return [reference_pc("combattente", grade), reference_pc("combattente", grade),
            reference_pc("tiratore", grade), reference_pc("lanciatore", grade)]
