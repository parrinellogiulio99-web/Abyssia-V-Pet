"""Simulazione Monte Carlo: gruppi di PG prefabbricati (BO-01..25) contro le 80 tipologie del Bestiario.

Scopo: verificare empiricamente se il PWR pubblicato (Cap. IX/XII) ordina gli
avversari per difficolta' reale, cioe' se e' utilizzabile come metrica di
bilanciamento in un videogioco.

Modello (dichiarato, volutamente semplice e riproducibile):
- PG: Pilastri, PF/AP/Iniziativa pubblicati (III.2.2); arma, armatura e scudo del
  kit KIT-BO-xx (VIII.5). Target d'attacco = valore della Macro dell'arma
  (uso generale 6 se assente); Difesa = migliore fra Parata M-6 (arma da mischia o
  scudo) e Schivata M-31 (6 se assente). Incantesimi e Talenti attivi esclusi.
- Avversari: corpi XII.14 con attacco nativo, PEN, PA nativa, Schivata, PF, AP, Ini.
  Facolta' NAT e seconde fasi dei Boss escluse.
- Tutti a portata (niente movimento/copertura); focus fire sul bersaglio piu' ferito;
  Difesa ogni volta che restano AP; quota offensiva 3; Instabilita' e morte del Cap. VI.

Uso: python3 tools/simula_bestiario.py [prove_per_tipologia] [seed]
Scrive reports/simulazioni_bestiario.md e reports/simulazioni_bestiario.json.
"""
from __future__ import annotations

import json
import os
import random
import statistics
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
from abyssis.combat import Attack, Combatant, DamageProfile, run_battle  # noqa: E402

D = os.path.join(ROOT, "data")


def load(rel):
    with open(os.path.join(D, rel), encoding="utf-8") as fh:
        return json.load(fh)


ARCH = [a for a in load("cap03-04_creazione_macro/archetypes.json")["records"] if "pillars" in a]
KITS = {k["id"]: k for k in load("cap08_equipaggiamento/kits.json")["kits"]}
WEAP = {w["id"]: w for w in load("cap08_equipaggiamento/weapons.json")["weapons"]}
_arm = load("cap08_equipaggiamento/armor.json")
ARMOR = {a["id"]: a for a in _arm["armor"]}
SHIELD = {s["id"]: s for s in _arm["shields"]}
BODIES = {b["id"]: b for b in load("cap09-12_pwr_bestiario/bestiary_bodies.json")["bodies"]}
TYPES = load("cap09-12_pwr_bestiario/bestiary_compositions.json")["types"]

REF_NU = Attack("REF-NU", 6, DamageProfile.parse("2"), ap=1)


def arch_macros(a):
    m = {x["id"]: x["value"] for x in a["professional"]}
    for s in a.get("sources", []):
        for x in s["macros"]:
            m[x["id"]] = max(m.get(x["id"], 0), x["value"])
    return m


def build_pc(a, idx):
    m = arch_macros(a)
    kit = KITS.get("KIT-" + a["id"])
    weapon = armor = shield = None
    for comp in (kit or {}).get("components", []):
        cid = comp["id"]
        if cid in WEAP and weapon is None:
            weapon = WEAP[cid]
        elif cid in ARMOR and armor is None:
            armor = ARMOR[cid]
        elif cid in SHIELD and shield is None:
            shield = SHIELD[cid]
    attacks = []
    melee = True
    if weapon:
        macros = weapon["macro"] if isinstance(weapon["macro"], list) else [weapon["macro"]]
        aps = weapon["ap"] if isinstance(weapon["ap"], list) else [weapon["ap"]] * len(macros)
        hands = weapon["hands"] if isinstance(weapon["hands"], list) else [weapon["hands"]] * len(macros)
        for i, macro in enumerate(macros):
            if shield and hands[i] >= 2:
                continue                      # due mani solo con scudo riposto: escluso in mischia con scudo
            mode = weapon["damage_modes"][min(i, len(weapon["damage_modes"]) - 1)]
            melee = macro in ("M-4", "M-5", "M-7", "M-28")
            attacks.append(Attack(f"{weapon['id']}/{macro}", m.get(macro, 6),
                                  DamageProfile.parse(mode["formula"], pen=weapon.get("pen") or 0),
                                  ap=aps[i] or 1))
    attacks.append(Attack("REF-NU", m.get("M-5", 6), DamageProfile.parse("2"), ap=1))
    pp = a["published_params"]
    parry = m.get("M-6", 6) if (melee or shield) else None
    return Combatant(f"PG{idx}:{a['id']}", "PG", pp["PF"], pp["AP"], pp["initiative"], attacks,
                     pa=(armor or {}).get("pa", 0) or 0, dodge_target=m.get("M-31", 6), parry_target=parry)


def build_body(b, idx):
    at = b["attack"]
    attacks = [Attack(at["macro"], at["macro_value"], DamageProfile.parse(at["damage"], pen=at.get("PEN") or 0),
                      ap=at.get("AP") or 1)]
    dodge = (b.get("dodge") or {}).get("value")
    p = b["params"]
    return Combatant(f"N{idx}:{b['id']}", "OST", p["PF"], p["AP"], p["Ini"], attacks,
                     pa=b.get("native_PA") or 0, dodge_target=dodge)


def spearman(x, y):
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2 + 1
            i = j + 1
        return r
    rx, ry = ranks(x), ranks(y)
    mx, my = statistics.mean(rx), statistics.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den if den else float("nan")


COMBAT_IDS = None  # calcolato: archetipi con un'arma nel kit


def armed(a):
    kit = KITS.get("KIT-" + a["id"]) or {}
    return any(c["id"] in WEAP for c in kit.get("components", []))


