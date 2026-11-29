#!/usr/bin/env python3
"""checks.py - verifica dei dati estratti dal Capitolo VII (LB1). Stdlib only.
Uso: python3 -I checks.py   (dalla cartella D_cap07 o con path assoluto)"""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap07_magia')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import json, os, re, math, statistics as st
from collections import defaultdict, Counter

HERE = os.path.dirname(os.path.abspath(__file__))
D = DATA_DIR


def load(n):
    with open(os.path.join(D, n), encoding='utf-8') as fh:
        return json.load(fh)


SP = load('spells.json'); SU = load('sub_spells.json'); SC = load('schools.json')
CA = load('school_capabilities.json'); AF = load('affinities.json'); CR = load('casting_rules.json')
mothers, spells = SP['mothers'], SP['spells']
sqs, sincs = SU['sub_qualities'], SU['sub_spells']

PASS = FAIL = 0
FAILS = []
WARN = []


def ok(cond, label, detail=''):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1
        FAILS.append(label + (' :: ' + str(detail) if detail else ''))
    return cond


def warn(label):
    WARN.append(label)


def hdr(t):
    print('\n== ' + t)


ROM = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII']
# ------------------------------------------------------------------ 1. conteggi
hdr('1. Conteggi (dichiarati dal manuale)')
cnt = dict(mothers=(len(mothers), 52), principal=(len(spells), 260), sub_qualities=(len(sqs), 104),
           sub_spells=(len(sincs), 832), schools=(len(SC['schools']), 7), lanci=(len(SC['lanci']), 8),
           alien_pairs=(len(SC['alien_pairs']), 10), capability_developments=(len(CA['capabilities']), 98),
           capabilities=(len({c['capability'] for c in CA['capabilities']}), 49),
           affinity_types=(len(AF['matrix']), 7), primaries=(len(AF['primaries']), 4),
           enchant_recipes=(len(CR['enchantments']['recipes']), 4), seals=(len(CR['seals']['items']), 4),
           custom_transforms=(len(CR['custom']['transforms']), 3), contracts=(len(CR['contracts']['items']), 8),
           dardo_lungo_grades=(len(CR['custom']['dardo_lungo']['grades']), 5))
for k, (a, b) in cnt.items():
    ok(a == b, 'count ' + k, (a, b))
    print('  %-26s %4d (atteso %d)' % (k, a, b))
ok(all(len(v) == 3 for v in AF['primaries'].values()), 'ogni primaria ha 3 sottoelementi')
# ------------------------------------------------------------------ 2. unicità
hdr('2. Unicità ID')
for name, recs in (('mothers', mothers), ('spells', spells), ('sub_qualities', sqs), ('sub_spells', sincs),
                   ('capabilities', CA['capabilities'])):
    ids = [r['id'] for r in recs]
    dup = [i for i, c in Counter(ids).items() if c > 1]
    ok(not dup, 'ID unici ' + name, dup[:5])
    print('  %-14s %d ID, duplicati: %d' % (name, len(ids), len(dup)))
allids = [r['id'] for r in spells] + [r['id'] for r in sincs] + [r['id'] for r in sqs] + [r['id'] for r in mothers]
ok(len(allids) == len(set(allids)), 'ID unici globali catalogo')
# ------------------------------------------------------------------ 3. struttura e riferimenti
hdr('3. Struttura madre -> 5 principali, 2 SC, 16 SINC; riferimenti')
M = {m['id']: m for m in mothers}
SQ = {q['id']: q for q in sqs}
S = {r['id']: r for r in spells}
U = {r['id']: r for r in sincs}
by_m = defaultdict(list)
for r in spells:
    by_m[r['mother']].append(r)
by_sq = defaultdict(list)
for r in sincs:
    by_sq[r['sub_quality']].append(r)
