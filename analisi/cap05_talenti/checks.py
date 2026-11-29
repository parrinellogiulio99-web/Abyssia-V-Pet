#!/usr/bin/env python3
"""Verifiche del Capitolo V (LB1). Stdlib-only. Uso: python3 -I checks.py
Carica data/*.json prodotti da parse.py e ricalcola conteggi, riferimenti, monotonie, costi."""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap05_talenti')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import json, os, re, sys, collections as C

HERE = os.path.dirname(os.path.abspath(__file__))
D = DATA_DIR
def load(n):
    with open(os.path.join(D, n), encoding='utf-8') as fh:
        return json.load(fh)

TAL = load('talents.json'); PAS = load('passive_talents.json'); MAG = load('magic_access_talents.json')
SUB = load('sub_talents.json'); RUL = load('rules.json'); REF = load('macros_ref.json')

passed = failed = 0
fails, warns = [], []
def check(cond, msg):
    global passed, failed
    if cond:
        passed += 1
    else:
        failed += 1; fails.append(msg)
def warn(msg):
    warns.append(msg)

PILLARS = {'STR', 'COO', 'TAG', 'VIT', 'FAT', 'INT', 'EGO', 'CAR', 'COG'}
MACROS = {m['id']: m for m in REF['macros']}
SCREF = {s['id']: s for s in REF['sub_competences']}
T = TAL['talents']; TID = {t['id']: t for t in T}
S = SUB['sub_talents']; SID = {s['id']: s for s in S}
SL = {l['id']: l for l in SUB['lines']}

# ---------------------------------------------------------------- conteggi
check(len(MACROS) == 53, 'Macro in Cap. IV = 53 (trovate %d)' % len(MACROS))
check(len(SCREF) == 251, 'Sub-Competenze in Cap. IV = 251 (trovate %d)' % len(SCREF))
check(len(T) == 265, 'Talenti principali = 265 (%d)' % len(T))
check(len(TAL['lines']) == 53, 'linee principali = 53')
ab = sum(t['role'] == 'ability' for t in T); en = sum(t['role'] == 'enhancement' for t in T)
check(ab == 99 and en == 166, 'abilità/potenziamenti = 99/166 (%d/%d)' % (ab, en))
check(len(PAS['single']) == 21, 'passivi singoli = 21 (%d)' % len(PAS['single']))
check(len(PAS['branched']) == 18, 'passivi ramificati = 18 (%d)' % len(PAS['branched']))
dec = MAG['_meta']['declared']
for k, v in dec.items():
    check(len(MAG[k]) == v, 'magia %s = %d (%d)' % (k, v, len(MAG[k])))
check(len(S) == 2008, 'Sub-Talenti = 2008 (%d)' % len(S))
check(len(SUB['lines']) == 251, 'linee locali = 251 (%d)' % len(SUB['lines']))
check(len(SUB['families']) == 53, 'famiglie V.7.x = 53')
tot = RUL['catalog_totals_V_6_6']
s434 = len(T) + len(PAS['single']) + len(PAS['branched']) + sum(len(MAG[k]) for k in
       ('lancio_access', 'hybridizations', 'elemental_hybridizations', 'subelements', 'specialist_passives', 'mastery_sources'))
check(s434 == tot['total_main'] == 434, 'totale voci principali V.6.6 = 434 (ricalcolato %d)' % s434)
check(s434 + len(MAG['elemental_successors']) == tot['total_with_successors'] == 482, 'totale con successori = 482')
check(sum(v for k, v in tot.items() if k not in ('total_main', 'successors', 'total_with_successors')) == 434,
      'somma righe tabella V.6.6 = 434')

# ---------------------------------------------------------------- unicità ID
allids = [t['id'] for t in T] + [p['id'] for p in PAS['single'] + PAS['branched']] + \
         [x['id'] for k in ('lancio_access', 'hybridizations', 'elemental_hybridizations', 'elemental_successors',
                            'subelements', 'specialist_passives', 'mastery_sources') for x in MAG[k]] + [s['id'] for s in S]
dup = [k for k, v in C.Counter(allids).items() if v > 1]
check(not dup, 'ID unici su tutti i cataloghi (duplicati: %s)' % dup[:5])
check(len(allids) == 482 + 2008, 'ID totali = 2490 (%d)' % len(allids))

