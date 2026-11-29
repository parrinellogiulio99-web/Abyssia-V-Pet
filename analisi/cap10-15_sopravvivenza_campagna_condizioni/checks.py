#!/usr/bin/env python3
"""checks.py - G_cap10_11_13_15: verifiche numeriche e di coerenza per Cap. X, XI, XIII, XIV, XV,
Appendici operative e Schermo della Guida (LB1). Solo stdlib. Uso: python3 -I checks.py"""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap10-15_sopravvivenza_campagna_condizioni')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import json, os, re, math, itertools
from fractions import Fraction as Fr
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = DATA_DIR
TXT = os.path.normpath(os.path.join(FONTI, 'txtA'))

def load(n): return json.load(open(os.path.join(DATA, n), encoding='utf-8'))
def txt(n): return open(os.path.join(TXT, n), encoding='utf-8').read()

SUR, CON, DOS, FAG, SHE = (load(x) for x in ('survival_rules.json', 'conditions.json', 'dossier_rules.json', 'faglie.json', 'sheet_schema.json'))
S01 = txt('3D6_ABYSSIS_Sezione_01_Capitoli_I_IV.txt')
S02 = txt('3D6_ABYSSIS_Sezione_02_Capitoli_V_VI.txt')
S03 = txt('3D6_ABYSSIS_Sezione_03_Capitolo_VII.txt')
S06 = txt('3D6_ABYSSIS_Sezione_06_Capitolo_X.txt')
S07 = txt('3D6_ABYSSIS_Sezione_07_Capitoli_XI_XV.txt')
APP = txt('3D6_ABYSSIS_Appendici_operative.txt')
SCR = txt('3D6_ABYSSIS_Schermo_della_Guida.txt')
ALLTXT = {n: txt(n) for n in os.listdir(TXT) if n.endswith('.txt')}

RES = {'pass': 0, 'fail': 0}
FAILS = []
SECTION = ['']
def sec(name):
    SECTION[0] = name; print(f'\n== {name}')
def check(cond, label, detail=''):
    if cond: RES['pass'] += 1
    else:
        RES['fail'] += 1; FAILS.append((SECTION[0], label, detail)); print(f'  FAIL: {label} {detail}')
def approx(a, b, eps=1e-6): return abs(float(a) - float(b)) < eps

# ------------------------------------------------------------------ Cap. X
sec('X.2 Alimentazione e acqua (formule F e S)')
def F_next(F, N):
    N = min(Fr(3), Fr(N))
    return max(Fr(0), F - 1) if N == 3 else F + 1 - N / 3
def S_next(S, A, Q):
    A = min(Fr(A), Fr(Q))
    return max(Fr(0), S - 1) if A == Q else S + 1 - A / Fr(Q)
def grade(v, mins):  # mins = soglie I/II/III
    g = 0
    for i, m in enumerate(mins):
        if v >= m: g = i + 1
    return g
for ex in SUR['food']['text_examples']:
    d = F_next(Fr(5), Fr(str(ex['N']))) - 5
    check(approx(d, ex['delta'], 1e-5), f"X.2.5 N={ex['N']} delta F", f"calc={float(d)}")
for ex in SUR['water']['text_examples_Q1']:
    d = S_next(Fr(5), Fr(str(ex['A'])), 1) - 5
    check(approx(d, ex['delta']), f"X.2.9 Q=1 A={ex['A']} delta S", f"calc={float(d)}")
e = SUR['water']['text_example_Q15']
check(approx(S_next(Fr(5), 1, Fr(3, 2)) - 5, e['delta'], 1e-5), 'X.2.9 Q=1,5 A=1 -> +1/3')
mw = SUR['water']['mixed_window_example']
Q = mw['ordinary_h'] * Fr(1, 8) + mw['intense_h'] * Fr(3, 16)
check(Q == Fr(str(mw['Q'])), 'X.2.2 Q finestra mista 4+4 = 1,25 L', str(Q))
check(SUR['water']['rate_l_per_h']['intense_or_heat_e2_3'] == 1.5 / 8, 'tasso intenso 1,5/8')
# soglie COND catalogo vs survival
Fmins = [g['min'] for g in SUR['food']['grades'][1:]]
Smins = [g['min'] for g in SUR['water']['grades'][1:]]
Wmins = [g['min_h'] for g in SUR['wakefulness']['grades'][1:]]
cmap = {c['id']: c for c in CON['conditions']}
check(Fmins == [g['min'] for g in cmap['COND-011']['grades']] == [2, 4, 6], 'Fame soglie X.2.6 = COND-011 = 2/4/6')
check(Smins == [g['min'] for g in cmap['COND-012']['grades']] == [1, 2, 3], 'Sete soglie X.2.10 = COND-012 = 1/2/3')
check(Wmins == [g['min'] for g in cmap['COND-014']['grades']] == [24, 32, 40], 'Veglia soglie X.4.2 = COND-014 = 24/32/40')
check('Grado I da F 2, II da F 4, III da F 6' in S07 and 'Grado I da S 1, II da S 2, III da S 3' in S07, 'XIV.10.1 testo soglie F/S')
check('Fame I/II/III inizia a F 2/4/6, Sete a S 1/2/3 e Veglia a W 24/32/40' in S07, 'XIV.6.2 testo soglie')
# Esempi X.8.4 / X.8.5
ex = next(x for x in SUR['worked_examples'] if x['ref'] == 'X.8.4')
F = Fr(0); Fs = []; Gs = []
for N in ex['windows_N']:
    F = F_next(F, Fr(str(N))); Fs.append(float(F)); Gs.append(grade(F, Fmins))
check(Fs == ex['expect_F'] and Gs == ex['expect_grade'], 'X.8.4 sequenza F 0,5/1/1,5/2 -> Fame I; 3 porzioni -> F 1', f'{Fs} {Gs}')
ex = next(x for x in SUR['worked_examples'] if x['ref'] == 'X.8.5')
S = Fr(0)
for A in ex['windows_A'][:6]: S = S_next(S, Fr(str(A)), 1)
check(S == ex['expect_S_after_6'] and grade(S, Smins) == 3, 'X.8.5 sei finestre a 0,5 L -> S=3, Sete III')
start_III = grade(S, Smins) == 3; S7 = S_next(S, Fr('0.5'), 1)
check(start_III and grade(S7, Smins) == 3, 'X.8.5 settima incompleta inizia e termina a III -> 1 PF')
check(S_next(S, 1, 1) == ex['alt_7th_complete_S'], 'X.8.5 settima completa -> S=2, nessun danno')
check(S_next(Fr(4), 1, 1) == 3, 'X.2.11 da S=4 finestra completa -> S=3 (Sete III senza danno)')