def simulate(trials=300, seed=2026, party_size=4, pool=None):
    rng = random.Random(seed)
    pool = pool or ARCH
    results = []
    for t in TYPES:
        wins = downs = deaths = rounds = 0
        for _ in range(trials):
            party = [build_pc(a, i) for i, a in enumerate(rng.sample(pool, party_size))]
            foes = [build_body(BODIES[bid], i) for i, bid in enumerate(t["body_ids"])]
            out = run_battle(party + foes, rng, max_rounds=30)
            wins += out["winner"] == "PG"
            rounds += out["rounds"]
            downs += sum(not c.active for c in party)
            deaths += sum(c.dead for c in party)
        results.append({
            "id": t["id"], "name": t["name"], "class": t["class"], "members": len(t["body_ids"]),
            "pwr_total": t["published_pwr"]["total"],
            "p_win": wins / trials, "pc_down_mean": downs / trials, "pc_dead_mean": deaths / trials,
            "rounds_mean": rounds / trials,
        })
    return results


def report(results, trials, seed, label="", pool_desc=""):
    pwr = [r["pwr_total"] for r in results]
    diff = [1 - r["p_win"] + r["pc_down_mean"] / 4 for r in results]   # indice di difficolta' osservata
    rho_all = spearman(pwr, diff)
    by_class = {}
    for r in results:
        by_class.setdefault(r["class"], []).append(r)
    lines = [f"## Scenario: {label}", "",
             f"{trials} scontri per tipologia, seed {seed}; gruppi di 4 PG estratti a caso fra {pool_desc}, "
             "al momento della creazione.", "",
             "### Sintesi", "",
             f"- Correlazione di rango (Spearman) fra PWR pubblicato e difficoltà osservata "
             f"(1 − P(vittoria PG) + PG a terra/4): **ρ = {rho_all:.2f}** su 80 tipologie.", ""]
    lines += ["| Classe | Tipologie | PWR mediano | P(vittoria PG) mediana | PG a terra (media) | Round medi |",
              "|---|---|---|---|---|---|"]
    for cls in ("Singolo", "Gruppo", "Mini Boss", "Boss"):
        rs = by_class.get(cls, [])
        if not rs:
            continue
        lines.append(f"| {cls} | {len(rs)} | {statistics.median(r['pwr_total'] for r in rs):.0f} | "
                     f"{statistics.median(r['p_win'] for r in rs):.0%} | "
                     f"{statistics.mean(r['pc_down_mean'] for r in rs):.2f} | "
                     f"{statistics.mean(r['rounds_mean'] for r in rs):.1f} |")
    for cls, rs in by_class.items():
        if len(rs) > 3:
            rho = spearman([r["pwr_total"] for r in rs], [1 - r["p_win"] + r["pc_down_mean"] / 4 for r in rs])
            lines.append(f"\n- ρ entro la classe {cls}: {rho:.2f}")
    # inversioni evidenti
    inv = []
    srt = sorted(results, key=lambda r: r["pwr_total"])
    for i, lo in enumerate(srt):
        for hi in srt[i + 1:]:
            if hi["pwr_total"] >= 2 * lo["pwr_total"] and hi["p_win"] - lo["p_win"] >= 0.5:
                inv.append((lo, hi))
    lines += ["", f"- Coppie con PWR almeno doppio ma vittoria PG più probabile di ≥50 punti: **{len(inv)}**.", ""]
    for lo, hi in inv[:12]:
        lines.append(f"  - {hi['id']} ({hi['class']}, PWR {hi['pwr_total']}, vittoria PG {hi['p_win']:.0%}) è più facile di "
                     f"{lo['id']} ({lo['class']}, PWR {lo['pwr_total']}, vittoria PG {lo['p_win']:.0%})")
    lines += ["", "### Dettaglio per tipologia", "",
              "| ID | Nome | Classe | Membri | PWR | P(vittoria PG) | PG a terra | PG morti | Round |",
              "|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(results, key=lambda r: (r["class"], r["pwr_total"])):
        lines.append(f"| {r['id']} | {r['name']} | {r['class']} | {r['members']} | {r['pwr_total']} | {r['p_win']:.0%} | "
                     f"{r['pc_down_mean']:.2f} | {r['pc_dead_mean']:.2f} | {r['rounds_mean']:.1f} |")
    return "\n".join(lines) + "\n", rho_all


if __name__ == "__main__":
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
    armed_pool = [a for a in ARCH if armed(a)]
    head = ["# Simulazioni Monte Carlo: PG prefabbricati contro il Bestiario", "",
            "Generato da `tools/simula_bestiario.py`. Modello e limiti nel docstring dello script: niente incantesimi, "
            "Talenti attivi, facoltà NAT, seconde fasi, movimento e copertura. Misura la sola economia AP/danno del Cap. VI.", "",
            f"Archetipi con un'arma nel kit iniziale: {len(armed_pool)}/25 ({', '.join(a['id'] for a in armed_pool)}); "
            "gli altri combattono a mani nude (REF-NU, 2 danni) perché la loro offesa è magica o assente.", ""]
    out = {"trials": trials, "seed": seed, "scenarios": {}}
    for label, pool, desc in (("gruppo casuale", ARCH, "i 25 BO"),
                              ("gruppo di combattenti", armed_pool, f"i {len(armed_pool)} BO armati")):
        res = simulate(trials, seed, pool=pool)
        text, rho = report(res, trials, seed, label, desc)
        head.append(text)
        out["scenarios"][label] = {"spearman_pwr_vs_difficulty": rho, "results": res}
        print(f"{label}: rho={rho:.3f}")
    with open(os.path.join(ROOT, "reports", "simulazioni_bestiario.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(head))
    with open(os.path.join(ROOT, "reports", "simulazioni_bestiario.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print("scritto reports/simulazioni_bestiario.md")