# ---------------------------------------------------------------- regole V.2.1 / V.2.2
prog = RUL['main_progression_V_2_1']
check([r['macro_operative_min'] for r in prog] == [11, 12, 13, 14, 15], 'V.2.1 soglie 11..15')
check([r['t_cumulative'] for r in prog] == [1, 2, 3, 4, 5], 'V.2.1 T cumulative 1..5')
check(all(r['cost'] == '1 T' for r in prog), 'V.2.1 costo 1 T')
for r in RUL['abilities_split_V_2_2']:
    check(r['abilities'] + r['enhancements'] == r['total'] == 5, 'V.2.2 riga %s somma 5' % r)
loc = RUL['local_progression_V_6_1']
check([r['macro_operative_min'] for r in loc] == list(range(11, 19)), 'V.6.1 soglie 11..18')
check([r['S_same_sub'] for r in loc] == [1] * 5 + [2] * 3, 'V.6.1 S = 1 (I-V), 2 (VI-VIII)')
check(all(loc[i]['macro_operative_min'] <= loc[i + 1]['macro_operative_min'] and loc[i]['S_same_sub'] <= loc[i + 1]['S_same_sub']
          for i in range(7)), 'V.6.1 monotonia requisiti')
lt = RUL['local_line_totals']
check(lt['T_with_main'] == lt['purchases'] + 5, 'V.6.1 linea completa 8 + 5 principali = 13 T')
check(lt['pwr_line'] == 8 * 5 and lt['pwr_with_main'] == 13 * 5, 'V.7 PWR 40 / 65')

# ---------------------------------------------------------------- Talenti principali
by_macro = C.defaultdict(list)
for t in T:
    by_macro[t['macro']].append(t)
dist = C.Counter()
for l in TAL['lines']:
    mid = l['macro']
    check(mid in MACROS, 'linea %s: Macro esistente in Cap. IV' % mid)
    rs = sorted(by_macro[mid], key=lambda x: x['grade'])
    check([r['grade'] for r in rs] == [1, 2, 3, 4, 5], '%s: Gradi I-V completi' % mid)
    check([r['position'] for r in rs] == [1, 2, 3, 4, 5], '%s: posizioni ID 01-05 coerenti col Grado' % mid)
    check(rs[0]['role'] == 'ability' and rs[0]['capabilities'] == ['A'], '%s: Grado I introduce A (V.2.2)' % mid)
    if mid in MACROS:
        check(MACROS[mid]['name'] == l['macro_name'], '%s: nome Macro uguale al Cap. IV' % mid)
        check(MACROS[mid]['polo'] == l['polo'], '%s: Polo V.3.x = Polo Cap. IV (%s/%s)' % (mid, l['polo'], MACROS[mid]['polo']))
        rc = MACROS[mid].get('raccordo') or {}
        if rc:
            if rc.get('line_name') != l['line_name']:
                warn('%s: nome linea principale V.3 "%s" diverso dal Raccordo IV.3 "%s"' % (mid, l['line_name'], rc.get('line_name')))
    seen = []
    cur_pm, cur_tg = {}, {}
    for r in rs:
        rq = r['requirements']
        check(rq['macro_operative_min'] == 10 + r['grade'], '%s requisito 10+Grado' % r['id'])
        check(all(p in TID for p in rq['predecessors']), '%s predecessori esistenti' % r['id'])
        check(r['cost_t'] == 1, '%s costo 1 T' % r['id'])
        if r['role'] == 'ability':
            c = r['capabilities'][0]
            check(c not in seen, '%s: abilità %s non duplicata' % (r['id'], c))
            check(c == 'ABC'[len(seen)], '%s: abilità in ordine A,B,C' % r['id'])
            seen.append(c)
            n = r['numbers']
            pm = n.get('pm') or ([1] if n.get('a_standard') else None)
            check(bool(pm) and pm[0] > 0, '%s: abilità con costo PM positivo (V.2.2)' % r['id'])
            cur_pm[c] = pm[0] if pm else None
            tg = n.get('target') or ([1] if n.get('a_standard') else [])
            if tg:
                cur_tg[c] = tg[0]
        else:
            for c in r['capabilities']:
                check(c in seen, '%s: potenzia abilità già introdotta (%s)' % (r['id'], c))
            m = re.search(r'(?:costa|costo)\s+(\d+)\s+PM', r['effect_text'])
            if m:
                for c in r['capabilities']:
                    if c in r['effect_text'][:m.start()] or len(r['capabilities']) == 1:
                        p = cur_pm.get(c)
                        check(p is not None and 0 < int(m.group(1)) < p, '%s: riduzione PM %s->%s decrescente e >0' % (r['id'], p, m.group(1)))
                        cur_pm[c] = int(m.group(1))
            m = re.search(r'bonus (?:di |al Target di )?(?:A|B|A e B)?\s*diventa\s+\+(\d)', r['effect_text']) or \
                re.search(r'^Il bonus diventa \+(\d)', r['effect_text'])
            if m and len(r['capabilities']) == 1:
                c = r['capabilities'][0]
                p = cur_tg.get(c)
                if p is not None:
                    check(int(m.group(1)) > p, '%s: bonus Target crescente %s->%s' % (r['id'], p, m.group(1)))
                cur_tg[c] = int(m.group(1))
    dist[len(seen)] += 1