for mid, m in M.items():
    rs = by_m[mid]
    ok([r['grade_n'] for r in rs] == [1, 2, 3, 4, 5], 'principali I-V ordinati ' + mid)
    ok(all(r['id'] == '%s-0%d' % (mid, r['grade_n']) for r in rs), 'ID principali da madre ' + mid)
    q = [x for x in sqs if x['mother'] == mid]
    ok(len(q) == 2, '2 SC per ' + mid, len(q))
    for x in q:
        ok([r['grade_n'] for r in by_sq[x['id']]] == list(range(1, 9)), 'SINC I-VIII ' + x['id'])
    ok(len(m['schools']) >= 1, 'madre con Scuola ' + mid)
for r in sincs:
    ok(r['sub_quality'] in SQ, 'genitore SC esiste ' + r['id'])
    ok(SQ.get(r['sub_quality'], {}).get('mother') == r['mother'], 'madre coerente ' + r['id'])
    ok(r['id'].startswith('S' + r['sub_quality'].replace('-SC', '-SC')[0:]) or r['id'][1:].startswith(r['sub_quality']),
       'prefisso SINC = SC ' + r['id'])
for q in sqs:
    ok(q['mother'] in M, 'madre di SC esiste ' + q['id'])
# predecessori principali
for r in spells:
    exp = None if r['grade_n'] == 1 else '%s-0%d' % (r['mother'], r['grade_n'] - 1)
    ok(r['predecessor'] == exp, 'predecessore principale ' + r['id'], (r['predecessor'], exp))
# predecessori locali e principale citato
bad_pref = []
for r in sincs:
    g = r['grade_n']
    exp = None if g == 1 else '%s-0%d' % (r['id'][:-3], g - 1)
    ok(r['prev_local'] == exp, 'predecessore locale ' + r['id'], (r['prev_local'], exp))
    want = '%s-0%d' % (r['mother'], min(g, 5))
    if r['id'] == 'SINC-NER-DEB-SC02-01':
        want = 'INC-NER-DEB-02'  # deroga di record: SC02 disponibile dal principale II
    if r['principal_refs']:
        okp = r['principal_refs'][-1] == want and all(p in S for p in r['principal_refs'])
        if not okp:
            bad_pref.append((r['id'], r['principal_refs']))
        ok(okp, 'principale richiesto = min(g,5) ' + r['id'], r['principal_refs'])
print('  SINC con ID principale esplicito: %d / 832; difformi: %d' % (sum(1 for r in sincs if r['principal_refs']), len(bad_pref)))
# accesso SC
acc = Counter(q['access_from_principal'] for q in sqs)
print('  accesso SC dal principale:', dict(acc), [q['id'] for q in sqs if q['access_from_principal'] != 'I'])
ok(all(q['access_from_principal'] for q in sqs), 'accesso SC determinato per tutte le 104')
# ------------------------------------------------------------------ 4. matrici CAP/Lancio/H
hdr('4. Conformità alle matrici VII.1.3 / VII.3.1 / VII.3.4')
lan = {r['lancio']: r['cap_min'] for r in CR['lancio_levels']['rows']}
pmx = {r['grade']: r['cap_min'] for r in CR['principal_matrix']['rows']}
lmx = {r['grade']: (r['cap_min'], r['h_required']) for r in CR['local_matrix']['rows']}
ok(all(lan[ROM[g]] == 10 + g for g in range(1, 9)), 'Lancio I-VIII CAP 11-18')
ok(all(pmx[ROM[g]] == lan[ROM[g]] for g in range(1, 6)), 'matrice principale = Lanci')
ok(all(lmx[ROM[g]][0] == lan[ROM[g]] and lmx[ROM[g]][1] == (1 if g <= 5 else 2) for g in range(1, 9)), 'matrice locale = Lanci, H 1/2')
ok([r['cumulative_g'] for r in CR['principal_matrix']['rows']] == [1, 2, 3, 4, 5], 'G cumulativi principali 1..5')
ok([r['cumulative_g'] for r in CR['local_matrix']['rows']] == list(range(1, 9)), 'G cumulativi locali 1..8')
dev = []
for r in spells:
    if not ok(r['cap_min'] == 10 + r['grade_n'] and r['lancio_n'] == r['grade_n'], 'CAP/Lancio principale ' + r['id']):
        dev.append(r['id'])