def simulate_privation(days, food_N=0, water_A=0, Q=1):
    """Scenario: 'days' giorni con N porzioni/24h e A litri per ciascuna finestra di 8h. Restituisce cronologia."""
    F = Fr(0); S = Fr(0); pf = 0; rows = []
    for d in range(1, days + 1):
        for w in range(3):
            sg0 = grade(S, Smins); S = S_next(S, water_A, Q)
            if sg0 == 3 and water_A < Q and grade(S, Smins) == 3: pf += 1
        fg0 = grade(F, Fmins); F = F_next(F, food_N)
        if fg0 == 3 and food_N < 3 and grade(F, Fmins) == 3: pf += 1
        rows.append((d, float(F), grade(F, Fmins), float(S), grade(S, Smins), pf))
    return rows
rows = simulate_privation(10)
print('  Scenario 0 cibo / 0 acqua (fine giorno): giorno, F, Fame, S, Sete, PF persi cumulati')
for r in rows: print('   ', r)
check(rows[0][4] == 3 and rows[0][5] == 0, 'Senza acqua: Sete III dopo 24 h senza danno')
check(rows[1][5] == 3, 'Senza acqua: 3 PF nel 2o giorno (finestre 4,5,6)')
check([r[2] for r in rows] == [0, 1, 1, 2, 2, 3, 3, 3, 3, 3], 'Senza cibo: Fame I g2, II g4, III g6')
food_only = simulate_privation(10, 0, 1, 1)
check([r[5] for r in food_only] == [0, 0, 0, 0, 0, 0, 1, 2, 3, 4], 'Solo digiuno: primo PF a fine giorno 7, poi 1/giorno', str([r[5] for r in food_only]))
half = simulate_privation(10, Fr(3, 2), Fr(1, 2), 1)
check(half[1][4] == 3, 'Mezze razioni d\'acqua: Sete III dopo 6 finestre (2 giorni)')

sec('X.2.15-18 Scorte e contenitori')
for r in SUR['supplies']['reference_table']:
    n, d = r['n'], r['d']
    check(r['portions'] == 3 * n * d and r['water_l'] == 3 * n * d, f'X.2.17 {n}x{d} porzioni/acqua')
    check(approx(r['mass_kg'], 0.9 * n * d + 3 * n * d) and approx(r['mass_kg'], 3.9 * n * d), f'X.2.17 {n}x{d} massa 3,9nd')
    check(approx(r['cost_cr'], 0.5 * 3 * n * d + 0.2 * 3 * n * d) and approx(r['cost_cr'], 2.1 * n * d), f'X.2.17 {n}x{d} costo 2,10nd')
ex = next(x for x in SUR['worked_examples'] if x['ref'] == 'X.8.2')['expect']
check(approx(36 * 0.3, ex['ration_kg']) and approx(36 * 0.5, ex['ration_cr']) and approx(36 * 0.2, ex['water_cr']), 'X.8.2 razioni 10,8 kg/18 Cr; acqua 7,20 Cr')
check(approx(2 * 0.6 + 12 * 0.2, ex['extra_containers_kg']) and approx(46.8 + 3.6, ex['with_new_containers_kg']) and approx(50.4 + 4 * 0.2, ex['total_kg']), 'X.8.2 contenitori 3,6 / 50,4 / 51,2 kg')
check(4 + 2 * 10 + 12 * 1 == 36, 'X.8.2 capacita\' 4+20+12 = 36 L')
c = {x['id']: x for x in SUR['supplies']['containers']}
check(approx(c['OGG-004']['empty_kg'] + 1, c['OGG-004']['full_water_kg']) and approx(c['OGG-070']['empty_kg'] + 10, c['OGG-070']['full_water_kg']), 'X.2.18 masse piene acqua')
check(approx((c['OGG-070']['full_fuel_OGG072_kg'] - 0.6) / 10, 0.8) and 'OGG-072 — Combustibile per trasporto, 1 L | Massa: 0,8 kg' in ALLTXT['3D6_ABYSSIS_Sezione_04_Capitolo_VIII.txt'], 'X.2.18 tanica carburante 8,6 kg coerente con OGG-072 0,8 kg/L (VIII)')
check('OGG-006 — Razione ordinaria | Massa: 0,3 kg | Prezzo: 0,50 Cr' in ALLTXT['3D6_ABYSSIS_Sezione_04_Capitolo_VIII.txt'], 'X.2.3 OGG-006 = VIII')
check(SUR['supplies']['archetype_starting_kit'] == {'ref': 'X.2.19', 'OGG-005': 1, 'OGG-006': 2}, 'X.2.19 dotazione 1 L + 2 porzioni')
fl = SUR['digestive']['treatments'][0]
check(3 * fl['min_per_l'] == 30 and fl['charge_l'] - 3 == 17, 'X.6.18 filtro: 3 L -> 30 min, carica residua 17 L')