check(sum(k * v for k, v in dist.items()) == 99, 'distribuzione abilità per linea somma 99 (%s)' % dict(dist))
for k, v in dist.items():
    check(k in (1, 2, 3), 'numero abilità per linea in {1,2,3} (V.2.2)')
# sblocchi V.2.5
for u in TAL['unlocks_V_2_5']:
    check(u['talent'] in TID, 'sblocco V.2.5 %s esiste' % u['talent'])
    check(re.search(r'\bconcede\b', TID[u['talent']]['effect_text'], re.I) is not None,
          'sblocco V.2.5 %s menzionato nel record V.3' % u['talent'])
conc = [t['id'] for t in T if re.search(r'(?:^|\. )(?:L’acquisto )?[Cc]oncede (?!\+)', t['effect_text'])]
check(set(conc) <= {u['talent'] for u in TAL['unlocks_V_2_5']}, 'ogni record V.3 con "Concede" è in V.2.5 (%s)' % conc)
# V.2.9 potenziamenti comuni degli esami
EX = {'Metodo consolidato', 'Esame continuato', 'Esame efficiente', 'Metodo completo'}
users = sorted({t['macro'] for t in T if t['name'] in EX}, key=lambda x: int(x[2:]))
check(users == ['M-12', 'M-13', 'M-16', 'M-17', 'M-21', 'M-23', 'M-47', 'M-50'],
      'V.2.9 linee che usano i potenziamenti comuni = elenco dichiarato (%s)' % users)
for m in users:
    check({t['name'] for t in by_macro[m]} >= EX, '%s usa tutti e 4 i potenziamenti comuni' % m)

# ---------------------------------------------------------------- Passivi
for p in PAS['single']:
    rq = p['requirement']
    check(all(x in PILLARS for x in rq['pillars']), '%s: Pilastro valido' % p['id'])
    check(p['cost_t'] == 1 and p['predecessor'] is None, '%s: 1 T, nessun predecessore' % p['id'])
    pil = p['id'].split('-')[2]
    if pil in PILLARS:
        check(pil == rq['pillars'][0], '%s: Pilastro del requisito coerente con l ID' % p['id'])
    check(rq['min'] in (11, 13), '%s: soglia 11 o 13 (%s)' % (p['id'], rq['min']))
    if p['id'].endswith('-02') and rq['min'] != 13:
        warn('%s (%s) richiede %s %d: unico "-02" con soglia 11 invece di 13' % (p['id'], p['name'], pil, rq['min']))
groups = {g['id']: g for g in PAS['groups']}
check(set(groups) == {'COR', 'OSS', 'RIT'}, 'gruppi ramificati COR/OSS/RIT')
for g in groups.values():
    check(all(x in PILLARS for x in g['pillars']) and g['divisor'] == len(g['pillars']), 'gruppo %s: media su %d Pilastri' % (g['id'], g['divisor']))
PB = {p['id']: p for p in PAS['branched']}
for p in PAS['branched']:
    check(p['position'] in (1, 2) and p['branch'] in (1, 2, 3), '%s: ramo 1-3, posizione 1-2' % p['id'])
    if p['position'] == 1:
        check(p['predecessor'] is None and p['requirement']['min'] == 13, '%s: primo elemento senza predecessore, soglia 13' % p['id'])
    else:
        pr = PB.get(p['predecessor'])
        check(pr is not None and pr['group'] == p['group'] and pr['branch'] == p['branch'] and pr['position'] == 1,
              '%s: predecessore primo elemento dello stesso ramo' % p['id'])
        check(pr is not None and p['requirement']['min'] > pr['requirement']['min'], '%s: soglia crescente' % p['id'])