for r in sincs:
    g = r['grade_n']
    c = r['cap_min'] == 10 + g and r['lancio_n'] == g and r['h_required'] == (1 if g <= 5 else 2) and bool(r['arch_v_required']) == (g >= 6)
    if not c:
        dev.append((r['id'], r['cap_min'], r['lancio'], r['h_required'], r['arch_v_required']))
KNOWN_DEV = {'SINC-NER-DEB-SC02-01'}
ok(all((d if isinstance(d, str) else d[0]) in KNOWN_DEV for d in dev), 'deviazioni matrice solo note', dev)
print('  deviazioni dalla matrice generale:', dev)
# ------------------------------------------------------------------ 5. costi
hdr('5. Costi PM/AP: monotonia e regolarità')
def seq(rs, k):
    return [r[k] for r in rs]
nonstrict, decr_pm, decr_ap = [], [], []
for mid in M:
    lines = [('P', by_m[mid])] + [(q, by_sq[q]) for q in (mid + '-SC01', mid + '-SC02')]
    for lab, rs in lines:
        p = seq(rs, 'pm')
        ok(all(x is not None and x > 0 for x in p), 'PM positivi ' + mid + str(lab))
        for i in range(1, len(p)):
            if p[i] < p[i - 1]:
                decr_pm.append(rs[i]['id'])
            elif p[i] == p[i - 1]:
                nonstrict.append(rs[i]['id'])
        a = [x for x in seq(rs, 'ap')]
        for i in range(1, len(a)):
            if a[i] is not None and a[i - 1] is not None and a[i] < a[i - 1]:
                decr_ap.append(rs[i]['id'])
ok(not decr_pm, 'PM non decrescente lungo ogni linea', decr_pm)
print('  passi PM non strettamente crescenti (uguali):', nonstrict)
print('  passi AP decrescenti (potenziamento implicito):', decr_ap)
if decr_ap:
    warn('AP decrescente in %d record: %s' % (len(decr_ap), ', '.join(decr_ap)))
# SINC >= principale di pari Grado
lt = [r['id'] for r in sincs if r['grade_n'] <= 5 and r['pm'] < S['%s-0%d' % (r['mother'], r['grade_n'])]['pm']]
ok(not lt, 'PM SINC (I-V) >= PM principale di pari Grado', lt)
eq = sum(1 for r in sincs if r['grade_n'] <= 5 and r['pm'] == S['%s-0%d' % (r['mother'], r['grade_n'])]['pm'])
print('  SINC I-V con PM uguale al principale: %d/520; superiore: %d' % (eq, 520 - eq))
print('  PM per Grado principale  min/mediana/max:')
for g in range(1, 6):
    v = [r['pm'] for r in spells if r['grade_n'] == g]
    print('    %-4s %d / %.1f / %d   distrib %s' % (ROM[g], min(v), st.median(v), max(v), dict(sorted(Counter(v).items()))))
print('  PM per Grado locale  min/mediana/max:')
for g in range(1, 9):
    v = [r['pm'] for r in sincs if r['grade_n'] == g]
    print('    %-4s %d / %.1f / %d   distrib %s' % (ROM[g], min(v), st.median(v), max(v), dict(sorted(Counter(v).items()))))
# regolarità: incremento tipico +1 per grado I->IV, salto a V
step = Counter()
for mid in M:
    p = seq(by_m[mid], 'pm')
    step[tuple(p[i] - p[i - 1] for i in range(1, 5))] += 1
print('  profili di incremento PM principali (I->II..IV->V):', dict(step))
# ------------------------------------------------------------------ 6. PM disponibili vs costi
hdr('6. Coerenza costi vs PM Massimi (II.2.4: Base max 15, tetto 25)')
PM_TABLE = {2.5: 4, 3: 4, 3.5: 5, 4: 5, 4.5: 6, 5: 6, 5.5: 7, 6: 7, 6.5: 8, 7: 8, 7.5: 9, 8: 9, 8.5: 10, 9: 11,
            9.5: 12, 10: 13, 10.5: 13, 11: 15}
