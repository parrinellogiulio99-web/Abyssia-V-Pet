#!/usr/bin/env python3
"""Verifiche Capitoli III-IV LB1 (creazione, progressione, Macro, SC). Stdlib only.
Uso: python3 -I checks.py [--write-derived]
"""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap03-04_creazione_macro')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import json, os, re, sys, math
from collections import Counter

D = DATA_DIR
def load(n):
    with open(os.path.join(D, n), encoding='utf-8') as f:
        return json.load(f)

OR = load('origins.json'); BG = load('backgrounds.json'); RD = load('religions.json')
MAC = load('macros.json'); SC = load('sub_competenze.json'); LAN = load('lanci.json')
PRO = load('progression.json'); SUB = load('subclasses.json'); ARC = load('archetypes.json')
CR = load('creation_rules.json'); TAG = load('role_tags.json'); INC = load('pillar_incidence.json')
EXT = load('external_refs.json'); MD = load('method_destinations.json')

PASS = FAIL = 0
FAILS = []
WARN = []
def ok(cond, msg):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1; FAILS.append(msg)
    return cond
def warn(msg):
    WARN.append(msg)

P9 = ['STR', 'COO', 'TAG', 'VIT', 'FAT', 'INT', 'EGO', 'CAR', 'COG']
ROMAN = [g['grade'] for g in PRO['grades']]
macros = {m['id']: m for m in MAC['ordinary']}
lanci = {l['id']: l for l in MAC['lanci']}
scs = {s['id']: s for s in SC['records']}
schools = {s['id']: s for s in LAN['schools']}
srcs = {r['id']: r for r in OR['records'] + BG['records'] + RD['records']}

# ======================================================= 1. Conteggi dichiarati
for name, d in (('origins', OR), ('backgrounds', BG), ('religions', RD)):
    ok(len(d['records']) == d['_meta']['declared_count'] == 16, f'{name}: conteggio {len(d["records"])} != 16')
    ids = [r['id'] for r in d['records']]
    ok(ids == [f'{ids[0][:2]}-{i:02d}' for i in range(1, 17)], f'{name}: ID non sequenziali')
dc = MAC['_meta']['declared']
ok(len(macros) == dc['ordinary'] == 53, 'Macro ordinarie != 53')
ok(len(lanci) == dc['lanci'] == 8, 'Lanci != 8')
ok(len(macros) + len(lanci) == dc['total'] == 61, 'Totale Macro != 61')
cat = Counter(m['category'] for m in macros.values())
ok(cat['general'] == dc['general'] == 44, f'Macro generali {cat["general"]} != 44')
ok(cat['combat'] == dc['combat'] == 9, f'Macro combattimento {cat["combat"]} != 9')
ok(sorted(m['num'] for m in macros.values()) == list(range(1, 54)), 'ID M-1..M-53 non completi')
ok(len(scs) == SC['_meta']['declared_count'] == 251, f'SC {len(scs)} != 251')
ok(len(SC['records']) == len(scs), 'ID SC duplicati')
for m in macros.values():
    ok(len(m['sc_ids']) == m['declared_sc_count'], f'{m["id"]}: SC trovate {len(m["sc_ids"])} != dichiarate {m["declared_sc_count"]}')
    idx = sorted(scs[s]['index'] for s in m['sc_ids'])
    ok(idx == list(range(1, len(idx) + 1)), f'{m["id"]}: indici SC non contigui {idx}')
ok(sum(m['declared_sc_count'] for m in macros.values()) == 251, 'Somma Sub-Competenze dichiarate per Macro != 251')
for s in scs.values():
    ok(s['mother'] in macros, f'{s["id"]}: madre inesistente')
    ok(s['id'] == 'SC-M%03d-%02d' % (int(s['mother'][2:]), s['index']), f'{s["id"]}: ID incoerente')
# Polo per sezione IV.3.x
ranges = {1: range(1, 9), 2: range(9, 25), 3: range(25, 37), 4: range(37, 48), 5: range(48, 54)}
POLO_P = {1: {'STR', 'TAG', 'VIT'}, 2: {'INT', 'COG'}, 3: {'COO'}, 4: {'EGO', 'CAR'}, 5: {'FAT'}}
for m in macros.values():
    ok(bool(set(m['node']) & POLO_P[m['polo']]), f'{m["id"]}: nodo senza Pilastro del proprio Polo (II.1.1)')
    ok(bool(m['boundary']), f'{m["id"]}: manca il confine operativo dichiarato da IV.3 ("Ogni Macro riporta ... confine operativo")')
    ok(bool(m['raccordo']), f'{m["id"]}: manca il Raccordo')
    ok(m['num'] in ranges[m['polo']], f'{m["id"]}: Polo {m["polo"]} fuori dalla sezione IV.3.{m["polo"]}')
    ok(len(m['node']) == 2 and all(p in P9 for p in m['node']) and m['node'][0] != m['node'][1], f'{m["id"]}: nodo non valido {m["node"]}')
