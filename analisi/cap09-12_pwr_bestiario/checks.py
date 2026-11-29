#!/usr/bin/env python3
"""Verifiche indipendenti Cap. IX (PWR, Gradi d'Incontro) e Cap. XII (Bestiario).
Stdlib only. Uso: python3 -I checks.py   (dalla cartella F_cap09_12 o con path assoluto)"""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap09-12_pwr_bestiario')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import json, os, re, itertools
from fractions import Fraction as Fr
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
D = DATA_DIR
SP = FONTI
CTRL = os.path.join(SP, 'controllo_LB1')

def J(n):
    with open(os.path.join(D, n), encoding='utf-8') as f: return json.load(f)

PW = J('pwr_rules.json'); GD = J('definitions_gdr.json'); EN = J('encounter_rules.json')
NAT = J('bestiary_nat.json'); BB = J('bestiary_bodies.json'); BC = J('bestiary_compositions.json'); RW = J('rewards.json')

OK = 0; KO = 0; FAILS = []; SECTION = ''
def sec(s):
    global SECTION; SECTION = s; print('\n== ' + s)
def check(cond, msg, detail=''):
    global OK, KO
    if cond: OK += 1
    else:
        KO += 1; FAILS.append(f'[{SECTION}] {msg} {detail}')
        print('  FAIL:', msg, detail)
def F(x):
    if isinstance(x, str): return Fr(x.replace(',', '.'))
    return Fr(str(x))