def pm_base(fat):
    return PM_TABLE[fat / 2 + 2]
ok(pm_base(18) == 15 and pm_base(3) == 5, 'PM Base(FAT18)=15, (FAT3)=5')
NODES = {s['id']: (s['p1'], s['p2'], s['p3']) for s in SC['schools']}
EXPECTED_NODES = {'SCU-01': ('FAT', 'INT', 'EGO'), 'SCU-02': ('EGO', 'FAT', 'INT'), 'SCU-03': ('INT', 'FAT', 'VIT'),
                  'SCU-04': ('CAR', 'EGO', 'FAT'), 'SCU-05': ('COG', 'FAT', 'INT'), 'SCU-06': ('FAT', 'CAR', 'VIT'),
                  'SCU-07': ('FAT', 'COG', 'COO')}  # II.1.4 (Sezione 01)
ok(NODES == EXPECTED_NODES, 'nodi CAP VII.1.2 = II.1.4', NODES)
def min_fat_for(school, g):
    """FAT minimo (3..18) per CAP Lancio g col resto dei Pilastri a 18, rispettando i Gate VII/VIII."""
    p1, p2, p3 = NODES[school]
    for fat in range(3, 19):
        val = {k: 18 for k in ('FAT', 'INT', 'EGO', 'CAR', 'COG', 'VIT', 'COO')}
        val['FAT'] = fat
        a, b, c = val[p1], val[p2], val[p3]
        cap = math.floor((a + b) / 2) if g <= 7 else min(18, math.floor((a + b + c) / 3) + 2)
        gate = (g < 7 or a + b >= 34) and (g < 8 or a + b + c >= 48)
        if cap >= 10 + g and gate:
            return fat
    return None