ok(len(TAG['records']) == 14, 'Tag di ruolo != 14')
ok(len(schools) == 7, 'Scuole != 7')
ok(len(ARC['records']) == 26 and sum(1 for a in ARC['records'] if a['id'] != 'BO-26') == 25, 'Archetipi != 25+Custom')
ok(len(SUB['paths']) == 7 and len(SUB['modules']) == 5, 'Sottoclassi: percorsi/moduli')
ok(len(LAN['procedural_modes']) == 5, 'Modalita di Lancio != 5')

# ======================================================= 2. Grafo prerequisiti (IV.2.3, III.1.6)
roots = [m for m in macros.values() if m['prerequisite']['type'] == 'root']
ors = [m for m in macros.values() if m['prerequisite']['type'] == 'or']
ok(len(roots) == dc['roots'] == 49, f'Root {len(roots)} != 49')
ok(len(ors) == dc['or_destinations'] == 4, f'Destinazioni OR {len(ors)} != 4')
for m in ors:
    for alt in m['prerequisite']['any_of']:
        ok(alt in macros and macros[alt]['prerequisite']['type'] == 'root', f'{m["id"]}: alternativa {alt} non Root (ciclo/profondita>1)')
dep_cat = {m['id']: sorted(m['prerequisite']['any_of']) for m in ors}
dep_rule = {k: sorted(v) for k, v in CR['dependent_macros'].items()}
ok(dep_cat == dep_rule, f'III.1.6 tabella dipendenze {dep_rule} != catalogo IV.3 {dep_cat}')
for t in TAG['records']:
    for mm in t['macros']:
        ok(mm in macros, f'{t["id"]}: {mm} inesistente')

# ======================================================= 3. Fonti di creazione (III.1.3-5)
for r in OR['records'] + BG['records'] + RD['records']:
    ok(r['fixed'] in macros, f'{r["id"]}: fissa {r["fixed"]} inesistente')
    ok(len(r['pool']) == 4 and len(set(r['pool'])) == 4, f'{r["id"]}: pool non di 4 distinte')
    ok(r['fixed'] not in r['pool'], f'{r["id"]}: fissa ripetuta nel pool')
    for p in r['pool']:
        ok(p in macros, f'{r["id"]}: pool {p} inesistente')
cen = Counter(r['censo']['id'] for r in BG['records'])
ok(sorted(cen) == ['CEN-%02d' % i for i in range(1, 9)] and set(cen.values()) == {2}, f'Censo: distribuzione {dict(cen)}')
# pool contenenti Macro dipendenti non soddisfatte dalla propria fissa
dep_pool_cases = []
for r in OR['records'] + BG['records'] + RD['records']:
    for p in r['pool']:
        if p in dep_rule and r['fixed'] not in dep_rule[p]:
            dep_pool_cases.append(f'{r["id"]}:{p}(serve {"/".join(dep_rule[p])})')
warn('Pool con Macro dipendente non abilitata dalla propria fissa (servono predecessori da fonte precedente): ' + ', '.join(dep_pool_cases))
ok(any(c.startswith('BG-01:M-36') for c in dep_pool_cases) and any(c.startswith('BG-06:M-36') for c in dep_pool_cases),
   'III.1.6 esempio BG-01/BG-06 -> M-36 non riscontrato')
ok('M-36' in srcs['OR-04']['pool'] and srcs['OR-04']['fixed'] == 'M-25', 'III.1.6 esempio OR-04 (M-25 -> M-36) non riscontrato')

# ======================================================= 4. Scale e derivati (Cap. II)
def scale(key, idx):
    if idx <= 0:
        return 0
    pts = EXT['scales'][key]
    base = pts[0][1]
    for x, y in pts:
        if idx + 1e-9 >= x:
            base = y
    return base
def cap_ord(pl, mid):
    a, b = macros[mid]['node']; return (pl[a] + pl[b]) / 2