check(C.Counter(p['group'] for p in PAS['branched']) == {'COR': 6, 'OSS': 6, 'RIT': 6}, '3 gruppi × 3 rami × 2')
# effetti identici fra passivi (Anti-Stacking da chiarire)
def eff_sig(p):
    t = p['effect_text']
    t = re.split(r'\. ', t)[0]
    return re.sub(r'\s+', ' ', t.lower()).strip(' .')
def sem_sig(p):
    t = p['effect_text'].split('. ')[0].replace(', entro il Massimo corrente', '')
    q = [re.sub(r'\d+', 'N', x) for x in re.findall(r'\+\d+\s+(?:al Massimo (?:PF|PS|PM)|kg|m|PF|PS|PM|Iniziativa|Percezione Passiva)', t)]
    keys = [k for k in ('Massimo', 'recupero orario', 'recupero ordinario', '4 ore', 'Visione', 'Carico', 'Iniziativa',
                        'Percezione Passiva', 'Veglia', 'Fatica') if k in t]
    return (tuple(q), tuple(keys)) if q else ('txt', re.sub(r'\s+', ' ', t.lower()).strip(' .'))
sig = C.defaultdict(list)
for p in PAS['single'] + PAS['branched']:
    if p.get('position') == 2:
        continue  # i secondi elementi aggiornano il proprio ramo
    sig[sem_sig(p)].append(p['id'])
for k, v in sig.items():
    if len(v) > 1:
        warn('passivi con effetto equivalente (cumulo/Anti-Stacking non specificato): %s -> %s' % (v, str(k)[:90]))

# ---------------------------------------------------------------- Magia
sch = {s['code']: s for s in MAG['schools']}
check(len(sch) == 7 and all({s['A'], s['B'], s['C']} <= PILLARS and len({s['A'], s['B'], s['C']}) == 3 for s in sch.values()),
      '7 Scuole con nodo A/B/C di Pilastri distinti')
mat = MAG['lancio_matrix']
check([r['cap_min'] for r in mat] == list(range(11, 19)), 'V.5.3 CAP 11..18')
gr = [r['char_grade_min'] for r in mat]
check(all(gr[i] < gr[i + 1] for i in range(7)), 'V.5.3 Grado personaggio crescente %s' % gr)
steps = [gr[i + 1] - gr[i] for i in range(7)]
if len(set(steps)) > 1:
    warn('V.5.3 passi di Grado personaggio non uniformi: %s (I,V,IX,XIII,XVII,XXI,XXVI,XXXI)' % steps)
check([r['macro'] for r in mat] == ['M-MGK%d' % k for k in range(1, 9)], 'V.5.3 Macro M-MGK1..8')
grid = {(r['school'], r['lancio']) for r in MAG['lancio_access']}
check(grid == {(s, l) for s in sch for l in range(1, 9)}, 'V.5.4 griglia completa 7×8')
LAN = {r['id']: r for r in MAG['lancio_access']}
for r in MAG['lancio_access']:
    check(all(p in LAN for p in r['requirements_primary']['predecessors']), '%s predecessori esistenti' % r['id'])
pairs = {(r['primary'], r['secondary']) for r in MAG['hybridizations']}
check(pairs == {(a, b) for a in sch for b in sch if a != b}, 'V.5.6 42 ibridazioni = tutte le coppie ordinate distinte')
for r in MAG['hybridizations']:
    check(r['row_label'] in sch[r['primary']]['name'], '%s: etichetta riga = Scuola primaria' % r['id'])
    check(r['col_label'] in sch[r['secondary']]['name'], '%s: etichetta colonna = Scuola secondaria' % r['id'])
    check(r['requirements']['predecessor'] in LAN, '%s: predecessore accesso VI esistente' % r['id'])
AFF = ['Acqua', 'Terra', 'Fuoco', 'Aria']
for r in MAG['elemental_hybridizations']:
    check(AFF[r['p_idx'] - 1] == r['primary_affinity'] and AFF[r['s_idx'] - 1] == r['secondary_affinity'] and r['p_idx'] != r['s_idx'],
          '%s: indici affinità coerenti con riga/colonna' % r['id'])