def floor_half(x): return Fr((x * 2).numerator // (x * 2).denominator, 2)

# ------------------------------------------------------------------ motore minimo
def dice(expr):
    """distribuzione di un'espressione 'NdM+K' o costante -> dict valore->prob"""
    m = re.fullmatch(r'(?:(\d+)D(\d+))?([+-]\d+)?|(\d+)', expr)
    if expr.isdigit(): return {int(expr): Fr(1)}
    n, s, k = int(m[1]), int(m[2]), int(m[3] or 0)
    dist = Counter()
    for r in itertools.product(range(1, s + 1), repeat=n): dist[sum(r) + k] += 1
    tot = s ** n
    return {v: Fr(c, tot) for v, c in dist.items()}

def net(gross, pa, pen):
    pa_eff = max(0, pa - pen); ab = min(pa_eff, gross // 2); return max(0, gross - ab)
def mean_net(expr, pa, pen): return sum(p * net(v, pa, pen) for v, p in dice(expr).items())

def grade_of(rho):
    for g in EN['grades']:
        lo = F(g['rho_min_incl']); hi = None if g['rho_max_excl'] is None else F(g['rho_max_excl'])
        if rho >= lo and (hi is None or rho < hi): return g['grade']
    return None
def band_of(p):
    for b in PW['bands_IX_5_5']:
        if p >= b['min_incl'] and (b['max_excl'] is None or p < b['max_excl']): return b['band']
def reward(B, g): return 40 * (B + (g - 1) // 4)
BCLS = RW['B']

# ------------------------------------------------------------------ scale Cap. II (Sez.01 righe 893-1019)
PF_SCALE = [(1.5,3),(2,3),(2.5,3),(3,3),(3.5,3),(4,3),(4.5,4),(5,4),(5.5,4),(6,4),(6.5,4),(7,5),(7.5,5),(8,5),(8.5,5),(9,6),(9.5,6),(10,6),
            (10.5,7),(11,7),(11.5,7),(12,7),(12.5,8),(13,8),(13.5,9),(14,9),(14.5,9),(15,10),(15.5,10),(16,11),(16.5,11),(17,12),(17.5,12),(18,13),
            (18.5,14),(19,14),(19.5,15),(20,16),(20.5,16),(21,17),(21.5,18),(22,19),(22.5,20),(23,21),(23.5,22),(24,23),(24.5,24),(25,25),(25.5,26),(26,27),(26.5,28),(27,30)]
PS_SCALE = [(1,3),(1.5,3),(2,3),(2.5,4),(3,4),(3.5,4),(4,4),(4.5,5),(5,5),(5.5,5),(6,6),(6.5,6),(7,7),(7.5,7),(8,7),(8.5,8),(9,8),(9.5,9),(10,9),(10.5,10),
            (11,11),(11.5,11),(12,12),(12.5,13),(13,14),(13.5,14),(14,15),(14.5,16),(15,17),(15.5,18),(16,19),(16.5,21),(17,22),(17.5,23),(18,25)]
PM_SCALE = [(2.5,4),(3,4),(3.5,5),(4,5),(4.5,6),(5,6),(5.5,7),(6,7),(6.5,8),(7,8),(7.5,9),(8,9),(8.5,10),(9,11),(9.5,12),(10,13),(10.5,13),(11,15)]
AP_SCALE = [(0.5,1),(1,1),(1.5,1),(2,1),(2.5,2),(3,2),(3.5,2),(4,3),(4.5,4),(5,5),(5.5,6),(6,7),(6.5,9)]
def lookup(scale, idx, below=None):
    if idx <= 0: return 0
    base = below
    for t, b in scale:
        if idx >= Fr(str(t)): base = b
    return base
def derive(p, bonus_pf=0, bonus_ap=0):
    STR, COO, TAG, VIT, FAT, INT, EGO, CAR, COG = p
    pf = lookup(PF_SCALE, Fr(STR + VIT + TAG, 2)); ps = lookup(PS_SCALE, Fr(EGO + CAR, 2))
    pm = lookup(PM_SCALE, Fr(FAT, 2) + 2); ap = lookup(AP_SCALE, Fr(COG + INT + COO, 8), below=1)
    return {'PF': min(60, max(0, pf + bonus_pf)), 'PS': min(30, ps), 'PM': min(25, pm), 'AP': min(15, max(0, ap + bonus_ap)),
            'Ini': (COG + COO) // 2, 'Mov': (COO + TAG + 8) // 4, 'Vs': 1 + (COO + VIT) // 4, 'Visione': (INT + COG + 2) // 2,
            'PP': (INT + CAR + EGO + COG) // 4, 'SPELL': (FAT + INT + EGO + COG) // 8, 'Carico': (STR * TAG + 60) // 4,
            '_PF_base': pf, '_AP_base': ap}

# ================================================================== 1. tabelle PWR intrinseco
sec('IX.3 tabelle e formule PWR intrinseco')
for r in PW['intrinsic']['table_IX_3_2']:
    v = r['value']
    check(r['pwr_pillar'] == (3 * v if v >= 7 else 0), f'Pilastro {v}')
    check(r['pwr_macro_owned'] == (v if v >= 7 else 0), f'Macro {v}')
check([r['value'] for r in PW['intrinsic']['table_IX_3_2']] == list(range(7, 19)), 'dominio tabella 7..18')
check(9 * 54 == PW['intrinsic']['max_pillars_total'] == 486, '9 x 54 = 486')
check(5 * 5 == 25 and 8 * 5 == 40 and 25 + 40 == 65, 'linee I-V=25, I-VIII=40, 65')
for r in PW['intrinsic']['extraordinary_macro_increment']['table']:
    v = r['macro_value_reached']; check(r['reference_value'] == v + max(0, v - 10), f'tariffa concessione v={v}')
check([r['macro_value_reached'] for r in PW['intrinsic']['extraordinary_macro_increment']['table']] == list(range(8, 19)), 'dominio tariffa 8..18')
check(18 + 5 * 5 == PW['equipment']['example']['pwr'], 'oggetto Gate 18 + 5 proprieta = 43')
# fasce
bs = PW['bands_IX_5_5']
check(len(bs) == 8, '8 fasce')
check(all(bs[i]['max_excl'] == bs[i + 1]['min_incl'] for i in range(7)) and bs[0]['min_incl'] == 0 and bs[-1]['max_excl'] is None, 'fasce contigue 0..inf')
check(all(bs[i]['min_incl'] * 2 == bs[i + 1]['min_incl'] for i in range(1, 7)), 'fasce geometriche x2 da II')
# ================================================================== 2. esempi IX.6
sec('IX.6 esempi numerici')
syn = PW['examples']['IX_6_2_synthetic']
I = sum(3 * v for v in syn['pillars'] if v >= 7) + sum(v for v in syn['macros'] if v >= 7)
check(I == syn['I'] == 273 and band_of(I) == syn['band'], 'soggetto sintetico 273 fascia V')
check(I + 1 == PW['examples']['IX_6_4_bonus_AP']['I_after'], 'IX.6.4 +1 AP -> 274')
npc = PW['examples']['IX_6_2_npc']
check(sum(npc['items'].values()) == npc['E'] and npc['I'] + npc['E'] == npc['total'] and band_of(npc['total']) == 'V', 'IX.6.2 PNG: E=20, tot 313, fascia V')
check(round(100 * npc['I'] / npc['total'], 2) == npc['quota_I'] and round(100 - npc['quota_I'], 2) == npc['quota_E'], 'IX.6.2 quote 93,61/6,39')
pn = {p['id']: p for p in PW['png_neutral_VI_16_7']}
match = [p['id'] for p in pn.values() if p['pwr']['I'] == npc['I'] and p['pwr']['E'] == npc['E']]
check(match == [npc['id_cited']], 'IX.6.2 cita PNG-N01 "Custode" ma I293/E20/313 e il nome Custode appartengono a', str(match) + '; PNG-N01 = ' + pn['PNG-N01']['name'])
nets = [net(g, 1, 0) for g in range(1, 7)]
check(nets == PW['examples']['IX_6_3_damage']['1D6_PEN0_PA1_nets'], 'IX.6.3 netti 1D6 PA1')
check(mean_net('1D6', 1, 0) == Fr(8, 3) and mean_net('1D6', 1, 1) == Fr(7, 2), 'IX.6.3 medie 8/3 e 3,5')
check(net(2, 1, 0) == 1, 'IX.6.2 randello 2 vs PA1 -> 1')
for s in PW['examples']['IX_6_7_spells']:
    if 'pool_PM' in s:
        check(s['pool_PM'] // s['PM'] == s['casts_fundable'], f"IX.6.7 lanci finanziabili {s['id']} PM {s['pool_PM']}")
    else:
        check(s['PM_pool'] // s['PM_cost'] == s['casts_fundable'], 'IX.6.7 Ricucitura 15/7=2')
check(mean_net('2D4', 1, 0) == 4, 'IX.6.7 Dardo V 2D4 vs PA1 media 4')
check(min(2 // 1, 3) == 2, 'IX.6.7 Dardo I: AP 2 -> 2 lanci/ciclo')
# IX.6.1 BO
for b in PW['bo_configurations_IX_6_1']:
    s = b['src_III_2_2']
    check(s['pillars'] is not None and len(s['pillars']) == 9, f"{b['id']} array Pilastri trovato in III.2.2")
    if s['pillars']:
        pp = sum(3 * v for v in s['pillars'] if v >= 7)
        mac = list(s['macro_prof'].values()) + list(s['macro_sources'].values())
        pm_ = sum(v for v in mac if v >= 7)
        check(len(mac) == 12, f"{b['id']} 12 Macro")
        check(pp == b['pwr_pillars'], f"{b['id']} Pilastri {pp} vs {b['pwr_pillars']}")
        check(pm_ == b['pwr_macro'], f"{b['id']} Macro {pm_} vs {b['pwr_macro']}")
        check(b['pwr_pillars'] + b['pwr_macro'] == b['subtotal'], f"{b['id']} subtotale")
check(len(PW['bo_configurations_IX_6_1']) == 25, '25 configurazioni BO')
# PNG neutri
for p in PW['png_neutral_VI_16_7']:
    w = p['pwr']; pil = sum(3 * v for v in p['pillars'] if v >= 7)
    check(pil == w['pillars'], f"{p['id']} PWR Pilastri {pil} vs {w['pillars']}")
    check(w['pillars'] + w['macro'] + w['dev'] == w['I'] and w['I'] + w['E'] == w['total'], f"{p['id']} I+E")
    check(round(100 * w['I'] / w['total'], 2) == w['quota_I_pct'], f"{p['id']} quota I")
    dp = derive([p['pillars'][i] for i in (0, 1, 2, 3, 4, 5, 6, 7, 8)])  # ordine VI.16.7 assunto = XII.3.2
    for k in ('PF', 'PS', 'PM', 'AP', 'Ini', 'Mov', 'Vs', 'Visione', 'PP', 'SPELL'):
        check(dp[k] == p['params'][k], f"{p['id']} {k} derivato {dp[k]} vs {p['params'][k]}")
for q in PW['png_neutral_XII_14_2']:
    check(pn[q['id']]['pwr']['total'] == q['pwr_ref'] and pn[q['id']]['name'] == q['name'], f"{q['id']} XII.14.2 = VI.16.7")

# ================================================================== 3. Gradi, budget
sec('IX.11 / XII.4 Gradi e budget')
gs = EN['grades']
check(len(gs) == 16 and [g['grade'] for g in gs] == list(range(1, 17)), '16 Gradi')
check(all(F(gs[i]['rho_max_excl']) == F(gs[i + 1]['rho_min_incl']) for i in range(15)), 'intervalli contigui')
check(all(F(g['rho_max_excl']) - F(g['rho_min_incl']) == Fr(1, 10) for g in gs[1:15]), 'ampiezza 0,10 per Gradi 2-15')
check(all(F(g['rho_nominal']) == (F(g['rho_min_incl']) + F(g['rho_max_excl'])) / 2 for g in gs[1:15]), 'nominale = centro (2-15)')
check(F(gs[0]['rho_nominal']) != (F(gs[0]['rho_min_incl']) + F(gs[0]['rho_max_excl'])) / 2, 'NOTA: Grado 01 nominale 0,20 non e il centro di [0;0,25) (atteso)')
check(F(gs[15]['rho_nominal']) == Fr(17, 10) and F(EN['over_nominal_threshold']) == Fr(7, 4), 'Grado 16 nominale 1,70, campo nominale fino a 1,75')
for a, b in zip(gs, EN['grades_XII_4_1']):
    check(a['name'] == b['name'] and F(a['rho_nominal']) == F(b['rho_nominal']) == F(b['T_coeff']), f"IX = XII.4.1 Grado {a['grade']}")
for row in EN['budget_matrix_Q']:
    rn = F(gs[row['grade'] - 1]['rho_nominal'])
    for n, v in row['mult_Q'].items(): check(F(v) == rn * int(n), f"matrice Q Grado {row['grade']} n={n}")
for row in EN['budget_Q50']:
    rn = F(gs[row['grade'] - 1]['rho_nominal'])
    for n, v in row['T'].items(): check(F(v) == rn * 50 * int(n), f"budget Q50 Grado {row['grade']} n={n}")
check(35 + 42 + 57 + 66 == 200 and Fr(200, 4) == 50, 'IX.11.9 G=200 Q=50')
check(grade_of(Fr(1)) == 9 and grade_of(Fr(165, 100)) == 16 and grade_of(Fr(25, 100)) == 2 and grade_of(Fr(0)) == 1, 'soglie esatte al Grado superiore')

# ================================================================== 4. danni e probabilita XII.8
sec('XII.8.4 matrice danno e XII.8.5 probabilita di colpo')
for r in EN['damage_matrix_XII_8_4']:
    for pa in range(4):
        v = mean_net(r['gross'], pa, r['PEN'])
        check(abs(float(v) - r['mean_net'][pa]) < 0.0005 + 1e-9, f"danno {r['gross']} PEN{r['PEN']} PA{pa}", f"calc {float(v):.4f} vs {r['mean_net'][pa]}")
def outcome(R, T):
    if R == 3: return 1, max(0, T - R)
    if R == 18: return 7, None
    if R < T: return 3, T - R
    if R == T: return 4, 0
    return 5, T - R
D3 = dice('3D6')
def p_hit(A, Dt):
    tot = Fr(0)
    for ra, pa_ in D3.items():
        ca, ma = outcome(ra, A)
        if ca not in (1, 3, 4): continue
        for rd, pd in D3.items():
            cd, md = outcome(rd, Dt)
            if ca < cd: win = True
            elif ca > cd: win = False
            elif ma is not None and md is not None and ma != md: win = ma > md
            elif ra != rd: win = ra < rd
            else: win = False  # stallo -> Difensore
            if win: tot += pa_ * pd
    return tot
for r in EN['hit_probability_XII_8_5']:
    for dt, pct in r['pct'].items():
        v = float(p_hit(r['attack_target'], int(dt))) * 100
        check(abs(v - pct) < 0.0006, f"P(colpo) A{r['attack_target']} D{dt}", f"calc {v:.3f} vs {pct}")

# ================================================================== 5. corpi: parametri derivati
sec('XII.3.2 / Cap. II parametri derivati dei 156 corpi')
bodies = BB['bodies']
check(len(bodies) == 156, '156 corpi', str(len(bodies)))
param_fail = Counter()
for b in bodies:
    d = derive(b['pillars'], b['native_bonus']['PF'], b['native_bonus']['AP'])
    for k in ('PF', 'PS', 'PM', 'AP', 'Ini', 'Mov', 'Vs', 'Visione', 'PP', 'SPELL', 'Carico'):
        ok = d[k] == b['params'][k]
        if not ok: param_fail[k] += 1
        check(ok, f"{b['id']} {k}", f"calc {d[k]} vs pubblicato {b['params'][k]}")
    check(max(b['pillars']) <= 18 and min(b['pillars']) >= 1 and max(b['macros'].values()) <= 18, f"{b['id']} campo Pilastri/Macro")
    check(b['params']['PF'] <= 60 and b['params']['PS'] <= 30 and b['params']['PM'] <= 25 and b['params']['AP'] <= 15, f"{b['id']} tetti risorse")
    check(b['attack']['macro_value'] == b['macros'].get(b['attack']['macro']) and b['dodge']['value'] == b['macros'].get('M-31'), f"{b['id']} Macro attacco/Schivata coerenti")
    if d['_PF_base'] + b['native_bonus']['PF'] > 60 or d['_AP_base'] + b['native_bonus']['AP'] > 15:
        check(False, f"{b['id']} bonus nativo oltre il tetto (incremento effettivo minore del nominale)")
print('  errori parametri per campo:', dict(param_fail) or 'nessuno')

# ================================================================== 6. corpi: PWR XII.6.4
sec('XII.6.4 ricalcolo PWR dei corpi')
natd = {f['id']: f for f in NAT['faculties']}
def fac_value(fid, pm, ap_max, quorum_ok=True):
    f = natd[fid]; c = Fr(f['pwr_coeff'])
    if fid == 'NAT-F11' and not quorum_ok: return Fr(0)
    if f['pwr_mode'] == 'passive': return c
    if f['pwr_mode'] == 'one_shot':
        if pm < f['cost_PM'] or ap_max < f['cost_AP']: return Fr(0)
        return c
    if ap_max < f['cost_AP']: return Fr(0)
    s = min(Fr(1), Fr(pm // f['cost_PM'], 3)); return c * s
def body_pwr(b, dmg_override=None, quorum_ok=True):
    known = sum(3 * v for v in b['pillars'] if v >= 7) + sum(v for v in b['macros'].values() if v >= 7)
    d = derive(b['pillars'], b['native_bonus']['PF'], b['native_bonus']['AP'])
    known += (d['PF'] - d['_PF_base']) + (d['AP'] - d['_AP_base'])   # incremento effettivo
    a = b['attack']; dmg = dmg_override or a['damage']
    offense = floor_half(4 * mean_net(dmg, 1, a['PEN']) / a['AP']) if (b['params']['AP'] >= a['AP']) else Fr(0)
    pa = floor_half(Fr(4 * b['native_PA']))
    facs = {}
    for fid in b['faculties']:
        facs[fid] = floor_half(fac_value(fid, b['params']['PM'], b['params']['AP'], quorum_ok))
    if 'NAT-F01' in facs and 'NAT-F11' in facs:  # alternative della stessa funzione: solo il maggiore
        mx = max(facs['NAT-F01'], facs['NAT-F11']); facs['NAT-F01'] = mx; facs['NAT-F11'] = Fr(0)
    native = offense + pa + sum(facs.values())
    return Fr(known), native, {'offense': offense, 'pa': pa, 'facs': facs}
pwr_fail = []
bodyT = {}
for b in bodies:
    k, n, det = body_pwr(b)
    pub = b['published_pwr']; bodyT[b['id']] = k + n
    ok = k == F(pub['known']) and n == F(pub['native']) and F(pub['I']) == F(pub['known']) + F(pub['native']) and F(pub['total']) == F(pub['I']) + F(pub['E'])
    if not ok: pwr_fail.append(b['id'])
    check(k == F(pub['known']), f"{b['id']} noto", f"calc {float(k)} vs {pub['known']}")
    check(n == F(pub['native']), f"{b['id']} nativo", f"calc {float(n)} vs {pub['native']} {det}")
    check(F(pub['total']) == F(pub['known']) + F(pub['native']) + F(pub['E']) and pub['E'] == 0, f"{b['id']} somma I+E")
    for fid in b['faculties']: check(fid in natd, f"{b['id']} facolta {fid} esiste")
print(f'  corpi con PWR ricalcolato identico al pubblicato: {156 - len(pwr_fail)}/156')

# ================================================================== 7. tipologie
sec('XII.14 tipologie, gruppi, fasi')
types = BC['types']; tmap = {t['id']: t for t in types}
check(len(types) == 80, '80 tipologie')
cc = Counter(t['class'] for t in types)
check(cc == Counter({'Singolo': 40, 'Gruppo': 20, 'Mini Boss': 10, 'Boss': 10}), '40/20/10/10', str(cc))
check(Counter((t['class'], t['structure']) for t in types if t['class'] in ('Mini Boss', 'Boss')) == Counter({('Mini Boss', 'Singolo'): 8, ('Mini Boss', 'Gruppo'): 2, ('Boss', 'Singolo'): 9, ('Boss', 'Gruppo'): 1}), 'MB 8+2, Boss 9+1')
check(sum(len(t['body_ids']) for t in types) == 156, 'somma corpi tipologie = 156')
typeT = {}
for t in types:
    check(len(t['body_ids']) == t['members_declared'], f"{t['id']} membri dichiarati")
    tot = sum(bodyT[b] for b in t['body_ids']); typeT[t['id']] = tot
    pub = t['published_pwr']
    sk = sum(F(next(x for x in bodies if x['id'] == b)['published_pwr']['known']) for b in t['body_ids'])
    sn = sum(F(next(x for x in bodies if x['id'] == b)['published_pwr']['native']) for b in t['body_ids'])
    check(sk == F(pub['known']) and sn == F(pub['native']) and F(pub['total']) == sk + sn, f"{t['id']} totale = somma membri pubblicati")
    check(tot == F(pub['total']), f"{t['id']} totale ricalcolato", f"{float(tot)} vs {pub['total']}")
    check('scrap' in t and 1 <= t['scrap']['qty'] <= 8, f"{t['id']} SCART 1..8")
check(sum(1 for t in types if 'scrap' in t) == 80, '80 schede SCART')
decl = {'OST-MB09': Fr(3407, 20) * 1 if False else F('1703,5'), 'OST-MB10': F('2455,5'), 'OST-B10': F('1883,5')}
for k, v in decl.items(): check(typeT[k] == v, f"XII.10.2/XII.11.3 totale {k}", f"{float(typeT[k])} vs {float(v)}")
# fase II
p2json = json.load(open(os.path.join(CTRL, 'phase2.json'), encoding='utf-8'))
bossPF = {}
for t in types:
    if t['class'] == 'Boss' and t['structure'] == 'Singolo':
        b = next(x for x in bodies if x['id'] == t['body_ids'][0])
        ph = t.get('phase2'); check(ph is not None, f"{t['id']} record fase II")
        if not ph: continue
        check(ph['pf_threshold'] == b['params']['PF'] // 2, f"{t['id']} soglia fase II = floor(PF/2)")
        check(ph['AP'] == b['attack']['AP'] and ph['PEN'] == b['attack']['PEN'], f"{t['id']} fase II stesso AP/PEN")
        k, n, _ = body_pwr(b, dmg_override=ph['damage'])
        check(k + n == F(t['phase2_total']), f"{t['id']} PWR fase II", f"{float(k + n)} vs {t['phase2_total']}")
        check(k + n == F(p2json[t['id']]), f"{t['id']} fase II = phase2.json")
        bossPF[t['id']] = (b['params']['PF'], ph)
# tabella XII.11.1 (righe testuali)
import io
sec7 = os.path.join(SP, 'txtA', '3D6_ABYSSIS_Sezione_07_Capitoli_XI_XV.txt')
with open(sec7, encoding='utf-8') as f:
    for l in f:
        m = re.match(r'^(OST-B\d\d) \| PF Massimi (\d+) \| Soglia II (\d+) PF, restando sopra 0 \| Danno I (\S+) \| Danno II (\S+) \| (\d) AP \| PEN (\d)\.$', l.strip())
        if m:
            pf, ph = bossPF[m[1]]; b = next(x for x in bodies if x['type_id'] == m[1])
            check(int(m[2]) == pf and int(m[3]) == ph['pf_threshold'] and m[4] == b['attack']['damage'] and m[5] == ph['damage'] and int(m[7]) == ph['PEN'], f"XII.11.1 riga {m[1]} = scheda")
# GDR cross-ref
names = set()
for d_ in GD['definitions']: names.add(d_['name']); names.update(d_['synonyms'])
for b in bodies:
    for g in b['gdr']: check(g in names, f"{b['id']} GDR '{g}' nel catalogo IX.10.10")
    check(len(b['gdr']) <= 2, f"{b['id']} max 2 Definizioni GDR")
for f_ in NAT['faculties']: check(f_['gdr'] in names, f"{f_['id']} GDR '{f_['gdr']}' nel catalogo")
check(len(NAT['faculties']) == 14 and [f_['id'] for f_ in NAT['faculties']] == [f'NAT-F{i:02d}' for i in range(1, 15)], '14 facolta NAT-F01..F14')
used = Counter(fid for b in bodies for fid in b['faculties'])
check(set(used) == set(natd), 'tutte le 14 facolta usate almeno una volta', str(sorted(set(natd) - set(used))))
# F11 solo su Portavoce di gruppi
for b in bodies:
    if 'NAT-F11' in b['faculties']:
        check(b['id'].endswith('-M01') and b['name'] == 'Portavoce', f"{b['id']} F11 sul Portavoce")
for t in types:
    if t['structure'] == 'Gruppo':
        m1 = next(x for x in bodies if x['id'] == t['body_ids'][0])
        check('NAT-F11' in m1['faculties'], f"{t['id']} Portavoce possiede F11 (capacita collettiva dichiarata)")

# ================================================================== 8. 80 configurazioni di riferimento
sec('XII.15.3 ottanta configurazioni (Q=50, A=0)')
refs = BC['reference_configurations']
check(len(refs) == 80, '80 configurazioni')
check(Counter(r['n'] for r in refs) == Counter({n: 16 for n in range(2, 7)}) and all(sorted(r['reference'] for r in refs if r['n'] == n) == list(range(1, 17)) for n in range(2, 7)), '5 n x 16 riferimenti')
fc = json.load(open(os.path.join(CTRL, 'final_compositions.json'), encoding='utf-8'))
fcm = {(x['n'], x['reference']): x for x in fc}
g16 = 0; gdist = Counter(); nominal_hit = 0
for r in refs:
    tag = f"{r['n']}PG rif{r['reference']:02d}"
    check(r['G'] == 50 * r['n'], f'{tag} G=50n')
    rn = F(gs[r['reference'] - 1]['rho_nominal'])
    check(F(r['budget_T']) == rn * r['G'], f'{tag} budget nominale = rho_n*G')
    T = sum(typeT[t] for t in r['type_ids'])
    check(T == F(r['T_entry']), f'{tag} T ingresso ricalcolato', f"{float(T)} vs {r['T_entry']}")
    rho = T / r['G']
    check(abs(float(rho) - r['rho']) < 0.00005 + 1e-12, f'{tag} rho a 4 decimali', f"{float(rho):.5f} vs {r['rho']}")
    g = grade_of(rho); gdist[g] += 1; g16 += (g == 16); nominal_hit += (g == r['reference'])
    check(g == r['grade_entry'], f'{tag} Grado effettivo', f"{g} vs {r['grade_entry']}")
    nb = sum(len(tmap[t]['body_ids']) for t in r['type_ids'])
    apsum = sum(next(x for x in bodies if x['id'] == b)['params']['AP'] for t in r['type_ids'] for b in tmap[t]['body_ids'])
    hits = sum(min(3, next(x for x in bodies if x['id'] == b)['params']['AP'] // next(x for x in bodies if x['id'] == b)['attack']['AP']) for t in r['type_ids'] for b in tmap[t]['body_ids'])
    check(nb == r['bodies'] and apsum == r['AP'] and hits == r['max_hits'], f'{tag} corpi/AP/colpi', f"{nb}/{apsum}/{hits} vs {r['bodies']}/{r['AP']}/{r['max_hits']}")
    Bmax = max(BCLS[tmap[t]['class']] for t in r['type_ids'])
    gpeak = g; Tp = T
    has_boss1 = [t for t in r['type_ids'] if tmap[t]['class'] == 'Boss' and tmap[t]['structure'] == 'Singolo']
    if has_boss1:
        Tp = T - sum(typeT[t] for t in has_boss1) + sum(F(tmap[t]['phase2_total']) for t in has_boss1)
        gpeak = max(g, grade_of(Tp / r['G']))
        check(r['T_phase2'] is not None and Tp == F(r['T_phase2']) and gpeak == r['grade_max'], f'{tag} T fase II / Grado massimo', f"{float(Tp)} vs {r['T_phase2']}")
    else:
        check(r['T_phase2'] is None, f'{tag} nessuna fase II dichiarata senza Boss Singolo')
    check(reward(Bmax, gpeak) == r['reward'], f'{tag} premio', f"{reward(Bmax, gpeak)} vs {r['reward']}")
    x = fcm.get((r['n'], r['reference']))
    check(x is not None and x['ids'] == r['type_ids'] and F(x['total']) == T and F(x['rho']) == rho and x['grade'] == g and x['final_reward'] == r['reward'] and x['ap'] == r['AP'] and x['max_hits'] == r['max_hits'] and F(x['peak_total']) == Tp,
          f'{tag} = final_compositions.json')
print(f'  distribuzione Gradi effettivi (Q=50): {dict(sorted(gdist.items()))}; Grado 16: {g16}/80; Grado effettivo = Grado nominale del riferimento: {nominal_hit}/80')
check(g16 == 69, 'dato noto: 69/80 al Grado 16', str(g16))
for n in range(2, 7):
    seq = [float(sum(typeT[t] for t in r['type_ids'])) for r in sorted((r for r in refs if r['n'] == n), key=lambda r: r['reference'])]
    inv = sum(1 for i in range(15) if seq[i + 1] < seq[i])
    check(inv == 0, f'MONOTONIA: n={n} T ingresso non decrescente col Grado nominale del riferimento', f'{inv} inversioni; T = {seq}')
check(nominal_hit >= 40, 'ADEGUATEZZA: almeno meta dei riferimenti ricade nel Grado nominale dichiarato', f'{nominal_hit}/80')
# sensibilita: Q realistico
for Qr, lab in ((273, 'Q=273 soggetto sintetico IX.6.2'), (359, 'Q=359 subtotale BO IX.6.1')):
    dist = Counter(grade_of(sum(typeT[t] for t in r['type_ids']) / (Qr * r['n'])) for r in refs)
    print(f'  sensibilita {lab}: Gradi = {dict(sorted(dist.items()))}')
# Q che renderebbe ciascun riferimento nominale (Q_eq = T / (rho_n * n))
qeq = sorted(float(sum(typeT[t] for t in r['type_ids']) / (F(gs[r['reference'] - 1]['rho_nominal']) * r['n'])) for r in refs)
print(f'  Q implicito per centrare il Grado nominale: min {qeq[0]:.1f}, mediana {qeq[40]:.1f}, max {qeq[-1]:.1f}')
# min PWR catalogo vs budget minimo
minT = min(typeT.values()); maxT = max(typeT.values())
print(f'  PWR tipologie: min {float(minT)}, max {float(maxT)}; budget nominale minimo (Grado 01, 2 PG, Q50) = 20')

# ================================================================== 9. ricompense
sec('XII.15 ricompense e Campagna Lunga')
for row in RW['table']:
    for g in range(row['grades'][0], row['grades'][1] + 1):
        for c in ('Singolo', 'Gruppo', 'Mini Boss', 'Boss'):
            check(reward(BCLS[c], g) == row[c], f'tabella premio {c} g{g}')
camp = RW['long_campaign']; tot = 0; ne = 0
for row in camp['rows']:
    cls = {'Singoli': 'Singolo', 'Gruppi': 'Gruppo', 'Mini Boss': 'Mini Boss', 'Boss': 'Boss'}[row['class']]
    check(all(reward(BCLS[cls], g) == row['pexp_each'] for g in range(row['grades'][0], row['grades'][1] + 1)), f"campagna {row['class']} premio coerente con Gradi")
    check(row['encounters'] * row['pexp_each'] == row['total'], f"campagna {row['class']} totale")
    tot += row['total']; ne += row['encounters']
check(tot == camp['encounter_pexp'] == 16960 and tot + camp['dossier_pexp'] == camp['target_pexp'], 'campagna 16.960 + 3.040 = 20.000')
check(ne == camp['total_encounters_declared'] and camp['dossier_sessions'] + camp['sandbox_sessions'] == camp['sessions'], 'campagna 107 incontri, 46+9=55 sessioni')
check(round(ne / camp['sessions'], 2) == camp['avg_per_session_declared'], '107/55 ~ 1,95', f'{ne / camp["sessions"]:.4f}')
# Gradi campagna attesi vs catalogo con Q reali
for Qr in (50, 273, 359):
    for cls, (glo, ghi) in (('Boss', (9, 12)), ('Mini Boss', (9, 12)), ('Gruppo', (9, 12)), ('Singolo', (5, 8))):
        for n in (4,):
            gr = [grade_of(typeT[t['id']] / (Qr * n)) for t in types if t['class'] == cls]
            inr = sum(glo <= x <= ghi for x in gr)
            print(f'  Q={Qr} n={n}: {cls} da solo nei Gradi {glo}-{ghi} della Campagna Lunga: {inr}/{len(gr)} (Gradi {min(gr)}-{max(gr)})')

# ================================================================== 10. analisi (informativa, nessuna asserzione)
sec('ANALISI informativa: PWR come stima di difficolta')
bid = {b['id']: b for b in bodies}
# quota del PWR dovuta ai Pilastri
tp = sum(sum(3 * v for v in b['pillars'] if v >= 7) for b in bodies); tt = sum(bodyT.values())
nat_off = sum(body_pwr(b)[2]['offense'] for b in bodies)
print(f'  quota PWR catalogo da Pilastri: {100 * tp / float(tt):.1f}%  da offesa nativa: {100 * float(nat_off) / float(tt):.1f}%')
# best Q per massimizzare la coincidenza Grado effettivo = Grado nominale
best = max(range(50, 801, 1), key=lambda q: sum(grade_of(sum(typeT[t] for t in r['type_ids']) / (q * r['n'])) == r['reference'] for r in refs))
bh = sum(grade_of(sum(typeT[t] for t in r['type_ids']) / (best * r['n'])) == r['reference'] for r in refs)
print(f'  Q che massimizza i riferimenti nel Grado nominale: Q={best} -> {bh}/80')
# casi AP < costo
lowap = [(b['id'], f) for b in bodies for f in b['faculties'] if natd[f]['cost_AP'] and not natd[f]['passive'] and b['params']['AP'] < natd[f]['cost_AP']]
print(f'  facolta con AP massimi < costo (s=0): {lowap}')
print(f'  corpi con AP < AP attacco: {[b["id"] for b in bodies if b["params"]["AP"] < b["attack"]["AP"]]}')
# proxy di minaccia: danno atteso per ciclo x PF totali (Lanchester-like), contro PG con Difesa pagata a 11 e PA 1
PH = {}
def ph(a, d=11):
    if (a, d) not in PH: PH[(a, d)] = p_hit(a, d)
    return PH[(a, d)]
proxy = {}
for t in types:
    dpr = sum(min(3, bid[x]['params']['AP'] // bid[x]['attack']['AP']) * ph(bid[x]['attack']['macro_value']) * mean_net(bid[x]['attack']['damage'], 1, bid[x]['attack']['PEN']) for x in t['body_ids'])
    hp = sum(bid[x]['params']['PF'] for x in t['body_ids'])
    proxy[t['id']] = float(dpr) * hp
def ranks(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v)
    for k, i in enumerate(s): r[i] = k
    return r
ids = [t['id'] for t in types]; a = ranks([float(typeT[i]) for i in ids]); b_ = ranks([proxy[i] for i in ids]); n_ = len(ids)
rho_s = 1 - 6 * sum((x - y) ** 2 for x, y in zip(a, b_)) / (n_ * (n_ ** 2 - 1))
print(f'  Spearman(PWR, proxy danno x PF) sulle 80 tipologie: {rho_s:.3f}')
pairs = []
for i in ids:
    for j in ids:
        if i < j and abs(float(typeT[i]) - float(typeT[j])) <= 0.1 * float(max(typeT[i], typeT[j])) and min(proxy[i], proxy[j]) > 0:
            pairs.append((max(proxy[i], proxy[j]) / min(proxy[i], proxy[j]), i, float(typeT[i]), proxy[i], j, float(typeT[j]), proxy[j]))
pairs.sort(reverse=True)
for p in pairs[:5]: print(f'  PWR simile (+-10%%) ma proxy x{p[0]:.1f}: {p[1]} PWR {p[2]} proxy {p[3]:.1f} | {p[4]} PWR {p[5]} proxy {p[6]:.1f}')
# PWR/proxy ratio per classe
for c in ('Singolo', 'Gruppo', 'Mini Boss', 'Boss'):
    v = sorted(proxy[t['id']] / float(typeT[t['id']]) for t in types if t['class'] == c and typeT[t['id']] > 0)
    print(f'  {c}: proxy/PWR mediana {v[len(v) // 2]:.3f} (min {v[0]:.3f}, max {v[-1]:.3f})')

print('\n' + '=' * 60)
print(f'ASSERZIONI SUPERATE: {OK}   FALLITE: {KO}')
if FAILS:
    print('Riepilogo fallimenti (prime 40):')
    for x in FAILS[:40]: print('  -', x)