sec('X.3 Sforzo e Fatica')
def Bf(s, v): return max(1, (s + v) // 4)
for row in SUR['effort']['B_table']:
    for sm in range(row['sum_min'], row['sum_max'] + 1):
        check(max(1, sm // 4) == row['B'], f'X.3.1 tabella B somma {sm}', f"{sm//4} vs {row['B']}")
check(Bf(7, 7) == 3, 'X.3.1 STR7 VIT7 -> B 3')
class Effort:
    def __init__(s, B, fat=0, U=Fr(0), pf=0): s.B, s.fat, s.U, s.pf = B, fat, Fr(U), pf
    def add(s, h, E):
        s.U += Fr(h) * E
        while s.U >= s.B:
            s.U -= s.B
            if s.fat < 3: s.fat += 1
            else: s.pf += 1
    def rest(s, hours):
        for _ in range(int(hours)): s.fat = max(0, s.fat - 1); s.U = Fr(0)
    def setB(s, B):
        s.B = B
        while s.U >= s.B:
            s.U -= s.B
            if s.fat < 3: s.fat += 1
            else: s.pf += 1
e = Effort(3, 2, 2); e.add(4, 1)
check((e.fat, e.U, e.pf) == (3, 0, 1), 'X.3.8 B3 Fatica II U2 +4h E1 -> III, U0, 1 PF')
e = Effort(3, 3, 2); e.rest(3)
check((e.fat, e.U) == (0, 0), 'X.3.11 Fatica III U2 + 3h riposo -> 0')
e = Effort(5, 0, 4); e.setB(3)
check((e.fat, e.U) == (1, 1), 'X.3.14 B5 U4 -> B3: un blocco, U1')
check(Fr(10 * 6, 3600) * 2 * 60 == 2, 'X.3.4 dieci round = 60 s effettivi = 2 min equivalenti')
ex = next(x for x in SUR['worked_examples'] if x['ref'] == 'X.8.3')
e = Effort(Bf(ex['STR'], ex['VIT'])); km = 0; vs = ex['Vs_kmh']; ok = True
for seg, exp in zip(ex['segments'], ex['expect']['after_seg']):
    speed = vs / 2 if e.fat == 3 else vs
    e.add(seg['h'], seg['E']); km += speed * seg['h']
    ok &= (e.fat, e.U, km) == (exp['fatigue'], exp['U'], exp['km']) and e.pf == exp.get('pf_loss', 0)
check(ok, 'X.8.3 marcia: 24 km Fatica II, 36 km III, 42 km +1 PF')
e.rest(2); check(e.fat == 1, 'X.8.3 due ore di riposo: III -> I')

sec('X.4 Veglia e recuperi')
dmg = [w for w in range(0, 81) if w >= 48 and (w - 48) % 8 == 0]
check(dmg == [48, 56, 64, 72, 80], 'X.4.3 danni Veglia a 48/56/64/72/80')
check([grade(w, Wmins) for w in (23.9, 24, 31.9, 32, 39.9, 40)] == [0, 1, 1, 2, 2, 3], 'X.4.2 limiti Veglia')
def rest_sim(hours, pillars=7, start_fatigue=0, blocked_other=False):
    """riposo valido orario; PF ogni 4h consecutive non impedite; Fatica III impedisce PF."""
    pf_amt = (pillars + pillars) // 6; ps_amt = pf_amt; pm_amt = pf_amt
    fat = start_fatigue; pf = ps = pm = 0; pf_run = 0; first_pf = None
    for h in range(1, hours + 1):
        blocked = fat == 3 or blocked_other  # impedimento valutato durante l'ora
        fat = max(0, fat - 1)
        ps += ps_amt; pm += pm_amt
        if blocked: pf_run = 0
        else:
            pf_run += 1
            if pf_run == 4:
                pf += pf_amt; pf_run = 0; first_pf = first_pf or h
    return pf, ps, pm, first_pf
ex = next(x for x in SUR['worked_examples'] if x['ref'] == 'X.8.7')['expect']
check(rest_sim(8)[:3] == (ex['PF'], ex['PS'], ex['PM']), 'X.8.7 otto ore: +4 PF +16 PS +16 PM')
ex = next(x for x in SUR['worked_examples'] if x['ref'] == 'X.8.8')['expect']
r = rest_sim(8, start_fatigue=3)
check(r[0] == ex['PF'] and r[3] == ex['first_PF_instance_at_h'], 'X.8.8 da Fatica III: prima istanza PF alla 5a ora, 2 PF in 8 h', str(r))
check(rest_sim(9, start_fatigue=3)[0] == 4, 'X.8.8 seconda istanza alla 9a ora')
check('$\\text{PF per istanza = }\\left\\lfloor \\frac{\\text{VIT + STR}}{\\text{6}}' in S01 and 'Recupero PF = floor((VIT + STR) / 6)' in S07, 'II.5.1 = XIV.9.2 formula PF')
check('floor((EGO + CAR) / 6)' in S07 and 'EGO + CAR' in S01 and 'floor((COG + FAT) / 6)' in S07 and 'COG + FAT' in S01, 'II.5.1 = XIV.9.2 formule PS/PM')
blk_sur = set(SUR['natural_recovery']['blocked_PF_by'])
blk_con = set()
for cnd in CON['conditions']:
    for g, v in cnd.get('effects_per_grade', {}).items():
        if isinstance(v, dict) and 'PF' in v.get('recovery_blocked', []):
            blk_con.add(f"{cnd['name']} {g}")
check(blk_sur == blk_con, 'X.4.10 impedimenti PF = gradi con recovery_blocked nel catalogo COND', str(blk_sur ^ blk_con))

sec('X.5 Freddo e Caldo')
tab = SUR['climate']['exposure_table']
for a in range(4):
    check(tab[str(a)] == [max(0, a - p) for p in range(4)], f'X.5.21 riga intensita\' {a} = max(0, I-P)')
dur = SUR['climate']['intensity_dose_interval_min']
w = SUR['climate']['worked_example_X_5_22']
e1 = max(0, w['ambient'] - w['P_initial']); D = Fr(w['hours_at_e1'] * 60, dur[str(e1)])
check(e1 == 1 and D == Fr(str(w['D_after'])), 'X.5.22 e1, dopo 2 h D=0,5')
e2 = max(0, w['ambient'] - w['P_after_damage']); need = (1 - D) * dur[str(e2)]
check(e2 == w['e_after'] and need == w['minutes_to_complete'] and -e2 == w['test_difficulty'], 'X.5.22 IP2 -> e2, 30 min completano la dose, difficolta\' -2')
D = Fr(30, 60)  # X.5.9: 30 min a e2 -> 0,5 ; poi e3: 5 min completano
check(D + Fr(5, 10) == 1, 'X.5.9 30 min a e2 + 5 min a e3 = 1 dose')
def thermal_test(grade_before, outcome):
    o = SUR['climate']['outcomes'][outcome]
    new = min(3, grade_before + o['grade_delta']); pf = o.get('pf_if_already_III', 0) if grade_before == 3 else 0
    return new, pf
check(thermal_test(2, 'fumble') == (3, 0), 'X.5.13 da II un Fumble porta a III senza PF')
check(thermal_test(3, 'fumble') == (3, 2) and thermal_test(3, 'failure') == (3, 1) and thermal_test(3, 'success') == (3, 0), 'X.5.13 danni a III: 1/2 PF')
check(thermal_test(2, 'success') == (2, 0), 'X.5.12 riuscita non riduce il grado')
# M-3 operativa 10, e2 -> Target 8
check(10 - 2 == 8, 'X.5.10 esempio M-3 10, e2 -> Target 8')

sec('X.6 Contaminazione digestiva')
def dig(C, outcome):
    if outcome in ('success', 'equal', 'critical', 'auto_success'): return None
    return C if outcome in ('failure', 'auto_failure') else min(3, C + 1)
check([dig(c, 'failure') for c in (1, 2, 3)] == [1, 2, 3] and [dig(c, 'fumble') for c in (1, 2, 3)] == [2, 3, 3], 'X.6.12 C1/2/3 -> I/II/III ; Fumble II/III/III')
check(6 - 2 == 4, 'X.6.11 senza Possesso C2: Target base 6 -> 4')
def eff_grade(sources, t): return max([g for (g, a, b) in sources if a <= t < b], default=0)
src = [(3, 10, 18), (1, 14, 22)]
check([eff_grade(src, t) for t in (10, 17.99, 18, 21.99, 22)] == [3, 3, 1, 1, 0], 'X.6.15 sovrapposizione III 10-18 e I 14-22')
check(len(SUR['digestive']['sources']) == 3 and len(SUR['digestive']['exposures']) == 2, 'X.6.6/X.6.9 conteggi 3 FNT e 2 EXP-DIG')
check(len(re.findall(r'^COND-01[1-7] — ', S06, re.M)) == 7, 'X.7.1 sette Condizioni COND-011..017 nel testo')

sec('X.4.19 / X.9 varie')
for row in SUR['van_rest']['rows']:
    check(row['seats'] == 3 - row['beds'] and row['m3'] == 4 - row['beds'], f"X.4.19 VCL-007 con {row['beds']} giacigli")
check(SUR['corruption_retreat']['consecutive_valid_days'] == 7 and 'sette giorni consecutivi validi' in S01, 'X.9.3 = II.6.5: sette giorni')

# ------------------------------------------------------------------ Cap. XI
sec('XI Dossier, Orologio, ricompense')
lens = {l['name']: l for l in DOS['lengths']}
for L, qs in DOS['clock']['threshold_table'].items():
    L = int(L)
    check(qs == [L // 4, L // 2, 3 * L // 4, L] and L % 4 == 0, f'XI.5.2 soglie L={L}')
xiii_tab = {int(m.group(1)): [int(m.group(i)) for i in (2, 3, 4, 5)] for m in re.finditer(r'\| L (\d+) \| Q1 (\d+) \| Q2 (\d+) \| Q3 (\d+) \| Q4 (\d+)\.', S07)}
check(xiii_tab == {int(k): v for k, v in DOS['clock']['threshold_table'].items()}, 'XIII.6 tabella soglie = XI.5.2', str(xiii_tab))
check(sorted(l['L'] for l in DOS['lengths']) == sorted(xiii_tab), 'XI.4.1 L = {16,48,64,80}')
dval = [d['d'] for d in DOS['difficulties']]
for name, row in DOS['rewards']['pexp_matrix'].items():
    check(row == [40 * lens[name]['l_coef'] * d for d in dval], f'XI.10.1 PExp {name} = 40*l*d')
for name, row in DOS['rewards']['credits_per_initial_participant'].items():
    check(row == [10 * lens[name]['l_coef'] * d for d in dval], f'XI.10.10 Cr {name} = 10*l*d')
check(lens['Lungo']['l_coef'] == lens['Lungo esteso']['l_coef'] == 3, 'XI.4.1 Lungo ed esteso stesso ℓ')
pm = DOS['rewards']['pexp_matrix']
check(min(min(r) for r in pm.values()) == 40 and max(max(r) for r in pm.values()) == 360 and 'intervallo ordinario da 40 a 360 PExp' in S07, 'XIII.5 intervallo 40-360 PExp')
ce = DOS['rewards']['ceiling_example']; check(10 * ce['l_coef'] * ce['d'] * ce['n'] == ce['expect'], 'XI.10.11 plafond 240 Cr')
le = DOS['rewards']['liquidation_example']; check((le['plafond'] * 100 * le['IC'] // 100) / 100 == le['expect_cr'], 'XI.10.13 liquidazione 180 Cr')
def IC(state, k=0, m=0):
    if state != 'Completato': return 0 if state == 'Fallito' else None
    return 100 if m == 0 else 50 + (50 * k) // m
check(IC('Fallito') == 0 and IC('Completato') == 100 and IC('Completato', 0, 3) == 50 and IC('Completato', 3, 3) == 100 and IC('Attivo') is None, 'XI.9.3 IC estremi')
okm = all(IC('Completato', k, m) <= IC('Completato', k + 1, m) for m in range(1, 13) for k in range(m))
check(okm and all(50 <= IC('Completato', k, m) <= 100 for m in range(1, 13) for k in range(m + 1)), 'XI.9.3 IC monotono e in [50,100]')
check(IC('Completato', 1, 3) == 66 and IC('Completato', 2, 3) == 83, 'XI.9.3 arrotondamento per difetto (k/m=1/3 -> 66)')
class Clock:
    def __init__(s, L, D):
        s.L = L; s.C0 = D; s.C = D; s.flags = [False] * 4; s.order = []; s.state = 'Attivo'; s.rollback_used = False; s._fire()
    def qs(s): return [s.L // 4, s.L // 2, 3 * s.L // 4, s.L]
    def _fire(s):
        for i, q in enumerate(s.qs()):
            if s.C >= q and not s.flags[i]: s.flags[i] = True; s.order.append(i + 1)
        if s.C >= s.L: s.state = 'Fallito'
    def inc(s, n): s.C = min(s.L, s.C + n); s._fire()
    def rollback(s):
        if s.rollback_used: return False
        s.C = max(s.C0, s.C - 4); s.rollback_used = True; return True
    def resume(s, D):
        if D >= s.L: s.state = 'FallimentoCampagna'; return
        s.C = s.C + (D - s.C0); s.C0 = D; s._fire()
c = Clock(16, 0); c.inc(3); c.inc(10)
check(c.order == [1, 2, 3] and c.C == 13, 'XI.5.4 salto di piu\' soglie in ordine crescente')
c.inc(100); check(c.C == 16 and c.state == 'Fallito' and c.order == [1, 2, 3, 4], 'XI.5.7 saturazione: C resta L, Fallito')
c = Clock(16, 9)
check(c.order == [1, 2], 'XI.3.1 apertura con C0=9 su L16 risolve Q1,Q2 subito')
ex = DOS['clock']['resume_example']; c = Clock(48, ex['C0']); c.C = ex['C']; c.resume(ex['D_now'])
check(c.C == ex['expect_C'] and c.C0 == ex['expect_C0'], 'XI.3.2 ripresa: C 9 -> 11, C0 6')
ex = DOS['clock']['magic_rollback']['example']; c = Clock(48, ex['C0']); c.C = ex['C']; c.rollback()
check(c.C == ex['expect'] and not c.rollback(), 'XI.5.14 arretramento parziale 7->5; secondo uso negato')
c = Clock(48, 2); c.C = 35; c.inc(1); fired_q3 = c.flags[2]; c.rollback(); flag_after = c.flags[2]
check(fired_q3 and c.C == 32 and flag_after, 'XIII.13.1 Medio C35->36 = Q3; arretramento a 32; flag Q3 resta')
c.inc(16); D = 2 + (2 if c.state == 'Fallito' else 0)
check(c.C == 48 and c.state == 'Fallito' and D == 4, 'XIII.13.1 C=48=L fallimento, D 2->4')
st = DOS['stall']['example']; tot = st['u'] + st['t']
check(tot // 600 == st['segments'] and tot % 600 == st['u_new'], 'XI.6.6 stallo 420+300 -> 1 segmento, u=120')
for th, f in zip(DOS['debt']['thresholds'], DOS['debt']['failures_to_reach_from_0']):
    check(th['D'] / 2 == f, f"XI.11.3 D={th['D']} raggiunto dopo {f} fallimenti")
# progressione
costs = DOS['progression']['grade_cost_table_cap_III']
cum = list(itertools.accumulate(costs))
check(cum[-1] == 20000 and len(costs) == 33, 'III tabella Gradi: 33 Gradi, cumulativo 20000')
cap3 = {m.group(1): int(m.group(3).replace('.', '')) for m in re.finditer(r'^([IVXL]+) \| ([\d.]+) \| ([\d.]+)$', S01, re.M)}
romans = ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX','XXI','XXII','XXIII','XXIV','XXV','XXVI','XXVII','XXVIII','XXIX','XXX','XXXI','XXXII','XXXIII']
check(all(cap3.get(romans[i]) == cum[i] for i in range(1, 33)), 'Tabella costi JSON = testo Cap. III')
for ms in DOS['progression']['milestones']:
    g = max(i for i in range(33) if cum[i] <= ms['pexp'])
    check(romans[g] == ms['grade'] and cum[g] == ms['spent'] and ms['pexp'] - cum[g] == ms['left'], f"XI.11.1 sessione {ms['session']}: {ms['grade']} {ms['spent']}/{ms['left']}")
check(ms['pexp'] / 55 and round(20000 / 55, 2) == DOS['progression']['per_session'], 'XI.11.1 20000/55 = 363,64')
pdist = DOS['progression']['prep_distribution']; dt = DOS['progression']['declared_totals']
for r in pdist:
    check(r['pexp_each'] == 40 * lens[r['length']]['l_coef'] * dval[['Bassa','Media','Alta'].index(r['difficulty'])], f"XI.11.2 {r['length']}/{r['difficulty']} premio")
check(sum(r['dossiers'] for r in pdist) == dt['dossiers'], 'XI.11.2 27 Dossier')
check(sum(r['dossiers'] * r['sessions_each'] for r in pdist) == dt['dossier_sessions'], 'XI.11.2 46 sessioni Dossier')
check(dt['dossier_sessions'] + DOS['progression']['sandbox_sessions'] == dt['sessions'], 'XI.11.2 46+9 = 55')
check(sum(r['dossiers'] * r['pexp_each'] for r in pdist) == dt['completion_pexp'] and 20000 - dt['completion_pexp'] == dt['remaining_pexp'], 'XI.11.2 3040 PExp, restano 16960')
check(all(r['sessions_each'] == {'Breve': 1, 'Medio': 2, 'Lungo': 5}[r['length']] for r in pdist), 'XI.11.2 sessioni coerenti con XI.4.1 (Medio usa il minimo 2)')
check(DOS['reputation']['range'] == [-5, 5] and DOS['reputation']['initial'] == 0, 'XI.13.1 Reputazione -5..+5, iniziale 0')
check(DOS['downtime']['training_access']['hours'] == 8 and '8 ore valide di addestramento' in S07, 'XI.12.5 otto ore di addestramento')
check(S07.count('\nXI.11 Progressione della campagna\n') <= 1 and S07.count('XI.11 Progressione della campagna') == 2, 'XI: il titolo XI.11 compare due volte (anche spezzato dentro XI.2.8)', 'NOTA editoriale')
check(S07.count('\nXI.11 Progressione della campagna\n') == 0, 'XI.11 non ha un titolo proprio isolato: e\' fuso a fine paragrafo XI.10.24 ed e\' spezzato in XI.2.8', 'ANOMALIA editoriale attesa')

# ------------------------------------------------------------------ Cap. XIII
sec('XIII Faglie')
fl = FAG['faglie']; dc = FAG['_meta']['declared_counts']
check(len(fl) == dc['faglie'] and sum(len(f['evt']) for f in fl) == dc['evt'], 'XIII.6.2 40 Faglie, 160 EVT')
check(Counter(f['band'] for f in fl) == Counter(dc['by_band']), 'XIII 20/10/10 per fascia')
ext = [(f['code'], e['q'], e['extension']) for f in fl for e in f['evt'] if e['extension']]
check(len(ext) == dc['extensions'] and sum(1 for f in fl if not any(e['extension'] for e in f['evt'])) == dc['no_extension'], 'XIII.14 15 estensioni / 25 Faglie senza')
check(all(sum(1 for e in f['evt'] if e['extension']) <= 1 for f in fl), 'XIII.7.1 un solo tipo E per Faglia')
decl = set()
for m in re.finditer(r'(?:FAG-)?([ND]\d\d) (E-\w+) a Q(\d)', S07): decl.add((m.group(1), int(m.group(3)), m.group(2)))
decl.add(('F20', 3, 'E-STN'))  # XIII.10: 'soltanto FAG-F20 possiede un'estensione speciale: E-STN a Q3'
check(decl == set(ext), 'Estensioni nel catalogo = elenchi introduttivi XIII.10-12', str(decl ^ set(ext)))
for f in fl:
    b = FAG['bands'][f['band']]
    for e in f['evt']:
        check(e['q'] == e['q_label_check'], f"{e['id']} etichetta Q")
        if e['malus_in_text'] is not None:
            check(e['malus_in_text'] == b['malus'][e['q'] - 1], f"{e['id']} malus testo = XIII.6.1")
        mnum = int(e['macro'][2:]) if e['macro'] else 0
        check(1 <= mnum <= 53, f"{e['id']} Macro in M-1..M-53 (XV.1.2)", str(e['macro']))
        check(bool(e['countermeasure']), f"{e['id']} contromisura presente")
    check([e['q'] for e in f['evt']] == [1, 2, 3, 4], f"{f['id']} quattro EVT Q1-Q4")
    for k in ('trigger', 'anchor', 'clue_a', 'clue_b', 'way_a', 'way_b', 'family'):
        check(bool(f.get(k)), f"{f['id']} campo {k}")
idmap = {}
for idt in FAG['identities']:
    for code in idt['faglie']: idmap.setdefault(code, []).append(idt['id'])
check(sorted(idmap) == sorted(f['code'] for f in fl) and all(len(v) == 1 for v in idmap.values()), 'XIII.3 8 identita\' x 5 = partizione delle 40 Faglie')
check(all(idmap[f['code']] == [f['family']] for f in fl), 'XIII.3 famiglia della scheda = associazione dell\'identita\'', str([(f['code'], f['family'], idmap.get(f['code'])) for f in fl if idmap.get(f['code']) != [f['family']]]))
for band, ref in (('Facile', [-1] * 4), ('Normale', [-1, -1, -2, -2]), ('Difficile', [-1, -2, -2, -3])):
    check(FAG['bands'][band]['malus'] == ref, f'XIII.6.1 malus {band}')
    check([FAG['bands'][band]['radii_m'][0] * i for i in (1, 2, 3, 4)] == FAG['bands'][band]['radii_m'], f'XIII.4.1 raggi {band} multipli di Q1')
for band, t in FAG['min_times_table_min'].items():
    w = FAG['bands'][band]['way_min']
    check(t == {'one_clue': 10, 'way': w, 'clue_plus_way': 10 + w, 'two_clues_seq_plus_way': 20 + w}, f'XIII.8.4 tempi minimi {band}')
# sorteggio: uniformita'
ks = [36 * (a - 1) + 6 * (b - 1) + (c - 1) for a in range(1, 7) for b in range(1, 7) for c in range(1, 7)]
check(sorted(ks) == list(range(216)), 'XIII.3.1 k biiettivo su 0..215')
check(len(set(Counter(1 + k % 8 for k in ks).values())) == 1, 'XIII.3.1 Entita\' uniforme (216/8)')
valid = [k for k in ks if k < 200]
for mod in (40, 20, 10):
    check(len(set(Counter(1 + k % mod for k in valid).values())) == 1, f'XIII.3.1 Faglia uniforme mod {mod} con scarto k>=200')
check(len(set(Counter(1 + k % 40 for k in ks).values())) > 1, 'XIII.3.1 senza scarto mod 40 NON sarebbe uniforme (giustifica lo scarto)')
# probabilita' 3d6 roll-under con Critico 3, Fumble 18, Equal riesce
def p_success(T):
    n = 0
    for d in itertools.product(range(1, 7), repeat=3):
        R = sum(d)
        if R == 3 or (R != 18 and R <= T): n += 1
    return n
for T, vals in FAG['probabilities_XIII_6_3'].items():
    if T in ('denominator', 'order'): continue
    T = int(T)
    check([p_success(T - m) for m in range(4)] == vals, f'XIII.6.3 probabilita\' Target {T}', str([p_success(T - m) for m in range(4)]))
check('Q3 1 8 m' not in S07 and 'Q3 3 6 m' not in S07, 'XIII.11/12 raggi Q3 scritti correttamente (18/36 m)', 'NOTA: refusi "Q3 1 8 m" e "Q3 3 6 m"')

# ------------------------------------------------------------------ Cap. XIV
sec('XIV Condizioni')
ids = [c['id'] for c in CON['conditions']]
check(ids == [f'COND-{i:03d}' for i in range(1, 35)], 'XIV.10.1 34 ID consecutivi COND-001..034')
canon = {m.group(1): m.group(2).strip() for m in re.finditer(r'^(COND-0\d\d) — ([^|]+) \| Natura:', S07, re.M)}
check(len(canon) == 34, 'XIV.10.1 34 righe nel testo')
check(all(canon.get(c['id']) == c['name'] for c in CON['conditions']), 'Nomi JSON = nomi canonici testo', str([(c['id'], c['name'], canon.get(c['id'])) for c in CON['conditions'] if canon.get(c['id']) != c['name']]))
nat = {m.group(1): m.group(2).strip() for m in re.finditer(r'^(COND-0\d\d) — [^|]+ \| Natura: ([^.]+)\.', S07, re.M)}
check(all(nat.get(c['id']) == c['nature'] for c in CON['conditions']), 'Natura JSON = testo')
fnt = re.findall(r'^(FNT-XIV-\d\d) — ', S07, re.M)
check(fnt == [f'FNT-XIV-{i:02d}' for i in range(1, 12)] and len(CON['fnt_xiv_sources']) == 11, 'XIV.10.2 11 fonti FNT-XIV')
for s in CON['fnt_xiv_sources']:
    check(s['cond'] in cmap, f"{s['id']} applica una COND definita")
    if s.get('duration_s') and cmap[s['cond']].get('acute'):
        mx = CON['acute_refractory_rule']['max_duration_s'].get(s['cond'], 18)
        check(s['duration_s'] <= mx, f"{s['id']} durata <= massimo acuto")
check(len(CON['interaction_rules']) == CON['_meta']['counts']['interaction_rules'], 'conteggio regole di interazione')
check(len(CON['removal_actions']) == CON['_meta']['counts']['removal_actions'], 'conteggio azioni di rimozione')
# riferimenti COND in tutti i file
allrefs = set()
for n, t in ALLTXT.items(): allrefs |= set(re.findall(r'COND-(\d{3})', t))
check(all(f'COND-{r}' in cmap for r in allrefs), 'Ogni COND-xxx citato in qualunque file e\' definito in XIV', str(sorted(r for r in allrefs if f'COND-{r}' not in cmap)))
alias_ok = {'COND-026': {'Sonno', 'Sonno imposto', 'Addormentato'}, 'COND-001': {'Incosciente'}, 'COND-003': {'Stabilizzato'}, 'COND-004': {'Morte'}}
bad = []
for n, t in ALLTXT.items():
    for m in re.finditer(r'(COND-0\d\d) — ([A-ZÀ-Ú][a-zà-ù]+)', t):
        cid, w1 = m.group(1), m.group(2)
        first = cmap[cid]['name'].split()[0]
        if w1 != first and w1 not in alias_ok.get(cid, set()) and w1 not in ('Sospende', 'Grado'):
            bad.append((n[12:30], cid, w1))
    for m in re.finditer(r'([A-ZÀ-Ú][a-zà-ù]+(?: [a-zà-ù]+)?) — (COND-0\d\d)', t):
        w, cid = m.group(1), m.group(2)
        if w.split()[0] not in cmap[cid]['name'] and w.split()[0] not in alias_ok.get(cid, set()) | set(cmap[cid].get('aliases', [])):
            bad.append((n[12:30], cid, w))
check(not bad, 'Coppie "COND-xxx — Nome" coerenti in tutti i file', str(bad[:8]))
terms = {'Prono': 'COND-006', 'Stordimento': 'COND-019', 'Paura': 'COND-020', 'Frenesia': 'COND-027', 'Vincolat': 'COND-033', 'Emorragia': 'COND-018',
         'Avvelen': 'COND-021', 'Incoscien': 'COND-001', 'Instabil': 'COND-002', 'Stabilizzat': 'COND-003', 'Sovraccarico': 'COND-007|022', 'Addormentat': 'COND-026',
         'Sonno imposto': 'COND-026', 'Malessere': 'COND-017', 'Asfissia': 'COND-009|010', 'Trattenut': 'COND-005', 'Accecat': 'COND-023', 'Assordat': 'COND-025',
         'Sorpres': 'NON-COND', 'Svantaggio': 'NON-COND', 'Spintone': 'NON-COND', 'Congelament': 'COND-031'}
for t_ in terms:
    hits = len(re.findall(t_, S02, re.I)) + len(re.findall(t_, S03, re.I))
    tgt = terms[t_]
    ok = tgt == 'NON-COND' and (t_[:6] in json.dumps(CON['aliases_and_non_conditions'], ensure_ascii=False)) or all(x if x.startswith('COND') else 'COND-' + x in cmap for x in tgt.split('|'))
    check(ok, f'Termine "{t_}" (sez. 02+03: {hits} occorrenze) mappato su {tgt}')
for w_ in ('Cecit', 'Terrore', 'Panico', 'Nausea', 'Ammaliat', 'Confus', 'Rallentat', 'Indebolit'):
    hits02 = re.findall(r'\b' + w_ + r'\w*', S02); hits03 = [h for h in re.findall(r'\b' + w_ + r'\w*', S03)]
    check(not hits02 and not hits03, f'Nessuno stato non definito "{w_}*" con iniziale maiuscola nelle sez. 02/03', str(hits02[:3] + hits03[:3]))
# Corruzione: XIV.7.1 = II.6.1
ii6 = [(int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6)))
       for m in re.finditer(r'PC (\d+)–(\d+) [IV]+ \w+ \| ΔT -(\d) \| ΔPS -(\d) \| ΔPM -?(\d) \| ΔAP -?(\d)', S01)]
js = [(b['pc_min'], b['pc_max'], -b['target'], -b['max_ps'], -b['max_pm'], -b['max_ap']) for b in CON['corruption']['bands'][1:]]
check(ii6 == js, 'XIV.7.1 fasce Corruzione = II.6.1', str(ii6))
xiv = [(int(m.group(1)), int(m.group(2)), int(m.group(3))) for m in re.finditer(r'PC (\d+)–(\d+) — [IV]+ \w+ \| Target interessati −(\d)', S07)]
check(xiv == [(a, b, t) for a, b, t, *_ in js], 'XIV.7.1 testo fasce coerente')
bands = CON['corruption']['bands']
check(bands[0]['pc_min'] == 0 and all(bands[i + 1]['pc_min'] == bands[i]['pc_max'] + 1 for i in range(4)) and bands[-1]['pc_max'] == 15, 'Fasce PC coprono 0..15 senza buchi')
check(all(bands[i + 1]['target'] <= bands[i]['target'] for i in range(4)), 'Fasce PC monotone')
check('fino a un massimo di 3 PC per singola esposizione' in S07 and 'massimo 3 per esposizione' in S01, 'Fumble Corruzione +1 max 3 (II.6.3 = XIV.7.1)')
check('massimo di 3 PS per evento' in S07 and 'fino a un massimo di 3 PS per evento' in S01, 'PC eccedenti -> max 3 PS (II.6.4 = XIV.7.1)')
# Stress, Paura, durate XIV vs VI
check([p['ps_on_fail'] for p in CON['stress']['profiles']] == [1, 2, 3] and 'STR-PS-03 | PS su fallimento: 3' in S02, 'STR-PS 1/2/3 (XIV.8.2 = VI.9.6)')
check('fino a 4 per evento' in S02 and '4 PS per singolo evento' in S07, 'Fumble Stress max 4 (VI = XIV)')
ext = FAG['extensions']
check(ext['E-PS3']['fail'] == '-3 PS' and ext['E-PS3']['fumble'] == '-4 PS' and ext['E-COR']['fumble'] == '+2 PC', 'E-PS3/E-COR coerenti con STR-PS-03 e COR-ENV-01 + regola Fumble')
check(cmap['COND-020']['duration']['max_s'] == 60 and 'Durata ordinaria: massimo 1 minuto' in S02, 'Paura 1 min (XIV = VI.9.4)')
check(cmap['COND-021']['reference_poison']['pulse']['count'] == 5 and 'fino a cinque pulsazioni' in S02, 'VEN-ORD-01 5 pulsazioni (XIV = VI.9.5)')
check(cmap['COND-002']['counter']['start'] == 3 and 'contatore iniziale 3' in S02, 'Instabilita\' 3 (XIV = VI.11.1)')
check('2 AP / 12 secondi' in SCR and '12 secondi fuori combattimento' in S07, 'Stabilizzazione 2 AP/12 s (Schermo = XIV.9.1)')
check('12 s' in re.search(r'Stabilizzazione d’emergenza \|[^\n]+', S02).group(0), 'VI.11.4 indica la durata fuori scontro (12 s) come XIV.9.1 e Schermo', 'NOTA: VI.11.4 dice solo "AP: 2, proprio turno"')
check(cmap['COND-007']['trigger'].startswith('Cap < Load') and 'C = floor((STR × TAG) / 4) + 15 kg' in S07, 'COND-007 formula capacita\' di carico presente')
check(set(CON['acute_refractory_rule']['applies_to']) == {c['id'] for c in CON['conditions'] if c.get('acute')}, 'XIV.2.4 elenco acuti = flag acute')
rec = re.search(r'COND-034 — Corruzione[^\n]+', S07).group(0)
check('attassia' in rec and 'Pietrificazione indica' in rec, 'XIV.10.1 alias dichiarati nella riga COND-034 (posizione editoriale anomala)', 'NOTA')

# ------------------------------------------------------------------ Schermo e Appendici
sec('Schermo della Guida e Appendici operative vs capitoli')
check('Q1/Q2/Q3/Q4 a 25/50/75/100%' in SCR, 'Schermo soglie 25/50/75/100')
check('+1 C' in SCR and '+2 C' in SCR and '600 secondi' in SCR, 'Schermo trigger +1/+2/600 s = XI.6.1')
check('40 x ℓ x d' in SCR, 'Schermo premio 40×ℓ×d = XI.10.1')
check('+2 D una sola volta' in SCR and 'C0 = D e C = C0' in SCR and 'D < L' in SCR, 'Schermo apertura/fallimento = XI.3/XI.9')
check('Prono COND-006: -1 attacchi fisici propri; contro il soggetto +1 mischia' in SCR and cmap['COND-006']['effects']['attackers_mod'] == {'melee': 1, 'ranged': -1}, 'Schermo Prono = XIV.4.1')
check('Stordimento COND-019: -2 Target azioni' in SCR, 'Schermo Stordimento -2 = XIV.5.1')
check('Paura COND-020: -2 alle azioni volontarie contro la fonte' in SCR, 'Schermo Paura = XIV.5.2')
check('Incosciente e Instabile a 3' in SCR and 'Stabile colpito: avvia 3 e sottrai 1, resta 2' in SCR, 'Schermo Zero PF = XIV.8.1')
check('Distanza = max(dx,dy) + floor(min(dx,dy)/2)' in SCR and 'Distanza = max(dx, dy) + floor(min(dx, dy) / 2)' in S07, 'Schermo distanza = XV.5.3')
# distanza = costo minimo con diagonali 1,2,1,2
def path_cost(dx, dy):
    dg = min(dx, dy); return (dg + dg // 2) + (max(dx, dy) - dg)
check(all(path_cost(x, y) == max(x, y) + min(x, y) // 2 for x in range(15) for y in range(15)), 'XV.5.2-3 distanza = costo con diagonali 1,2,1,2')
check('Copertura 25/50/75%: -1/-2/-3' in SCR and 'Porzione coperta: 25% | Target: −1' in S02, 'Schermo copertura = VI.8')
check('oltre R fino a M:' in SCR and 'oltre R e fino a M incluso si applica −2' in S02, 'Schermo gittata = VI.5.2')
check('floor(lordo personale/2)' in SCR and 'floor(lordo personale / 2)' in S02, 'Schermo assorbimento = VI.6')
check('Massimo tre azioni offensive' in SCR and 'Quota usata su 3' in APP, 'Schermo/Appendici quota offensiva 3 = VI.2 / glossario')
for a in re.findall(r'\bA(\d\d)\b', SCR):
    check(re.search(rf'^A{a} ', APP, re.M) is not None, f'Schermo cita A{a}: presente nelle Appendici operative')
heads = set()
for t in (S01, S02, S03, ALLTXT['3D6_ABYSSIS_Sezione_04_Capitolo_VIII.txt'], ALLTXT['3D6_ABYSSIS_Sezione_05_Capitolo_IX.txt'], S06, S07):
    heads |= set(re.findall(r'^([IVX]+(?:\.\d+)+)\s', t, re.M)); heads |= set(re.findall(r'^Capitolo ([IVX]+) ', t, re.M))
def ref_exists(r):
    r = r.strip()
    if re.fullmatch(r'[IVX]+', r): return r in heads
    return r in heads
bad_refs = []
for blk in re.findall(r'\[([^\]]+)\]', SCR):
    for part in blk.split(';'):
        part = part.strip()
        if re.fullmatch(r'A\d\d(-A\d\d)?', part): continue
        m = re.fullmatch(r'([IVX]+)(?:\.([\d.]+))?(?:-([\d.]+))?', part)
        if not m: bad_refs.append(part); continue
        ch, a, b = m.groups()
        if a is None: ok = ch in heads
        else:
            first = f'{ch}.{a}'; ok = first in heads
            if b: ok &= (f"{ch}.{a.rsplit('.',1)[0]}.{b}" if '.' in a and '.' not in b else f'{ch}.{b}') in heads
        if not ok: bad_refs.append(part)
check(not bad_refs, 'Schermo: ogni rinvio [..] punta a un paragrafo esistente', str(bad_refs))
scr3 = SCR[SCR.find('3 Scenario'):]
check('XI.8-10' not in scr3, 'Schermo: rinvii completamento/premi puntano a XI.9-10', 'NOTA: lo Schermo usa XI.8-10 (XI.8 = investigazione)')
for line in re.findall(r'^(?:[IVX]+\.\d[^\n]*|A\d\d [^\n]+)$', APP, re.M)[:0]: pass
app_refs = re.findall(r'^((?:[IVX]+(?:\.[\d–]+)*(?:; )?)+)$', APP, re.M)
miss = []
for line in app_refs:
    for part in line.split(';'):
        part = part.strip().replace('–', '-')
        m = re.fullmatch(r'([IVX]+)(?:\.([\d.]+))?(?:-([\d.]+))?', part)
        if not m: continue
        ch, a, b = m.groups()
        if a and f'{ch}.{a}' not in heads: miss.append(part)
check(not miss, 'Appendici: rinvii di testata a paragrafi esistenti', str(sorted(set(miss))[:10]))
check('C0 = D' in APP and 'D < L' in APP and 'D +2 registrato una volta' in APP, 'Appendici A21/A22 = XI.3/XI.9')
check('APP-K-024' not in S06 or 'APP-K-024' in APP, 'X.8.9: il modello APP-K-024 citato esiste nelle Appendici', 'ANOMALIA: le Appendici usano A01-A32 (A16/A17)')
check(len(set(re.findall(r'^(A\d\d) ', APP, re.M))) == 32, 'Appendici operative: 32 moduli A01-A32')
check(S07.count('ENIGMI, MINIGIOCHI E PROVE DI LOGICA') == 1, '"Tecniche della guida": titolo ENIGMI duplicato', f"{S07.count('ENIGMI, MINIGIOCHI E PROVE DI LOGICA')} occorrenze")
check('Chi fa il punteggio più alto vince' not in S07, '"Tecniche della guida": meccanica roll-high incompatibile col roll-under del Cap. I', 'INCOERENZA attesa')

sec('Sheet schema')
pc = SHE['entities']['PlayerCharacter']
check(pc['pillars']['order'] == ['STR', 'COO', 'TAG', 'VIT', 'FAT', 'INT', 'EGO', 'CAR', 'COG'] and 'STR / COO / TAG / VIT / FAT / INT / EGO / CAR / COG' in S07, 'XV.4.1 ordine canonico Pilastri')
for k in ('Iniziativa', 'Movimento gratuito', 'Velocità sostenuta', 'Visione', 'PP', 'SPELL', 'capacità di Carico'):
    check(k in S07[S07.find('XV.4.1 Scheda'):S07.find('XV.4.2')], f'XV.4.1 campo derivato "{k}" nel testo')
check(set(pc['derived']) == {'initiative', 'free_move_m_per_round', 'sustained_speed_kmh', 'vision', 'PP', 'SPELL', 'carry_capacity_kg'}, 'schema: 7 parametri derivati')
check(len(SHE['entities']) == SHE['_meta']['counts']['entities'], 'schema: conteggio entita\'')
ci = set(SHE['entities']['ConditionInstance']) ; check({'cond_id', 'source_instance_id', 'persistence', 'responses', 'closure'} <= ci, 'schema ConditionInstance copre XIV.10.3')

print(f"\nRIEPILOGO: {RES['pass']} superate, {RES['fail']} fallite")
if FAILS:
    print('Fallite:')
    for s, l, d in FAILS: print(f'  [{s}] {l} {d}')