ELE = {r['id'] for r in MAG['elemental_hybridizations']}
succ = MAG['elemental_successors']
check({(s['hybridization'], s['level']) for s in succ} == {(e, l) for e in ELE for l in range(2, 6)}, 'V.5.8 12×4 successori completi')
SUCC = {s['id'] for s in succ}
for s in succ:
    p = s['requirements']['predecessor']
    check(p in ELE or p in SUCC, '%s: predecessore esistente' % s['id'])
sm = {r['level']: r for r in MAG['elemental_successor_matrix']}
sa = {r['lancio']: r for r in MAG['secondary_access_matrix']}
for lv in range(2, 6):
    check(sm[lv]['elemental_cap_min'] == sa[lv]['secondary_cap_min'] == mat[lv - 1]['cap_min'],
          'L0%d: CAP successore = CAP secondario = CAP matrice primaria (%d)' % (lv, mat[lv - 1]['cap_min']))
    check(sm[lv]['char_grade_min'] == sa[lv]['char_grade_min'] == 21, 'L0%d: Grado minimo XXI' % lv)
    check(sm[lv]['macro'] == 'M-MGK%d' % lv, 'L0%d: Macro M-MGK%d' % (lv, lv))
for r in MAG['subelements']:
    check(r['requirements']['elemental_cap_ab_min'] == mat[2]['cap_min'], '%s: CAP 13 = CAP Lancio III' % r['id'])
    check(r['requirements']['predecessor_primary'] in LAN, '%s: predecessore primario esistente' % r['id'])
    check(int(r['id'][-2]) == AFF.index(r['affinity']) + 1, '%s: cifra affinità coerente' % r['id'])
check(C.Counter(r['affinity'] for r in MAG['subelements']) == {a: 3 for a in AFF}, '3 sottoelementi per affinità')
spec = {r['id']: r for r in MAG['specialist_passives']}
for r in spec.values():
    b = r['requirement_bio']
    check(set(b['pillars']) <= PILLARS and b['divisor'] == len(b['pillars']), '%s: media su Pilastri validi' % r['id'])
check('TAL-P-MAG-INC' in spec['TAL-P-MAG-SIG']['other_requirements'] and
      spec['TAL-P-MAG-SIG']['requirement_bio']['min'] > spec['TAL-P-MAG-INC']['requirement_bio']['min'],
      'ramo INC -> SIG con soglia crescente')