def cap_lancio(pl, scu, lvl):
    s = schools[scu]
    if lvl <= 7:
        return (pl[s['A']] + pl[s['B']]) // 2
    return min(18, (pl[s['A']] + pl[s['B']] + pl[s['C']]) // 3 + 2)
# scale: monotone, dominio
for k, meta in EXT['scales_meta'].items():
    ys = [y for _, y in EXT['scales'][k]]
    ok(all(ys[i] <= ys[i + 1] for i in range(len(ys) - 1)), f'Scala {k} non monotona')
    ok(ys[-1] == meta['base_max'], f'Scala {k}: Base finale {ys[-1]} != massimo dichiarato {meta["base_max"]}')
ok(abs(EXT['scales']['PF'][0][0] - 1.5) < 1e-9 and EXT['scales']['PF'][-1][0] == 27, 'Dominio indice PF 1,5-27')
ok(EXT['scales']['PS'][0][0] == 1 and EXT['scales']['PS'][-1][0] == 18, 'Dominio indice PS 1-18')
ok(EXT['scales']['PM'][0][0] == 2.5 and EXT['scales']['PM'][-1][0] == 11, 'Dominio indice PM 2,5-11')
ok(scale('AP', 27 / 4) == 9 and scale('AP', 6.5) == 9, 'AP massimo biologico 6,75 -> 9')
# griglie II.3.2 e II.5.4 vs formula
for lo, hi, mv, vs in ((14, 15, 5, 4), (16, 19, 6, 5), (20, 23, 7, 6), (24, 27, 8, 7), (28, 31, 9, 8), (32, 35, 10, 9), (36, 36, 11, 10)):
    for s_ in range(lo, hi + 1):
        ok(math.floor(s_ / 4 + 2) == mv, f'Griglia Movimento somma {s_}')
        ok(1 + s_ // 4 == vs, f'Griglia Vs somma {s_}')
for lo, hi, sp in ((28, 31, 3), (32, 39, 4), (40, 47, 5), (48, 55, 6), (56, 63, 7), (64, 71, 8), (72, 72, 9)):
    for s_ in range(lo, hi + 1):
        ok(s_ // 8 == sp, f'Griglia SPELL somma {s_}')

TP = EXT['passive_talents']
def derive(a):
    pl = a['pillars_named']
    bonus = Counter()
    t = a['talent']
    if t in TP:
        bonus.update(TP[t]['effect'])
    for capid in a.get('school_capabilities', []):
        bonus.update(EXT['school_capabilities'].get(capid, {}))
    sub = a.get('subclass')
    for p in SUB['paths']:
        if p['name'] == sub:
            for k, v in p['boxes']['I'].items():
                if k.endswith('+'):
                    bonus[k[:-1]] += v
    if sub and sub.startswith('moduli'):
        mods = re.findall(r'\b([A-E])\b', sub)
        for mid in mods:
            u1 = [m for m in SUB['modules'] if m['id'] == mid][0]['units'][0]
            for k, v in u1.items():
                if k.endswith('+'):
                    bonus[k[:-1]] += v
    def res(k, idx):
        meta = EXT['scales_meta'][k]
        return min(meta['cap_total'], max(0, scale(k, idx) + bonus[k]))
    d = {
        'PF': res('PF', (pl['STR'] + pl['VIT'] + pl['TAG']) / 2),
        'PS': res('PS', (pl['EGO'] + pl['CAR']) / 2),
        'PM': res('PM', pl['FAT'] / 2 + 2),
        'AP': res('AP', (pl['COG'] + pl['INT'] + pl['COO']) / 8),
        'initiative': (pl['COG'] + pl['COO']) // 2 + bonus['initiative'],
        'movement': math.floor((pl['COO'] + pl['TAG']) / 4 + 2) + bonus['movement'],
        'load_kg': math.floor(pl['STR'] * pl['TAG'] / 4 + 15) + bonus['load_kg'],
        'vs_kmh': 1 + (pl['COO'] + pl['VIT']) // 4,
        'vision_m': math.floor((pl['INT'] + pl['COG']) / 2 + 1),
        'passive_perception': (pl['INT'] + pl['CAR'] + pl['EGO'] + pl['COG']) // 4,
        'knowledge_max': min(24, (pl['FAT'] + pl['INT'] + pl['EGO'] + pl['COG']) // 3) + bonus['knowledge_max'],
        'spell': min(9, (pl['FAT'] + pl['INT'] + pl['EGO'] + pl['COG']) // 8),
        'rec_PF_4h': (pl['VIT'] + pl['STR']) // 6 + bonus['rec_PF_4h'],
        'rec_PS_1h': (pl['EGO'] + pl['CAR']) // 6,
        'rec_PM_1h': (pl['COG'] + pl['FAT']) // 6,
    }
    return d, dict(bonus)

# ======================================================= 5. Archetipi (III.1, III.2)
SUBCLASS_BY_ARCH = {'I': {'Indomito', 'Campione', 'Guerriero Mago'}, 'II': {'Erudità accademica', 'Iniziato alla Magia'},
                    'III': {'Specializzazione critica', 'Aspirante esoterico'}}
LANCIO_SUB = {'Guerriero Mago', 'Iniziato alla Magia', 'Aspirante esoterico'}
vocab = set()
for v in EXT['gdr_vocabulary'] + list(EXT['gdr_compound_positions']):
    for part in re.split(r' / |, ', v):
        vocab.add(part.strip().lower())
vocab |= {'dps ranged', 'dps tattico', 'dps burst', 'tank fisico', 'tank magico', 'buffer tattico', 'buffer morale', 'supporto magico',
          'medico legale', 'striker', 'artigiano', 'faccia', 'sensitivo', 'apripista', 'sopravvissuto', 'erudito', 'infiltrato', 'sorvegliante'}
vocab |= {'analista tattico', 'ricercatore digitale', 'specialista ambientale', 'dps a distanza'}  # qualificatori IX.10.10 / traduzione di 'DPS ranged'
def npos(label):
    v = EXT['gdr_compound_positions'].get(label, 1)
    return 1 if v is None else v
derived_all = {}
credits_by_bg = {}
for a in ARC['records']:
    if a['id'] == 'BO-26':
        continue
    aid = a['id']; pl = a['pillars_named']
    # Pilastri
    ok(len(a['pillars']) == 9, f'{aid}: array Pilastri != 9')
    ok(all(7 <= v <= CR['pillars']['max_at_creation'] for v in a['pillars']), f'{aid}: Pilastro fuori 7..11 {a["pillars"]}')
    ok(sum(a['pillars']) == 9 * 7 + 18 == CR['pillars']['sum_at_creation_before_subclass'], f'{aid}: somma Pilastri {sum(a["pillars"])} != 81')
    # Macro
    allm = [(x['id'], x['value'], 'prof') for x in a['professional']]
    for s in a['sources']:
        for x in s['macros']:
            allm.append((x['id'], x['value'], s['source']))
    ids = [x[0] for x in allm]
    ok(len(a['professional']) == 6, f'{aid}: Macro professionali != 6')
    ok([s['source'][:2] for s in a['sources']] == ['OR', 'BG', 'RD'], f'{aid}: fonti non nell ordine OR/BG/RD')
    ok(len(ids) == 12 and len(set(ids)) == 12, f'{aid}: 12 Macro distinte non rispettate {ids}')
    ok(sum(v for _, v, _ in allm) == 12 * 7 + 32 == CR['macros']['expected_value_sum'], f'{aid}: somma valori Macro {sum(v for _, v, _ in allm)} != 116 (32 M)')
    school = None
    m_t = re.match(r'TAL-LAN-(SCU0\d)-01', a['talent'])
    if m_t:
        school = 'SCU-' + m_t.group(1)[3:]
        ok(a.get('school', school) == school, f'{aid}: Scuola {a.get("school")} != Talento {a["talent"]}')
    for mid, v, src in allm:
        ok(7 <= v <= 11, f'{aid}: {mid}={v} fuori 7..11')
        if mid in macros:
            c = cap_ord(pl, mid)
            ok(v <= c, f'{aid}: {mid}={v} supera CAP {c} ({"+".join(macros[mid]["node"])})')
        elif mid in lanci:
            ok(school is not None, f'{aid}: {mid} senza Talento di Lancio')
            if school:
                c = cap_lancio(pl, school, lanci[mid]['level'])
                ok(v <= c, f'{aid}: {mid}={v} supera CAP Lancio {c}')
                ok(c >= lanci[mid]['cap_threshold'], f'{aid}: CAP Lancio {c} < soglia {lanci[mid]["cap_threshold"]}')
                ok(src == 'prof', f'{aid}: Lancio fuori dalle professionali')
        else:
            ok(False, f'{aid}: Macro {mid} inesistente')
    # prerequisiti: professionali fra loro; fonti nell ordine
    prof = {x['id'] for x in a['professional']}
    for mid in prof:
        if mid in dep_rule:
            ok(any(p in prof for p in dep_rule[mid]), f'{aid}: professionale {mid} senza predecessore professionale')
    owned = set(prof)
    for s in a['sources']:
        rec = srcs.get(s['source'])
        if not ok(rec is not None, f'{aid}: fonte {s["source"]} inesistente'):
            continue
        m1, m2 = s['macros'][0]['id'], s['macros'][1]['id']
        if rec['fixed'] in owned:
            # fissa gia posseduta: entrambe dal pool
            ok(m1 in rec['pool'] and m2 in rec['pool'], f'{aid}: {s["source"]} fissa {rec["fixed"]} gia posseduta ma sostituzione non dal pool ({m1},{m2})')
        else:
            ok(m1 == rec['fixed'], f'{aid}: {s["source"]} prima Macro {m1} != fissa {rec["fixed"]}')
            ok(m2 in rec['pool'], f'{aid}: {s["source"]} scelta {m2} fuori pool {rec["pool"]}')
        for mm in (m1, m2):
            if mm in dep_rule:
                ok(any(p in owned for p in dep_rule[mm]), f'{aid}: {mm} da {s["source"]} senza predecessore')
            ok(mm not in owned, f'{aid}: {mm} duplicata')
            owned.add(mm)
    # Architettura / Sottoclasse
    arch = a['architecture']
    if arch == 'V':
        ok(school in schools, f'{aid}: Arch V senza Scuola valida')
        sc_ = school.replace('-', '')
        ok(a.get('school_capabilities', []) == [f'CAP-{sc_}-01-1', f'CAP-{sc_}-05-1'], f'{aid}: capacita iniziali di Scuola incoerenti')
        ok(len(a.get('spells', [])) == PRO['matrix_V'][0]['spells']['G_bound'], f'{aid}: incantesimi iniziali {len(a.get("spells", []))} != G3 vincolati')
    elif arch == 'IV':
        mods = re.findall(r'\b([A-E])\b', a['subclass'])
        ok(len(mods) == 2 and mods[0] != mods[1], f'{aid}: moduli IV non validi {a["subclass"]}')
    else:
        ok(a['subclass'] in SUBCLASS_BY_ARCH[arch], f'{aid}: Sottoclasse {a["subclass"]} non legale per Arch {arch}')
        if a['subclass'] in LANCIO_SUB:
            ok('M-MGK1' in ids, f'{aid}: {a["subclass"]} richiede Lancio I')
            gp = [p for p in SUB['paths'] if p['name'] == a['subclass']][0]['boxes']['I'].get('G', 0)
            ok(len(a.get('spells', [])) <= gp, f'{aid}: incantesimi {len(a.get("spells", []))} > G della casella I ({gp})')
    # Talento iniziale
    if a['talent'] in TP:
        for p, v in TP[a['talent']]['req'].items():
            ok(pl[p] >= v, f'{aid}: {a["talent"]} richiede {p} {v}')
    elif school:
        ok('M-MGK1' in prof, f'{aid}: Talento di Lancio senza M-MGK1 professionale')
    else:
        ok(False, f'{aid}: Talento {a["talent"]} non riconosciuto')
    # accessi iniziali
    acc = a['initial_accesses']
    ok(len(acc) == CR['initial_accesses']['count'], f'{aid}: accessi iniziali {len(acc)} != 6')
    flat = [o for it in acc for o in it['options']]
    ok(len(flat) == len(set(flat)), f'{aid}: accessi duplicati')
    for it in acc:
        for o in it['options']:
            if ok(o in scs, f'{aid}: {o} inesistente'):
                ok(scs[o]['mother'] in ids, f'{aid}: {o} madre {scs[o]["mother"]} non posseduta')
                nm = re.search(re.escape(o) + r' (.+?)(?: oppure | \(|$)', it['text'])
                ok(nm and nm.group(1).strip() == scs[o]['name'], f'{aid}: nome {o} "{nm.group(1) if nm else None}" != catalogo "{scs[o]["name"]}"')
    # derivati
    d, bonus = derive(a)
    derived_all[aid] = {'derived': d, 'bonuses_applied': bonus}
    pub = a['published_params']
    for k in ('PF', 'PS', 'PM', 'AP', 'initiative', 'movement', 'load_kg'):
        ok(d[k] == pub[k], f'{aid}: {k} ricalcolato {d[k]} != pubblicato {pub[k]} (bonus {bonus})')
    # crediti: Censo del BG - acquisti espressi
    bg = a['sources'][1]['source']
    exp = EXT['censo_credits'][srcs[bg]['censo']['id']]
    for ea in a.get('extra_acquisitions', []):
        for item, price in EXT['item_prices'].items():
            if 'Acquisto iniziale: ' + item in ea:
                exp -= price
    ok(abs(exp - pub['credits_residual']) < 1e-9, f'{aid}: Crediti residui {pub["credits_residual"]} != Censo {bg} - acquisti = {exp}')
    # orientamento vs vocabolario IX.10.10 e limite di due definizioni (III.2.3 / IX.10.2)
    for lab in a.get('orientation', []):
        if lab.lower() not in vocab:
            warn(f'{aid}: etichetta di orientamento "{lab}" assente dal vocabolario IX.10.10')
    pos = sum(npos(l) for l in a.get('orientation', []))
    if pos > 2:
        warn(f'{aid}: orientamento {" / ".join(a["orientation"])} occupa {pos} posizioni (>2; Bruiser = DPS+Tank, IX.10.10)')
    if arch == 'V':
        s = schools[school]
        ok(pl[s['A']] == 11 and pl[s['B']] == 11, f'{aid}: Scuola {school} nodo A+B != 22 (Lancio I richiede CAP 11)')
# coerenza Crediti per BG
for tg in TAG['records']:
    pos = sum(npos(l) for l in tg['pair'])
    if pos > 2:
        warn(f'{tg["id"]}: coppia {" / ".join(tg["pair"])} occupa {pos} posizioni (>2)')
# GDR delle SC
sc_gdr = Counter(g for s in scs.values() for g in s['gdr'])
miss = sorted(g for g in sc_gdr if g.lower() not in vocab)
if miss:
    warn('GDR delle SC assenti dal vocabolario IX.10.10: ' + ', '.join(f'{g}({sc_gdr[g]})' for g in miss))

# ======================================================= 6. Progressione (III.3.1, III.4)
G = PRO['grades']
ok(len(G) == 33 and [g['n'] for g in G] == list(range(1, 34)), 'Gradi != 33 o non ordinati')
ok(G[0]['cost'] == 0 and G[0]['cumulative'] == 0, 'Grado I non gratuito')
run = 0
for g in G:
    run += g['cost']
    ok(g['cumulative'] == run, f'Grado {g["grade"]}: cumulativo {g["cumulative"]} != somma {run}')
for i in range(1, 33):
    ok(G[i]['cumulative'] > G[i - 1]['cumulative'], f'Soglie non strettamente crescenti a {G[i]["grade"]}')
    ok(G[i]['cost'] >= G[i - 1]['cost'] or i == 1, f'Costo per Grado decrescente a {G[i]["grade"]}')
ok(G[-1]['cumulative'] == PRO['_meta']['declared_total_pexp'] == 20000, 'Cumulativo XXXIII != 20.000')
for b in PRO['bands']:
    ok(b['band_total'] == 4 * b['cost_per_grade'] and b['to'] - b['from'] == 3, f'Fascia {b["grades"]}: totale incoerente')
    for g in G[b['from'] - 1:b['to']]:
        ok(g['cost'] == b['cost_per_grade'], f'Grado {g["grade"]}: costo {g["cost"]} != fascia {b["grades"]} {b["cost_per_grade"]}')
ok(sum(b['band_total'] for b in PRO['bands']) == PRO['bands_total'] == 20000, 'Somma fasce != 20.000')
ok(PRO['bands'][0]['from'] == 2 and PRO['bands'][-1]['to'] == 33, 'Fasce non coprono II-XXXIII')
tiers = PRO['tiers']
ok(tiers[0]['from'] == 1 and tiers[-1]['to'] == 33 and all(tiers[i]['to'] + 1 == tiers[i + 1]['from'] for i in range(2)), 'Fasce Principiante/Intermedio/Avanzato')
# migrazione
mig = PRO['migration']['example']
conv = mig['old_total'] * 2 // 3
reach = max((g for g in G if g['cumulative'] <= conv), key=lambda g: g['n'])
ok(conv == mig['converted'] and reach['grade'] == mig['reached_grade'] and conv - reach['cumulative'] == mig['residual'], 'Esempio migrazione III.3.7')
ok(500 * 40 == 20000 and 30000 * 2 // 3 == 20000, 'Fattori scala 500/30000 -> 20000')
for row in PRO['dossier_rewards']['table']:
    ok(row['medium'] == 2 * row['low'] and row['high'] == 3 * row['low'], f'Dossier {row["length"]}: rapporto 1:2:3')
dr = PRO['dossier_rewards']['table']
ok([r['low'] for r in dr] == [40, 80, 120], 'Dossier: premi bassi 40/80/120')

# Matrici I-IV
KEYS = ['P', 'T', 'M', 'R', 'G', 'S', 'H']
M14 = PRO['matrix_I_IV']
ok(len(M14) == 33, 'Matrice I-IV: righe != 33')
for arch in ('I', 'II', 'III', 'IV'):
    tot = Counter()
    for r in M14:
        ok('_raw' not in r[arch], f'Matrice {arch} riga {r["grade"]}: token non riconosciuti')
        tot.update(r[arch])
    pub = PRO['matrix_I_IV_published_totals'][arch]
    for k in KEYS:
        ok(tot[k] == pub[k], f'Matrice {arch}: totale {k} ricalcolato {tot[k]} != pubblicato {pub[k]}')
    ok(sum(pub[k] for k in KEYS) == pub['total_class'], f'Matrice {arch}: Totale Classe {pub["total_class"]} != somma colonne')
    post = PRO['matrix_I_IV_published_post_creation'][arch]
    for k in KEYS:
        ok(tot[k] - M14[0][arch].get(k, 0) == post[k], f'Matrice {arch}: post-creazione {k} {tot[k] - M14[0][arch].get(k, 0)} != {post[k]}')
    ok(M14[0][arch] == {'P': 2, 'T': 1, 'M': 6}, f'Matrice {arch}: riga I != P2 T1 M6')
ut = [r['U'] for r in M14]
ok(sum(ut) == 10 and [r['grade'] for r in M14 if r['U']] == SUB['u_grades'] and [u for u in ut if u] == [2, 3, 3, 2], 'Colonna U: 2/3/3/2 a I/XI/XXII/XXXIII')
ok(all(PRO['matrix_I_IV_published_totals'][a]['U'] == 10 for a in ('I', 'II', 'III', 'IV')), 'U separate != 10')
ok(PRO['matrix_I_IV_published_totals']['I']['R'] == 0 and PRO['matrix_I_IV_published_totals']['III']['R'] == 0, 'III.4.2: I e III senza R')
ok(PRO['matrix_I_IV_published_totals']['II']['T'] == 9, 'III.4.2: II ha 9 T nominali')
ok(all(not M14[ROMAN.index(g)][a] for g in ('XI',) for a in ('I', 'II', 'III', 'IV')), 'Riga XI senza concessioni di Classe')
# Matrice V
M5 = PRO['matrix_V']
tc, ts, tsp = Counter(), Counter(), Counter()
tln = []
for r in M5:
    ok('_raw' not in r['class'], f'Matrice V riga {r["grade"]}: token non riconosciuti')
    tc.update(r['class'])
    for k in ('Sc', 'P3'):
        ts[k] += r['school'].get(k, 0)
    if 'T_Ln' in r['school']:
        tln.append((r['grade'], r['school']['T_Ln']))
    tsp['G_bound'] += r['spells'].get('G_bound', 0)
pv = PRO['matrix_V_published_totals']
ok(tc['P'] == pv['Classe']['P'], f'Matrice V Classe P {tc["P"]} != {pv["Classe"]["P"]}')
ok(tc['T'] == pv['Classe']['T'], f'Matrice V Classe T {tc["T"]} != {pv["Classe"]["T"]}')
ok(tc['M'] == pv['Classe']['M'], f'Matrice V Classe M {tc["M"]} != {pv["Classe"]["M"]}')
ok(tc['G'] == pv['Classe']['G_generic'], f'Matrice V Classe G {tc["G"]} != {pv["Classe"]["G_generic"]}')
ok(len(tln) == pv['Scuola']['T'] == 7, f'Matrice V T-Ln {len(tln)} != 7')
ok(ts['Sc'] == pv['Scuola']['Sc'] == 14, f'Matrice V Sc {ts["Sc"]} != 14')
ok(ts['P3'] == pv['Scuola']['P3'] == 7, f'Matrice V P3 {ts["P3"]} != 7')
ok(tsp['G_bound'] == pv['Incantesimi']['G_bound'] == 24, f'Matrice V G vincolati {tsp["G_bound"]} != 24')
for k in ('Classe', 'Scuola', 'Incantesimi'):
    row = pv[k]
    ok(sum(row[x] for x in ('P', 'T', 'M', 'G_generic', 'Sc', 'P3', 'G_bound')) == row['autonomous'], f'Matrice V {k}: concessioni autonome != somma')
for x in ('P', 'T', 'M', 'G_generic', 'Sc', 'P3', 'G_bound', 'autonomous'):
    ok(sum(pv[k][x] for k in ('Classe', 'Scuola', 'Incantesimi')) == pv['Totale'][x], f'Matrice V Totale {x}')
ok([r['grade'] for r in M5 if r['class'].get('T') and r['n'] > 1] == ['VII', 'XIII', 'XXI', 'XXIX'], 'III.4.3: T generiche a VII/XIII/XXI/XXIX')
ok([r['grade'] for r in M5 if r['class'].get('G')] == ['IV', 'XIX', 'XXIX'], 'III.4.3: G generici a IV/XIX/XXIX')
# finestre Lanci: T-Ln coincidono con Grado minimo III.4.4
win = {l['level']: l for l in LAN['lanci']}
for g, ln in tln:
    lv = ROMAN.index(ln[1:]) + 1 if ln.startswith('L') else None
    ok(lv is not None and win[lv]['min_grade'] == g, f'T-{ln} a {g} != finestra III.4.4')
ok([win[i]['cap_threshold'] for i in range(1, 9)] == list(range(11, 19)), 'Soglie CAP Lanci 11..18')
ok(all(win[i]['min_grade_num'] < win[i + 1]['min_grade_num'] for i in range(1, 8)), 'Finestre Lanci non crescenti')
for i in range(2, 9):
    ok(lanci['M-MGK%d' % i]['predecessor'] == 'M-MGK%d' % (i - 1), f'Predecessore Lancio {i}')
ok(min(a_ + b_ for a_ in range(1, 19) for b_ in range(1, 19) if (a_ + b_) // 2 >= 17) == 34, 'III.4.4: A+B>=34 per CAP 17')
ok(min(s for s in range(3, 55) if min(18, s // 3 + 2) >= 18) == 48, 'III.4.4: A+B+C>=48 per CAP VIII 18')
# fattibilita: Arch V, P di Classe tutti su A/B, creazione A=B=11, C>=7
pc = 0; c_bonus = 0; feas = []
for r in M5:
    if r['n'] > 1:
        pc += r['class'].get('P', 0)
    c_bonus += r['school'].get('P3', 0)
    for lv in range(2, 9):
        if win[lv]['min_grade'] == r['grade']:
            ab = 22 + pc
            if lv <= 7:
                capv = ab // 2
            else:
                capv = min(18, (ab + 7 + c_bonus) // 3 + 2)
            feas.append((lv, r['grade'], ab, capv, win[lv]['cap_threshold']))
for lv, g, ab, capv, thr in feas:
    ok(capv >= thr, f'Fattibilita Lancio {lv} al Grado {g}: CAP {capv} < {thr} (A+B={ab})')
slack = [(lv, g, (ab - (2 * thr if lv <= 7 else 34))) for lv, g, ab, capv, thr in feas]
warn('Margine P (Arch V, tutte le P di Classe su A/B) alle finestre Lancio II..VIII: ' + ', '.join(f'L{lv}@{g}:+{s}' for lv, g, s in slack))

# conoscenza massima a fine carriera (Arch V) vs acquisti magici vincolati concessi
post_classP = sum(r['class'].get('P', 0) for r in M5 if r['n'] > 1)
for a in ARC['records']:
    if a.get('architecture') != 'V':
        continue
    pl = dict(a['pillars_named']); s_ = schools[a['school']]
    for i in range(post_classP):          # P di Classe alternate su A/B (necessario per le finestre)
        k = s_['A'] if pl[s_['A']] <= pl[s_['B']] else s_['B']
        if pl[k] < 18:
            pl[k] += 1
    pl[s_['C']] = min(18, pl[s_['C']] + ts['P3'])
    kn = min(24, (pl['FAT'] + pl['INT'] + pl['EGO'] + pl['COG']) // 3)
    kn_bonus = kn + 2 + 1   # +2 capacita di Scuola "Repertorio" (CAP-SCUxx-0y-2, VII) e +1 TAL-P-INT-01 (V): massimi bonus espressi individuati
    if kn_bonus < pv['Incantesimi']['G_bound']:
        warn(f"{a['id']} ({a['school']}): Conoscenza massima a XXXIII = {kn} (+3 bonus max = {kn_bonus}) con tutte le P su A/B/C < {pv['Incantesimi']['G_bound']} G vincolati: {pv['Incantesimi']['G_bound'] - kn_bonus} G vincolati non spendibili")

# ======================================================= 7. Sottoclassi
def units(g):
    return sum(v for v in g.values())
for p in SUB['paths']:
    seq = [units(p['boxes'][k]) for k in SUB['u_grades']]
    ok(seq == [2, 3, 3, 2], f'Percorso {p["name"]}: unita per casella {seq} != 2/3/3/2')
for m in SUB['modules']:
    ok(len(m['units']) == 5 and all(units(u) == 1 for u in m['units']), f'Modulo {m["id"]}: unita non singole')
sched = SUB['module_schedule']
cov = sorted(tuple(x) for v in sched.values() for x in v)
ok(cov == sorted([(1, i) for i in range(1, 6)] + [(2, i) for i in range(1, 6)]), 'Calendario moduli non copre 5+5 unita')
ok([len(sched[g]) for g in SUB['u_grades']] == [2, 3, 3, 2], 'Calendario moduli 2/3/3/2')
for g in SUB['u_grades']:
    seen = [x for x in sched[g]]
    for mod in (1, 2):
        us = [u for mm, u in seen if mm == mod]
        ok(us == sorted(us), f'Calendario moduli ordine {g}')

# ======================================================= 8. Incidenza Pilastri IV.5.2
cnt = {p: Counter() for p in P9}
for m in macros.values():
    for p in m['node']:
        cnt[p]['polo_%d' % m['polo']] += 1
for p in P9:
    for k in range(1, 6):
        ok(cnt[p]['polo_%d' % k] == INC['table'][p]['polo_%d' % k], f'IV.5.2 {p} Polo {k}: ricalcolato {cnt[p]["polo_%d" % k]} != {INC["table"][p]["polo_%d" % k]}')
    ok(sum(cnt[p].values()) == INC['table'][p]['totale'], f'IV.5.2 {p} totale')
ok(sum(INC['table'][p]['totale'] for p in P9) == INC['_meta']['declared']['presences'] == 106, 'IV.5.2 presenze 106')
pairs = {frozenset(m['node']) for m in macros.values()}
ok(len(pairs) == INC['_meta']['declared']['distinct_pairs'], f'IV.5.2 coppie distinte {len(pairs)} != 25')

# ======================================================= 9. Riferimenti SC in IV.7 e nelle note
def expand(txt):
    out = set(re.findall(r'SC-M\d{3}-\d{2}', txt))
    for a_, b_ in re.findall(r'(SC-M\d{3}-\d{2})–(\d{2})', txt):
        for i in range(int(a_[-2:]), int(b_) + 1):
            out.add(a_[:-2] + '%02d' % i)
    m_ = re.match(r'(SC-M\d{3})-(\d{2}), (\d{2}) oppure (\d{2})', txt)
    if m_:
        out |= {m_.group(1) + '-' + m_.group(k) for k in (2, 3, 4)}
    return out
refs = set()
for x in MD['method_destinations']:
    refs |= expand(x['destination'])
for x in MD['material_families'] + MD['legacy_conversions']:
    refs |= expand(x.get('destination', '') + ' ' + x.get('new', ''))
for m in macros.values():
    refs |= expand(' '.join(m['notes']) + ' ' + m['boundary'])
for r in refs:
    ok(r in scs, f'Riferimento {r} (IV.7/note) inesistente nel catalogo')
# famiglie materiali -> M-23
for x in MD['material_families']:
    for r in expand(x['destination']):
        if r.startswith('SC-M023'):
            ok(r in macros['M-23']['sc_ids'], f'{x["family"]}: {r}')
# nomi IV.7.4 coerenti col catalogo (es. Spada lunga CAT-M07)
ok(scs['SC-M007-07']['index'] == 7 and scs['SC-M004-03']['index'] == 3, 'CAT-M07 destinazioni')

# ======================================================= 10. Regole di creazione
ok(CR['pillars']['base'] * 9 + CR['pillars']['increases_P'] == CR['pillars']['sum_at_creation_before_subclass'], 'Creazione: 9*7+18 != 81')
ok(CR['macros']['professional'] + CR['macros']['from_sources'] == CR['macros']['count'] == 12, 'Creazione: 6+6 != 12')
ok(CR['macros']['from_sources'] == 3 * CR['source_grant']['macros'], 'Creazione: 3 fonti x 2')
# Massimo valore teorico Macro con P 11 alla creazione: CAP <= 11 => coerente col massimo 11
ok(max((a_ + b_) / 2 for a_ in range(7, 12) for b_ in range(7, 12)) == 11, 'CAP massimo alla creazione 11')
# talenti Macro: soglie 11..15 e Sub-Talenti 11..18 raggiungibili (CAP max 18)
ok(CR['talent_macro_line_thresholds']['sub_talent_grades_I_VIII'][-1] <= (18 + 18) / 2, 'Sub-Talento VIII entro CAP max')
# Custom: min Pilastri per Lancio I (A=B=11 -> 8 P su 18)
ok(2 * (11 - 7) <= 18, 'Custom magico: Lancio I richiede 8 P sui due Pilastri del nodo')

if '--write-derived' in sys.argv:
    with open(os.path.join(D, 'archetypes_derived.json'), 'w', encoding='utf-8') as f:
        json.dump({'_meta': {'source': 'Calcolato da checks.py con formule II.2-II.5 su archetypes.json + bonus Talento/Sottoclasse/Scuola (external_refs.json)',
                             'count': len(derived_all), 'notes': 'Vs, Visione, Percezione Passiva, Conoscenza, SPELL e recuperi non sono pubblicati in III.2.2: valori calcolati, non verificabili sul testo.'},
                   'records': derived_all}, f, ensure_ascii=False, indent=1)

print('=' * 70)
print('CHECKS Cap. III-IV  —  superate: %d  fallite: %d  avvisi: %d' % (PASS, FAIL, len(WARN)))
for f in FAILS:
    print('  FAIL:', f)
for w in WARN:
    print('  WARN:', w)