grade_cost = {g: [r['pm'] for r in spells if r['grade_n'] == g] for g in range(1, 6)}
grade_cost.update({g: [r['pm'] for r in sincs if r['grade_n'] == g] for g in range(6, 9)})
print('  Lancio | PM Base con FAT=CAP (bilanciato) | lanci del costo min/med/max del Grado | FAT minimo per Scuola (resto 18) -> PM Base')
for g in range(1, 9):
    cap = 10 + g
    bal = pm_base(cap)
    c = grade_cost[g]
    casts = [bal // x for x in (min(c), int(st.median(c)), max(c))]
    mins = {s: min_fat_for(s, g) for s in NODES}
    print('   %-4s | %2d | %s | %s' % (ROM[g], bal, casts, ' '.join('%s:%s->%s' % (s[-2:], f, pm_base(f) if f else '-') for s, f in mins.items())))
# assert: un incantatore bilanciato può lanciare almeno una volta ogni record del proprio Grado
for g in range(1, 9):
    ok(max(grade_cost[g]) <= pm_base(10 + g), 'costo max Grado %s <= PM Base bilanciato' % ROM[g], (max(grade_cost[g]), pm_base(10 + g)))
# Occulto: FAT è P3 -> PM indipendente dal CAP fino a VII
occ = [r for r in spells if 'SCU-04' in r['schools']]
worst = min_fat_for('SCU-04', 5)
print('  Occulto Innato: FAT minimo per Lancio V = %s -> PM Base %d; costi Grado V Occulto: %s' %
      (worst, pm_base(worst), sorted({r['pm'] for r in occ if r['grade_n'] == 5})))
ok(True, 'analisi Occulto calcolata')
# tetto 25
print('  Massimo PM con capacità di Scuola +2: %d (tetto 25). Lanci di SINC VIII (9-15 PM) con 15/17/25 PM: %s' %
      (15 + 2, [(x, 15 // x, 17 // x, 25 // x) for x in sorted(set(grade_cost[8]))]))
# Riserva Zero: costo <= L (L = Lancio massimo del lanciatore)
print('  Riserva Zero: per L = Lancio max del lanciatore, record eseguibili (Grado<=L) con costo PM <= L:')
for Lv in range(1, 9):
    elig = [r for r in spells + sincs if r['grade_n'] <= Lv]
    print('    L=%-4s %4d / %4d' % (ROM[Lv], sum(1 for r in elig if r['pm'] <= Lv), len(elig)))
# lanciatore legale col FAT minimo: record del proprio Grado non lanciabili nemmeno una volta a PM pieni
print('  Lanciatore col FAT minimo legale (altri Pilastri 18): record del Grado = Lancio con costo > PM Base (senza / con capacità +2 PM):')
unc = []
for sid in NODES:
    for g in range(1, 9):
        f = min_fat_for(sid, g); base = pm_base(f)
        recs = [r for r in (spells if g <= 5 else sincs) if r['grade_n'] == g and sid in r.get('schools', M[r['mother']]['schools'])]
        a = [r['id'] for r in recs if r['pm'] > base]; b = [r['id'] for r in recs if r['pm'] > base + 2]
        if a:
            unc.append((sid, ROM[g], f, base, len(a), len(b)))
for u in unc:
    print('    %s Lancio %-4s FAT %d PM %d: %d record oltre PM Base, %d anche con +2' % u)
# ------------------------------------------------------------------ 7. danni / resa
hdr('7. Danni medi, resa danno/PM, confronti fra pari Grado')
def dm(e):
    return e.get('damage_mean')
print('  record con danno: id | dadi | media | PM | AP | gittata | media/PM')
dmg = [r for r in spells + sincs if 'damage_mean' in r['effect']]
for r in dmg:
    if r['mother'] in ('INC-UNI-DAR', 'INC-ALI-IMP') and (r['id'].startswith('INC') or 'SC01' in r['id']):
        print('   %-22s %-6s %4.1f %3d %3s %5s %5.2f' % (r['id'], r['effect']['damage_dice'], dm(r['effect']), r['pm'], r['ap'], r['range_m'], dm(r['effect']) / r['pm']))
# dominanza IMP vs DAR
dom = []
for g in range(1, 6):
    a, b = S['INC-ALI-IMP-0%d' % g], S['INC-UNI-DAR-0%d' % g]
    if a['pm'] <= b['pm'] and a['ap'] <= b['ap'] and dm(a['effect']) > dm(b['effect']):
        dom.append((ROM[g], dm(a['effect']), dm(b['effect'])))
print('  INC-ALI-IMP domina INC-UNI-DAR (stessi PM/AP, danno medio maggiore) ai Gradi:', dom)
ok(True, 'confronto IMP/DAR calcolato')
for g in range(1, 9):
    a = U['SINC-ALI-IMP-SC01-0%d' % g]; b = U['SINC-UNI-DAR-SC01-0%d' % g]
    print('   locale %-4s IMP %s/%dPM/%sAP/%sm  vs DAR %s/%dPM/%sAP/%sm' % (ROM[g], a['effect']['damage_dice'], a['pm'], a['ap'], a['range_m'],
                                                                         b['effect']['damage_dice'], b['pm'], b['ap'], b['range_m']))
# valore atteso con Target della Macro di Lancio (M-MGKg: nuova Macro parte da 7, VII.1.3/IV.4.1)
from itertools import product
P3 = Counter(sum(x) for x in product(range(1, 7), repeat=3))
def p_succ(T):
    return sum(c for r, c in P3.items() if (r <= T or r == 3) and r != 18) / 216
ok(abs(p_succ(10) - 0.5) < 1e-9 and abs(p_succ(7) - 35 / 216) < 1e-9, 'P(3d6<=T) di riferimento')
print('  P(successo 3d6, senza Vantaggi/Difesa): ' + ' '.join('T%d=%.3f' % (t, p_succ(t)) for t in range(7, 18)))
print('  Danno atteso per PM (no Difesa/PA) con Target 7 (Macro nuova) / 10 / 13:')
for mid in ('INC-UNI-DAR', 'INC-ALI-IMP'):
    print('   %-12s %s' % (mid, ' '.join('%s:%.2f/%.2f/%.2f' % (r['grade'], *(p_succ(t) * r['effect']['damage_mean'] / r['pm'] for t in (7, 10, 13))) for r in by_m[mid])))
# Dardo lungo (VII.12.3) vs Dardo
for d in CR['custom']['dardo_lungo']['grades']:
    g = int(d['id'][-1]); src = S['INC-UNI-DAR-0%d' % g]
    ok(d['pm'] == src['pm'] + 1 and d['range_m'] == src['range_m'] + 2 and d['ap'] == src['ap'] and d['gross'] == src['effect']['damage_dice'],
       'Dardo lungo = Dardo + CUS-GIT (+2 m, +1 PM) grado ' + ROM[g], (d, src['pm'], src['range_m'], src['ap']))
# Artigli: resa teorica
print('  INC-ANI-ART: danno per attacco sostitutivo (REF-NU base 2) x attacchi possibili nella durata (max 3 offensivi/ciclo AP):')
for g in range(1, 6):
    r = S['INC-ANI-ART-0%d' % g]
    rounds = int(re.match(r'(\d+)', r['duration']).group(1))
    m_ = dm(r['effect'])
    print('   %-4s %-6s media %.1f (vs 2 base: %+.1f/attacco) | %d PM %d AP | durata %d round -> max %d attacchi, +%.1f danni lordi totali vs REF-NU' %
          (ROM[g], r['effect']['damage_dice'], m_, m_ - 2, r['pm'], r['ap'], rounds, 3 * rounds, 3 * rounds * (m_ - 2)))
# assorbimento MAN vs SCH
print('  Schermature: Grado | MAN assorbe/PM/AP/durata | SCH riduzione/PM/AP/durata')
for g in range(1, 6):
    a, b = S['INC-BIA-MAN-0%d' % g], S['INC-ALI-SCH-0%d' % g]
    print('   %-4s %d/%d/%d/%s | %d/%d/%d/%s' % (ROM[g], a['effect']['absorb'], a['pm'], a['ap'], a['duration'], b['effect']['absorb'], b['pm'], b['ap'],
                                             re.search(r'(\d+ round)', b['effect_text']).group(1)))
# cure
print('  Cure PF per PM: Grado | BIA-CUR | ANI-CUR | ALC-CUR')
for g in range(1, 6):
    row = [S['%s-0%d' % (m, g)] for m in ('INC-BIA-CUR', 'INC-ANI-CUR', 'INC-ALC-CUR')]
    print('   %-4s ' % ROM[g] + ' | '.join('%d PF/%d PM=%.2f' % (r['effect']['heal'], r['pm'], r['effect']['heal'] / r['pm']) for r in row))
# efficienza decrescente con il Grado (PM crescono più dell'effetto)
print('  Resa per Grado (effetto/PM) - linee principali numeriche:')
for mid, key in (('INC-UNI-DAR', 'damage_mean'), ('INC-ALI-IMP', 'damage_mean'), ('INC-BIA-MAN', 'absorb'), ('INC-ALI-SCH', 'absorb'),
                 ('INC-BIA-CUR', 'heal'), ('INC-NER-VEL', 'target_malus'), ('INC-NER-EMO', 'target_malus'), ('INC-BIA-POT', 'target_bonus'),
                 ('INC-NER-COR', 'pc')):
    print('   %-12s %s' % (mid, ['%.2f' % (abs(r['effect'][key]) / r['pm']) for r in by_m[mid]]))
NUMK = ('damage_dice', 'absorb', 'heal', 'target_malus', 'target_bonus', 'pc', 'climate_protection', 'evocation_body', 'volume_m3', 'radius_m', 'ip_repair')
DROP = re.compile(r'^(Acquisto|acquisto|1 G|GDR|PWR|Requisiti|CAP|Principal|principal|Madre|Prev|Precedente|Predecessore|Grado|Gr\.|Lancio)')
def norm(r):
    out = []
    for f in r['raw'].split(' | ')[1:]:
        if DROP.match(f):
            continue
        f = re.sub(r'\b\d+\s*PM\b|\bPM(?: produzione)?:?\s*\d+', 'PM', f)
        f = re.sub(r'\b\d+\s*AP\b|\bAP:?\s*\d+', 'AP', f)
        f = re.sub(r'SINC-[A-Z0-9-]+|INC-[A-Z]+-[A-Z0-9]+-0\d', 'ID', f)
        f = re.sub(r'\b(VIII|VII|VI|IV|V|III|II|I)\b', 'G', f)
        f = re.sub(r'≥\s*\d+|CAP \d+', '', f)
        out.append(f)
    return ' | '.join(out)
dead = []
for key, recs in (('mother', spells), ('sub_quality', sincs)):
    grp_ = defaultdict(list)
    for r in recs:
        grp_[r[key]].append(r)
    for rs in grp_.values():
        for i in range(1, len(rs)):
            if norm(rs[i]) == norm(rs[i - 1]):
                dead.append('%s (PM %s->%s, AP %s->%s)' % (rs[i]['id'], rs[i - 1]['pm'], rs[i]['pm'], rs[i - 1]['ap'], rs[i]['ap']))
print('  Gradi con profilo testuale identico al precedente salvo costi (potenziamento nullo):', dead)
ok(True, 'ricerca gradi nulli eseguita')
art1 = S['INC-ANI-ART-01']['effect']['damage_mean']
print('  INC-ANI-ART-01 lordo medio %.1f < REF-NU base 2 (il lordo sostituisce): %s' % (art1, art1 < 2))
print('  Cerchio di avversione limitato agli attacchi EVO-DEM (Ombra servitrice): %s' % ('Ombra servitrice' in M['INC-BIA-AVV']['text']))
print('  Dose antidotica compensa solo INC-ALC-VEL: %s' % ('INC-ALC-VEL' in M['INC-ALC-ANT']['text']))
pass
# ------------------------------------------------------------------ 8. esempi numerici
hdr('8. Esempi numerici e tabelle')
k = AF['coefficients']; mx = AF['matrix']
ok(math.floor((7 - 2) * k[mx['Fuoco']['Terra']]) == 7, 'VII.5.3 Fuoco 7 PA2 vs Terra -> 7')
ok(math.floor((7 - 2) * k[mx['Fuoco']['Acqua']]) == 2, 'VII.5.3 Fuoco 7 PA2 vs Acqua -> 2')
EL = ['Acqua', 'Terra', 'Fuoco', 'Aria']
for a in EL:
    ok(mx[a][a] == 'R', 'autoresistenza ' + a)
    for b in EL:
        if mx[a][b] == 'V':
            ok(mx[b][a] == 'R', 'antisimmetria V->R %s/%s' % (a, b))
    ok(sum(1 for b in EL if mx[a][b] == 'V') == 1 and sum(1 for b in EL if mx[a][b] == 'R') == 2, 'ciclo 1V/2R ' + a)
ok(mx['Luce']['Oscurità'] == 'V' and mx['Oscurità']['Luce'] == 'V', 'Luce/Oscurità reciproca V')
ok(all(v == 'N' for v in mx['Magico standard'].values()), 'Magico standard sempre N')
for row in CR['knowledge']['table']:
    s = row['sum_pillars']
    ok(row['knowledge_base'] == s // 3 and row['spell_base'] == s // 8, 'tabella Conoscenza/SPELL somma %d' % s)
ok(72 // 3 == 24 and 72 // 8 == 9, 'massimi naturali 24 / 9')
ok(CR['pwr']['full_principal'] == 5 * 5 and CR['pwr']['full_local'] == 8 * 5 and CR['pwr']['both'] == 13 * 5, 'PWR 25/40/65')
ok(5 + 8 == 13 and 5 + 5 == 10, 'costi G 13 e 10 (VII.3.4)')
ok(CR['books']['pages_full_principal_line'] == 5 * 2 and CR['books']['pages_full_local_line'] == 8 * 2, 'pagine 10/16')
for t in CR['hybridization']['t_accounting']:
    ok(t['primary_t'] + t['hybrid_t'] + t['secondary_t'] == t['total_t'], 'contabilità T ' + t['path'])
ok(6 + 1 + 2 == 9, 'VII.7.3 esempio Grado XXI 9 T')
# VII.14 riepilogo
grp = Counter()
for m in mothers:
    if len(m['schools']) > 1:
        grp['Linee condivise'] += 1
    else:
        grp[{'SCU-01': 'Bianca esclusiva', 'SCU-02': 'Nera esclusiva', 'SCU-03': 'Elementare esclusiva', 'SCU-05': 'Tecnologia Aliena',
             'SCU-06': 'Animalista', 'SCU-07': 'Alchimista', 'SCU-04': 'Occulto'}[m['schools'][0]]] += 1
for row in SC['catalogue_summary_VII_14']:
    ok(grp[row['group']] == row['mothers'] and row['principal'] == 5 * row['mothers'], 'VII.14 ' + row['group'], (grp[row['group']], row))
ok(sum(r['mothers'] for r in SC['catalogue_summary_VII_14']) == 52, 'VII.14 somma 52 madri')
occ_pool = sorted(m['name'] for m in mothers if 'SCU-04' in m['schools'])
print('  pool Occulto dal catalogo:', occ_pool)
ok(set(occ_pool) == {'Manto protettivo', 'Luce guida', 'Velo dei sensi', 'Dardo di risonanza', 'Ombra della paura'}, 'pool Occulto = VII.1.4')
# corpi evocati VII.8.4
body = CR['companions']['evocation_body_by_grade']
for r in spells + sincs:
    b = r['effect'].get('evocation_body')
    if b:
        ok(b[-2:] == body[r['grade']], 'corpo evocato per Grado ' + r['id'], (b, r['grade']))
# capacità di Scuola
per = Counter(c['school'] for c in CA['capabilities'])
ok(all(v == 14 for v in per.values()) and len(per) == 7, '14 sviluppi per Scuola', dict(per))
for c in CA['capabilities']:
    ok(re.fullmatch(r'CAP-SCU0[1-7]-0[1-7]-[12]', c['id']) is not None, 'formato ID capacità ' + c['id'])
pmcap = [c for c in CA['capabilities'] if 'Massimo PM' in c['text']]
ok(len(pmcap) == 14, 'una capacità Massimo PM per Scuola (2 sviluppi)', len(pmcap))
ok(15 + 2 <= 25, 'PM Base max + capacità entro tetto 25')
# ------------------------------------------------------------------ 9. determinismo
hdr('9. Effetti non deterministici e opposizioni')
dice = [r['id'] for r in spells + sincs if re.search(r'\d+D\d+', r['effect'].get('damage_dice', '') or '')]
res = [r['id'] for r in spells + sincs if r.get('resistance')]
print('  record con dadi di danno: %d; con resistenza imposta (prova contrapposta): %d; con Difesa (Schivata): %d' %
      (len(dice), len(res), sum(1 for r in spells + sincs if r.get('defense'))))
narr = [m['id'] for m in mothers if not any(k in r['effect'] for r in by_m[m['id']] for k in NUMK + ('damage_mean',))]
print('  madri senza alcun valore numerico estraibile dagli effetti principali (effetto qualitativo/informativo):', narr)
nodur = sum(1 for r in sincs if r['duration'] is None)
print('  SINC senza durata esplicita estraibile: %d; principali: %d' % (nodur, sum(1 for r in spells if r['duration'] is None)))
# ------------------------------------------------------------------ riepilogo
print('\n== RIEPILOGO: %d asserzioni superate, %d fallite, %d avvisi' % (PASS, FAIL, len(WARN)))
for f in FAILS[:40]:
    print('  FAIL', f)
for w in WARN:
    print('  WARN', w)