hs = MAG['mastery_sources']
check(sum(h['grants_H'] for h in hs) == 6, 'V.5.11 totale H = 6')
check([h['requirement']['FAT_min'] for h in hs] == [11, 14, 17], 'V.5.11 FAT 11/14/17')
# formule CAP (II.1.4) vs soglie scritte in V.5.3
ok7 = all((((a + b) // 2) >= 17) == (a + b >= 34) for a in range(1, 19) for b in range(1, 19))
ok8 = all(((min(18, (a + b + c) // 3 + 2)) >= 18) == (a + b + c >= 48)
          for a in range(1, 19) for b in range(1, 19) for c in range(1, 19))
check(ok7, 'II.1.4: CAP Lancio VII>=17 <=> A+B>=34 (V.5.3)')
check(ok8, 'II.1.4: CAP Lancio VIII>=18 <=> A+B+C>=48 (V.5.3)')
for lv in range(1, 8):
    need = mat[lv - 1]['cap_min']
    check(all((((a + b) // 2) >= need) == (a + b >= 2 * need) for a in range(1, 19) for b in range(1, 19)),
          'Lancio %d: soglia CAP %d <=> A+B >= %d' % (lv, need, 2 * need))
# CAP ordinario con mezzi punti (V.1.3): 12,5 soddisfa 12 ma non 13
check((12 + 13) / 2 >= 12 and not (12 + 13) / 2 >= 13, 'V.1.3 esempio CAP 12,5')
check(min(12, 12.5) == 12, 'V.1.3 Operativo = min(permanente 12, CAP 12,5) = 12')

# ---------------------------------------------------------------- Sub-Talenti
FAMS = {f['macro']: f for f in SUB['families']}
check(set(FAMS) == set(MACROS), 'famiglie V.7 = 53 Macro del Cap. IV')
for m in MACROS.values():
    n = sum(1 for l in SUB['lines'] if l['macro'] == m['id'])
    check(n == m['declared_sub_count'], '%s: linee V.7 (%d) = Sub-Competenze dichiarate Cap. IV (%s)' % (m['id'], n, m['declared_sub_count']))
name_mis = []
for l in SUB['lines']:
    check(l['id'] in SCREF, '%s: Sub-Competenza esistente in Cap. IV' % l['id'])
    check(l['macro'] in MACROS, '%s: Macro madre esistente' % l['id'])
    check(len(l['records']) == 8, '%s: 8 Gradi' % l['id'])
    if l['id'] in SCREF and l['name'].lower() != SCREF[l['id']]['name'].lower():
        name_mis.append((l['id'], l['name'], SCREF[l['id']]['name']))
for x in name_mis:
    warn('nome Sub diverso fra V.7 e IV.3: %s "%s" vs "%s"' % x)
pat_dev = []
for s in S:
    check(s['line'] in SL, '%s: linea padre esistente' % s['id'])
    check(s['id'].startswith(s['line'].replace('SC-', 'STAL-') + '-'), '%s: ID coerente con la linea' % s['id'])
    check(s['position'] == s['grade'], '%s: posizione ID = Grado' % s['id'])
    rq = s['requirements']
    check(all(t in TID for t in rq['main_talents_required']), '%s: Talenti principali richiesti esistenti' % s['id'])
    check(all(p in SID for p in rq['predecessors']), '%s: predecessori esistenti' % s['id'])
    check(rq['macro_operative_min'] == 10 + s['grade'], '%s: requisito Macro 10+Grado' % s['id'])
    if not s['matches_standard_pattern']:
        pat_dev.append(s['id'])
for l in SUB['lines']:
    rs = [SID[r] for r in l['records']]
    check([r['grade'] for r in rs] == list(range(1, 9)), '%s: Gradi I..VIII ordinati' % l['id'])
    for a, b in zip(rs, rs[1:]):
        ra, rb = a['requirements'], b['requirements']
        check(ra['macro_operative_min'] < rb['macro_operative_min'] and ra['S_same_sub_min'] <= rb['S_same_sub_min']
              and set(ra['main_talents_required']) <= set(rb['main_talents_required']), '%s->%s monotonia requisiti' % (a['id'], b['id']))
    intro = [r['capability'] for r in rs if r['role'] == 'introduction']
    check(intro == ['A', 'B', 'C'], '%s: introduce A, B, C in quest ordine (%s)' % (l['id'], intro))
    check(rs[0]['capability'] == 'A' and rs[0]['role'] == 'introduction', '%s: Grado I introduce A' % l['id'])
# nome della linea principale citato nelle famiglie V.7 vs V.3
LN = {l['macro']: l['line_name'] for l in TAL['lines']}
nref = 0
for f in SUB['families']:
    for n in f['notes']:
        m = re.match(r'^Talento principale di (?:raccordo|riferimento): (.+?)(?:,| ·|\.$)', n['text'])
        if m:
            nref += 1
            if m.group(1).strip() != LN[f['macro']]:
                warn('%s: V.7 cita la linea principale "%s", V.3 "%s"' % (f['macro'], m.group(1), LN[f['macro']]))
    for g in SUB['groups']:
        for n in g['notes']:
            mm = re.match(r'^(M-\d+) \| ([^|]+?) \| ', n['text'])
            if mm and mm.group(1) == f['macro'] and not re.match(r'^(A|B|A e B|A, B e C|Nessuna)$', mm.group(2).strip()):
                nref += 1
                if mm.group(2).strip() != LN[f['macro']]:
                    warn('%s: matrice di gruppo cita "%s", V.3 "%s"' % (f['macro'], mm.group(2), LN[f['macro']]))
WN = {'due': 2, 'tre': 3, 'quattro': 4, 'cinque': 5, 'sei': 6, 'sette': 7, 'otto': 8, 'nove': 9, 'dieci': 10,
      'undici': 11, 'dodici': 12, 'tredici': 13}
ntut = 0
for g in SUB['groups']:
    for n in g['notes']:
        mm = re.match(r'^(M-\d+)(?: —| \|)', n['text'])
        if not mm or mm.group(1) not in MACROS:
            continue
        for w in re.findall(r'[Tt]utte (?:e )?le (\w+) Sub', n['text']):
            if w in WN:
                ntut += 1
                check(WN[w] == MACROS[mm.group(1)]['declared_sub_count'],
                      '%s: "tutte le %s Sub" = Sub dichiarate in IV.3 (%s)' % (mm.group(1), w, MACROS[mm.group(1)]['declared_sub_count']))
check(ntut >= 25, 'citazioni "tutte le N Sub" verificate: %d' % ntut)
check(nref >= 39, 'rinvii V.7 alla linea principale trovati e confrontati: %d' % nref)
for x in pat_dev:
    warn('Sub-Talento fuori dallo schema I=A II=A III=B IV=B V=A VI=C VII=C VIII=C: %s "%s"' % (x, SID[x]['record_text'][:70]))

# catene di costo PM (con "anziché") e di bonus Target per capacità
def clauses(r):
    t = r['record_text']
    out = []
    for cl in re.split(r'(?<=[.;])\s+(?=[ABC]\b)', t):
        m0 = re.match(r'^([ABC])\b', cl)
        out.append((m0.group(1) if m0 else r['capability'], cl))
    return out
cur_pm, cur_tg = {}, {}
pm_chain = tg_chain = 0
for s in S:
    k = s['line']
    if s['role'] == 'introduction':
        n = s['numbers']
        pm = n.get('pm') or ([1] if n.get('a_standard') else None)
        check(bool(pm) and pm[0] > 0, '%s: introduzione con costo PM esplicito positivo' % s['id'])
        cur_pm[(k, s['capability'])] = pm[0] if pm else None
        tg = n.get('target')
        if tg:
            cur_tg[(k, s['capability'])] = tg[0]
        continue
    for cap, cl in clauses(s):
        m = re.search(r'(?:costa|costo(?: scende a)?|scende a)\s+(\d+)\s+PM(?:,?\s+anziché\s+(\d+))?', cl) or \
            re.search(r'costo da (\d+) a (\d+) PM', cl)
        if m:
            if m.re.pattern.startswith('costo da'):
                old, new = int(m.group(1)), int(m.group(2))
            else:
                new, old = int(m.group(1)), (int(m.group(2)) if m.group(2) else None)
            p = cur_pm.get((k, cap))
            check(p is not None and 0 < new < p, '%s: riduzione PM di %s %s->%s positiva e decrescente' % (s['id'], cap, p, new))
            if old is not None:
                check(old == p, '%s: "anziché %s" = costo precedente %s' % (s['id'], old, p))
            cur_pm[(k, cap)] = new
            pm_chain += 1
        mt = re.match(r'^[ABC]:\s*\+(\d)\s+Target', cl) or re.search(r'concede \+(\d) (?:al )?Target', cl)
        if mt and (k, cap) in cur_tg:
            v = int(mt.group(1))
            check(v > cur_tg[(k, cap)], '%s: bonus Target di %s crescente %s->%s' % (s['id'], cap, cur_tg[(k, cap)], v))
            cur_tg[(k, cap)] = v
            tg_chain += 1
        elif mt:
            cur_tg[(k, cap)] = int(mt.group(1))
check(pm_chain > 150, 'catene di riduzione PM verificate: %d' % pm_chain)
check(tg_chain > 300, 'catene di bonus Target verificate: %d' % tg_chain)
check(min(v for v in cur_pm.values() if v is not None) >= 1, 'nessuna capacità locale scende a 0 PM')

# ---------------------------------------------------------------- determinismo (stima)
def det(rs):
    return dict(C.Counter(r['determinism'] for r in rs))
dm, ds = det(T), det(S)
dp = det(PAS['single'] + PAS['branched'])
check(sum(dm.values()) == 265 and sum(ds.values()) == 2008, 'classificazione di determinismo completa')

# ---------------------------------------------------------------- output
print('=== checks.py Capitolo V (LB1) ===')
print('Asserzioni superate: %d  fallite: %d' % (passed, failed))
for f in fails[:60]:
    print('  FAIL', f)
if len(fails) > 60:
    print('  ... altri %d' % (len(fails) - 60))
print('Avvisi (anomalie/ambiguità, non asserzioni): %d' % len(warns))
for w in warns:
    print('  WARN', w)
print('Determinismo stimato (euristica regex, vedi spec.md §8):')
print('  Talenti principali:', dm)
print('  Passivi ordinari  :', dp)
print('  Sub-Talenti       :', ds)
sys.exit(1 if failed else 0)
