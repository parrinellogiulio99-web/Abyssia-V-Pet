#!/usr/bin/env python3
"""Estrae i dati del Cap. IX (PWR, Definizioni GDR, incontri) e del Cap. XII (Bestiario)
dal testo LB1 e scrive i JSON in data/. Stdlib only. Uso: python3 -I build_data.py"""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap09-12_pwr_bestiario')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import json, re, os, sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
SP = FONTI
TXT = os.path.join(SP, 'txtA')
F9 = os.path.join(TXT, '3D6_ABYSSIS_Sezione_05_Capitolo_IX.txt')
F12 = os.path.join(TXT, '3D6_ABYSSIS_Sezione_07_Capitoli_XI_XV.txt')
F1 = os.path.join(TXT, '3D6_ABYSSIS_Sezione_01_Capitoli_I_IV.txt')
F6 = os.path.join(TXT, '3D6_ABYSSIS_Sezione_02_Capitoli_V_VI.txt')
OUT = DATA_DIR
os.makedirs(OUT, exist_ok=True)

def lines(path):
    with open(path, encoding='utf-8') as f:
        return [l.rstrip('\n') for l in f]

L9 = lines(F9); L12 = lines(F12); L1 = lines(F1); L6 = lines(F6)

def num(s):
    """'10,5' -> 10.5 ; '3.840' (migliaia) gestito a parte"""
    s = s.strip().replace(',', '.')
    v = float(s)
    return int(v) if v == int(v) else v

def dump(name, obj):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    print('scritto', name)

# ---------------------------------------------------------------- pwr_rules
def tab_after(L, start, end, pat):
    return [l for l in L[start:end] if re.match(pat, l)]

pil_tab = []
for l in L9[216:247]:
    m = re.match(r'^(\d+) \| (\d+) \| (\d+)$', l)
    if m: pil_tab.append({'value': int(m[1]), 'pwr_pillar': int(m[2]), 'pwr_macro_owned': int(m[3])})
conc_tab = []
for l in L9[425:450]:
    m = re.match(r'^(\d+) \| (\d+)$', l)
    if m: conc_tab.append({'macro_value_reached': int(m[1]), 'reference_value': int(m[2])})
matrix = []
for l in L9[305:335]:
    m = re.match(r'^(.+?) \| (.+)$', l)
    if m and not l.startswith('Campi'):
        matrix.append({'element': m[1], 'pwr': m[2]})
bands = []
for l in L9[695:725]:
    m = re.match(r'^(I|II|III|IV|V|VI|VII|VIII) \| (.+)$', l)
    if m:
        nums = [int(x) for x in re.findall(r'\d+', m[2])]
        lo = nums[0]; hi = nums[1] if len(nums) > 1 else None
        if m[1] == 'VIII': lo, hi = nums[0], None
        bands.append({'band': m[1], 'min_incl': lo, 'max_excl': hi, 'text': m[2]})
# BO-01..25 (IX.6.1) e array di III.2.2
bo_ix = []
for l in L9[729:785]:
    m = re.match(r'^(BO-\d\d) — (.+?) \| Architettura (\S+) \| Pilastri (\d+) PWR \| Macro (\d+) PWR \| Subtotale intrinseco (\d+) PWR$', l)
    if m: bo_ix.append({'id': m[1], 'name': m[2], 'architecture': m[3], 'pwr_pillars': int(m[4]), 'pwr_macro': int(m[5]), 'subtotal': int(m[6])})
bo_src = {}
cur = None
for i, l in enumerate(L1[1605:2073], start=1606):
    m = re.match(r'^(BO-\d\d) (.+)$', l)
    if m and len(l) < 60: cur = m[1]; bo_src[cur] = {'name': m[2], 'line': i}; continue
    if cur and l.startswith('Pilastri:'):
        bo_src[cur]['pillars'] = [int(x) for x in re.findall(r'\d+', l)]
    if cur and l.startswith('Professionali:'):
        bo_src[cur]['macro_prof'] = {a: int(b) for a, b in re.findall(r'(M-[A-Z0-9]+)=(\d+)', l)}
    if cur and l.startswith('Fonti:'):
        bo_src[cur]['macro_sources'] = {a: int(b) for a, b in re.findall(r'(M-[A-Z0-9]+)=(\d+)', l)}
for b in bo_ix:
    s = bo_src.get(b['id'], {})
    b['src_III_2_2'] = {'pillars': s.get('pillars'), 'macro_prof': s.get('macro_prof'), 'macro_sources': s.get('macro_sources'), 'line_sez01': s.get('line')}
# PNG neutri VI.16.7
png = []
for i, l in enumerate(L6):
    m = re.match(r'^(PNG-N\d\d) \| (.+?) \| Natura .*?\| Pilastri ([\d/]+) \| PF (\d+), PS (\d+), PM (\d+) \| AP (\d+) \| Iniziativa (\d+) \| Movimento (\d+) m per round \| Vs (\d+) km/h \| Visione (\d+) m \| PP (\d+) \| SPELL (\d+)', l)
    if m:
        png.append({'id': m[1], 'name': m[2], 'pillars': [int(x) for x in m[3].split('/')],
                    'params': dict(zip(['PF','PS','PM','AP','Ini','Mov','Vs','Visione','PP','SPELL'], [int(m[k]) for k in range(4, 14)])), 'line_sez02': i + 1})
    m = re.match(r'^PWR (PNG-N\d\d) \| Pilastri (\d+); Macro (\d+); sviluppi personali (\d+) \| Intrinseco I (\d+) \| Dotazione E (\d+) \| Totale di riferimento (\d+) \| Quote I/E ([\d,]+)% / ([\d,]+)%', l)
    if m:
        for p in png:
            if p['id'] == m[1]:
                p['pwr'] = {'pillars': int(m[2]), 'macro': int(m[3]), 'dev': int(m[4]), 'I': int(m[5]), 'E': int(m[6]), 'total': int(m[7]), 'quota_I_pct': num(m[8]), 'quota_E_pct': num(m[9])}
png12 = []
for l in L12[1835:1857]:
    m = re.match(r'^(PNG-N\d\d) — (.+?) \| Scheda completa VI\.16\.7 \| PWR di riferimento (\d+)\.$', l)
    if m: png12.append({'id': m[1], 'name': m[2], 'pwr_ref': int(m[3])})

pwr_rules = {
 '_meta': {'source': 'LB1 Sez.05 Cap. IX (IX.1-IX.9, IX.13) + XII.6.4; righe 1-2279', 'counts': {'pillar_table_rows': len(pil_tab), 'concession_rows': len(conc_tab), 'matrix_rows': len(matrix), 'bands': len(bands), 'bo_configs': len(bo_ix), 'png_neutral': len(png)},
           'notes': 'Valori tabellari trascritti dal testo; formule in forma machine-readable. pillar_order_IX = ordine di elencazione IX.3.2; pillar_order_creatures = ordine canonico dichiarato in XII.3.2 per le schede.'},
 'readings': ['strutturale', 'operativa', 'potenziale_disponibile'],
 'pillars': ['STR', 'COO', 'TAG', 'VIT', 'FAT', 'INT', 'EGO', 'CAR', 'COG'],
 'pillar_listing_order_IX_3_2': ['STR', 'COO', 'TAG', 'VIT', 'INT', 'COG', 'EGO', 'CAR', 'FAT'],
 'pillar_order_creatures': ['STR', 'COO', 'TAG', 'VIT', 'FAT', 'INT', 'EGO', 'CAR', 'COG'],
 'intrinsic': {
   'formula': 'I = PWR_pilastri + PWR_macro + PWR_sviluppi',
   'pillar_contribution': {'threshold': 7, 'coeff': 3, 'rule': 'v<7 -> 0 ; v>=7 -> 3*v', 'ref': 'IX.3.2'},
   'macro_contribution': {'threshold': 7, 'coeff': 1, 'requires_owned': True, 'rule': 'non posseduta o v<7 -> 0 ; altrimenti v (mezzi punti conservati)', 'ref': 'IX.3.2'},
   'ordinary_cap': 18, 'max_pillars_total': 486,
   'table_IX_3_2': pil_tab,
   'precision': {'unit': 0.5, 'rule': 'interi e mezzi punti; frazioni diverse da 0,5 -> floor al multiplo di 0,5 inferiore; nessun arrotondamento intermedio dei parametri di gioco', 'ref': 'IX.3.2'},
   'resources_already_included': ['PF', 'PM', 'AP', 'PS'],
   'contribution_matrix_IX_3_3': matrix,
   'grade_weight': 5, 'main_line_I_V': 25, 'local_line_I_VIII': 40,
   'direct_resource_increase_per_point': 1,
   'reserve_concessions': {'ids': ['R', 'G', 'T', 'S', 'H', 'CR'], 'direct_pwr': 0, 'R_G_nominal_reference': 5},
   'erudition': {'strutturale': 'capacita_acquisita*5', 'operativa': 'usi_correnti*5 (0 se nessuna destinazione utilizzabile)', 'ref': 'IX.3.7'},
   'extraordinary_macro_increment': {'formula': 'ref(v) = v + max(0, v-10)', 'table': conc_tab, 'note': 'tariffa di pianificazione, NON sommata al PWR', 'ref': 'IX.3.10'}
 },
 'equipment': {
   'base': 'PWR_base = soglia numerica del Gate d impiego (piu soglie simultanee -> la maggiore; modalita alternative -> Gate della modalita selezionata; nessun Gate -> PWR base dedicato del profilo, altrimenti ND)',
   'own_value': 'PWR_oggetto = PWR_base + sum(proprieta_aggiuntive)', 'standard_property': 5, 'max_properties': 5,
   'example': {'gate': 18, 'properties': 5, 'pwr': 43},
   'accessory_slots': {'anelli': 3, 'collane': 2, 'bracciali': 2},
   'armor_set_pieces': 8, 'ref': 'IX.4'
 },
 'total': {'formula': 'PWR = I + E', 'quota_I': 'I/PWR*100', 'quota_E': 'E/PWR*100',
           'cases': [{'I': '>0', 'E': '>0', 'total': 'I+E', 'qI': 'formula', 'qE': 'formula'},
                     {'I': '>0', 'E': 0, 'total': 'I', 'qI': 100, 'qE': 0},
                     {'I': 0, 'E': '>0', 'total': 'E', 'qI': 0, 'qE': 100},
                     {'I': 0, 'E': 0, 'total': 0, 'qI': 'NA', 'qE': 'NA'},
                     {'I': 'ND?', 'E': 'ND?', 'total': 'subtotale+ND', 'qI': 'ND', 'qE': 'ND'}],
           'display': 'quota_I arrotondata al centesimo; quota_E = 100 - quota_I visualizzata; piu decimali se una quota positiva si azzera', 'ref': 'IX.5'},
 'bands_IX_5_5': bands,
 'creature_native_XII_6_4': {
   'I': 'I = noto(pilastri+macro+incrementi diretti PF/AP) + offesa + PA_nativa + facolta_distinte',
   'offense': '4 * E[netto vs PA 1, con PEN e limite di assorbimento per esito] / AP_attacco',
   'native_pa': '4 * PA', 'ammo': 'munizioni organiche iniziali coprono 3 impieghi (s=1 richiede >=3 impieghi)',
   'faculty_s': 's = min(1, floor(PM_correnti / costo_PM) / 3); passiva disponibile s=1; s=0 se AP massimi/organo/bersaglio/quorum impediscono',
   'one_shot': 'coefficiente ridotto nel record (2/3), 0 dopo impiego',
   'alternatives': 'stessa funzione: solo il valore maggiore',
   'rounding': 'ogni contributo floor al multiplo di 0,5 prima della somma', 'E': 'E = 0 salvo dotazione assegnata'},
 'examples': {
   'IX_6_2_synthetic': {'pillars': [7]*9, 'macros': [7]*12, 'I': 273, 'E': 0, 'total': 273, 'band': 'V'},
   'IX_6_2_npc': {'id_cited': 'PNG-N01', 'name_cited': 'Custode', 'I': 293, 'E': 20, 'items': {'WM-01': 9, 'ARM-001': 10, 'taccuino': 1}, 'total': 313, 'band': 'V', 'quota_I': 93.61, 'quota_E': 6.39},
   'IX_6_3_damage': {'1D6_PEN0_PA1_nets': [1, 1, 2, 3, 4, 5], 'mean': '8/3', '1D6_PEN1_PA1_mean': 3.5},
   'IX_6_4_bonus_AP': {'I_before': 273, 'I_after': 274},
   'IX_6_6_partial': {'known': 47, 'status': '47 + ND, nessuna fascia'},
   'IX_6_7_spells': [{'id': 'INC-UNI-DAR-01', 'gross': '2', 'AP': 1, 'PM': 2, 'pool_AP': 2, 'pool_PM': 9, 'casts_fundable': 4, 'net_vs_PA1': 1},
                     {'id': 'INC-UNI-DAR-05', 'gross': '2D4', 'AP': 2, 'PM': 6, 'pool_AP': 9, 'pool_PM': 15, 'casts_fundable': 2, 'mean_net_vs_PA1': 4},
                     {'id': 'INC-UNI-DAR-05', 'gross': '2D4', 'AP': 2, 'PM': 6, 'pool_AP': 15, 'pool_PM': 25, 'casts_fundable': 4},
                     {'id': 'Ricucitura V', 'PM_pool': 15, 'PM_cost': 7, 'casts_fundable': 2}],
   'IX_6_8_controlled': {'controller_AP': 2, 'presence_residual': 2, 'after_1AP_action': [1, 1]}
 },
 'bo_configurations_IX_6_1': bo_ix,
 'png_neutral_VI_16_7': png,
 'png_neutral_XII_14_2': png12
}
dump('pwr_rules.json', pwr_rules)

# ---------------------------------------------------------------- definitions_gdr
defs = []; composite = []; domain = None
dom_map = {'Combattimento': 'combattimento', 'Indagine': 'indagine', 'Relazione': 'relazione', 'Tecnica': 'tecnica', 'Spedizione': 'spedizione'}
for i, l in enumerate(L9[1170:1320], start=1171):
    if l in dom_map: domain = dom_map[l]; continue
    m = re.match(r'^(.+?) — (.+?)\. (.+?) \| Vantaggio: (.+?) \| Limiti: (.+?) \| Sinergie/contrasto: (.+)$', l)
    if m and domain:
        names = [x.strip() for x in m[1].split('/')]
        defs.append({'id': f'GDR-{domain[:3].upper()}-{sum(1 for d in defs if d["domain"]==domain)+1:02d}', 'domain': domain, 'name': names[0], 'synonyms': names[1:],
                     'function': m[2], 'description': m[3], 'advantage': m[4], 'limits': m[5], 'synergies': m[6], 'line': i})
for i, l in enumerate(L9[1320:1381], start=1321):
    m = re.match(r'^(.+?) \| (.+?) \| (.+)$', l)
    if m and not l.startswith('Campi'):
        composite.append({'name': m[1], 'mapping': m[2], 'registration': m[3], 'line': i})
assign_tab = []
for l in L9[1030:1046]:
    m = re.match(r'^(.+?) \| (.+)$', l)
    if m and not l.startswith('Campi'): assign_tab.append({'recognized_functions': m[1], 'assignment': m[2]})
from collections import Counter
dc = Counter(d['domain'] for d in defs)
definitions = {
 '_meta': {'source': 'LB1 Cap. IX.10 (righe 995-1401), IX.10.10 catalogo', 'count': len(defs), 'per_domain': dict(dc), 'composite_count': len(composite),
           'notes': 'Il manuale non dichiara un conteggio numerico delle voci. ID GDR-xxx-nn sono assegnati da questo estrattore (non originali). Ortografia originale conservata (es. "Negozziatore").'},
 'max_definitions_per_profile': 2,
 'positions': ['primaria', 'secondaria', 'coprimaria'],
 'availability_states': ['Disponibile', 'Condizionata', 'Sospesa', 'Nessun ruolo operativo', 'vocazione(non effettiva)'],
 'depth_dimensions': ['Efficacia', 'Affidabilita', 'Sostenibilita', 'Alternative e limiti'],
 'qualifiers': ['metodo', 'portata', 'cadenza', 'copertura', 'risorse/supporti/preparazioni'],
 'coverage_qualifiers': ['Specialista', 'Generalista'],
 'assignment_table_IX_10_2': assign_tab,
 'sheet_format': 'ID | Definizione 1 | Definizione 2 | Ambiti | Qualificatori | Stato',
 'definitions': defs,
 'composite_profiles': composite
}
dump('definitions_gdr.json', definitions)

# ---------------------------------------------------------------- encounter_rules
grades = []
for l in L9[1447:1491]:
    m = re.match(r'^(\d\d) \| Definizione: (.+?) \| Intervallo di ρ: (.+?) \| Rapporto nominale: ([\d,]+)$', l)
    if m:
        bounds = [num(x) for x in re.findall(r'\d+,\d+|\d+', m[3])]
        g = int(m[1])
        lo = bounds[0] if g > 1 else 0
        hi = bounds[-1] if g < 16 else None
        if g == 1: lo, hi = 0, bounds[-1]
        if g == 16: lo, hi = bounds[0], None
        grades.append({'grade': g, 'name': m[2], 'rho_min_incl': lo, 'rho_max_excl': hi, 'rho_nominal': num(m[4])})
grades12 = []
for l in L12[1390:1422]:
    m = re.match(r'^(\d\d) — (.+?) \| (.+?) \| Rapporto nominale ([\d,]+) \| T nominale = ([\d,]+) × G\.$', l)
    if m: grades12.append({'grade': int(m[1]), 'name': m[2], 'interval': m[3], 'rho_nominal': num(m[4]), 'T_coeff': num(m[5])})
budget_q = []
for l in L9[1521:1563]:
    m = re.match(r'^(\d\d) \| 2 PG: ([\d,]+) Q \| 3 PG: ([\d,]+) Q \| 4 PG: ([\d,]+) Q \| 5 PG: ([\d,]+) Q \| 6 PG: ([\d,]+) Q$', l)
    if m: budget_q.append({'grade': int(m[1]), 'mult_Q': {str(n): num(m[n]) for n in range(2, 7)}})
budget_50 = []
for l in L9[1567:1603]:
    m = re.match(r'^Grado (\d\d) \| 2 PG: (\d+) PWR \| 3 PG: (\d+) PWR \| 4 PG: (\d+) PWR \| 5 PG: (\d+) PWR \| 6 PG: (\d+) PWR$', l)
    if m: budget_50.append({'grade': int(m[1]), 'T': {str(n): int(m[n]) for n in range(2, 7)}})
dmg = []
for l in L12[1593:1627]:
    m = re.match(r'^Lordo (\S+) \| PEN (\d) \| (\d) AP \| Netto medio a PA 0: ([\d,]+) \| PA 1: ([\d,]+) \| PA 2: ([\d,]+) \| PA 3: ([\d,]+)\.$', l)
    if m: dmg.append({'gross': m[1], 'PEN': int(m[2]), 'AP': int(m[3]), 'mean_net': [num(m[k]) for k in range(4, 8)]})
hit = []
for l in L12[1627:1640]:
    m = re.match(r'^Target Attacco (\d+) \| Difesa 9: ([\d,]+)% \| Difesa 11: ([\d,]+)% \| Difesa 14: ([\d,]+)% \| Difesa 18: ([\d,]+)%\.$', l)
    if m: hit.append({'attack_target': int(m[1]), 'pct': {'9': num(m[2]), '11': num(m[3]), '14': num(m[4]), '18': num(m[5])}})
enc = {
 '_meta': {'source': 'LB1 IX.11 (righe 1403-1883), XII.4-XII.8 (Sez.07 righe 1381-1640)', 'counts': {'grades': len(grades), 'grades_XII': len(grades12), 'budget_rows': len(budget_q), 'budget_Q50_rows': len(budget_50), 'damage_rows': len(dmg), 'hit_rows': len(hit)},
           'notes': 'rho_min_incl / rho_max_excl: la soglia esatta appartiene al Grado che inizia da essa. Grado 16 senza massimo; oltre 1,75 si annota "oltre il campo nominale".'},
 'quantities': {'G': 'potenza operativa pertinente lato PG = n*Q + A', 'T': 'potenza operativa pertinente opposizione', 'rho': 'T/G (G>0), non arrotondato', 'Q': 'media PWR operativo pertinente dei soli PG', 'A': 'alleati autonomi + fonti comuni residue non gia conteggiate', 'n_range': [2, 6]},
 'special_cases': [{'cond': 'G>0,T>0 completi', 'rho': 'T/G', 'grade': 'da tabella'},
                   {'cond': 'G>0,T=0 opposizione quantificabile', 'rho': 0, 'grade': 1},
                   {'cond': 'G=0', 'rho': 'non definito', 'grade': None},
                   {'cond': 'ND in G o T', 'rho': 'non determinabile', 'grade': None},
                   {'cond': 'nessuna opposizione quantificabile', 'rho': 'NA', 'grade': None}],
 'grades': grades, 'grades_XII_4_1': grades12,
 'over_nominal_threshold': 1.75,
 'nominal_budget': 'T_nom = rho_n * G = rho_n*(n*Q + A)  (= matrice*Q + rho_n*A)',
 'budget_matrix_Q': budget_q, 'budget_Q50': budget_50,
 'multiphase': 'T_fase = PWR operativo presente; rho_fase = T_fase/G_fase; premio unico col Grado massimo previsto fra le fasi',
 'boss_phase_rule': 'fase II la prima volta che 0 < PF_correnti <= floor(PF_max_iniziali/2); irreversibile; se direttamente 0 PF nessuna fase II',
 'action_economy': {'max_offensive_actions_per_cycle': 3, 'defense_cost_AP': 1, 'imposed_test_cost_AP': 0, 'natural_melee': {'macro': 'M-5', 'range_m': 1, 'type': 'Contundente'}, 'natural_ranged': {'macro': 'M-29', 'range_m': 12, 'type': 'Perforante', 'initial_projectiles': 9}, 'dodge_macro': 'M-31', 'max_hits_formula': 'sum(min(3, floor(AP_corpo/AP_attacco)))'},
 'damage_procedure_XII_8_1': {'pa_eff': 'max(0, PA-PEN)', 'absorb': 'min(pa_eff, floor(lordo/2))', 'after_pa': 'max(0, lordo-absorb)', 'order': 'per evento, prima della media'},
 'damage_matrix_XII_8_4': dmg,
 'hit_probability_XII_8_5': hit,
 'resource_caps_npc': {'PF': 60, 'PS': 30, 'PM': 25, 'AP': 15, 'pillars_max': 18, 'macro_max': 18}
}
dump('encounter_rules.json', enc)

# ---------------------------------------------------------------- bestiary
def parse_params(s):
    d = {}
    for k, v in re.findall(r'(PF|PS|PM|AP|Ini|Mov|Vs|Visione|PP|SPELL|Carico) (\d+)', s):
        d[k] = int(v)
    return d

def parse_attack(s):
    m = re.match(r'Attacco/Difesa: (M-\d+) (\d+) · (\d) AP · (\S+) (Contundente|Perforante) · PEN (\d) · portata (\d+) m(?:; (\d+) proiettili organici iniziali)? · PA nativa (\d) · Schivata (M-\d+) (\d+), 1 AP\.', s)
    if not m: raise ValueError('attacco non riconosciuto: ' + s)
    return {'macro': m[1], 'macro_value': int(m[2]), 'AP': int(m[3]), 'damage': m[4], 'type': m[5], 'PEN': int(m[6]), 'range_m': int(m[7]),
            'projectiles': int(m[8]) if m[8] else None}, int(m[9]), {'macro': m[10], 'value': int(m[11]), 'AP': 1}

def parse_pwr(s):
    m = re.match(r'PWR: noto ([\d,]+) \+ nativo ([\d,]+) = I ([\d,]+); E ([\d,]+); totale ([\d,]+)', s)
    return {'known': num(m[1]), 'native': num(m[2]), 'I': num(m[3]), 'E': num(m[4]), 'total': num(m[5])}

bodies = []; types = []; cls = None; cur_type = None
cls_map = {'XII.14.3': 'Singolo', 'XII.14.4': 'Gruppo', 'XII.14.5': 'Mini Boss', 'XII.14.6': 'Boss'}
for i in range(1856, 2391):
    l = L12[i]
    for k, v in cls_map.items():
        if l.startswith(k + ' '): cls = v
    if not l.startswith('OST-'):
        if l.startswith('Tattica') and cur_type is not None:
            cur_type['tactics_text'] = l
            m = re.search(r'Scarto(?: unico)?: (CMP-[A-Z]+-\d+) ×(\d+)', l)
            if m: cur_type['scrap'] = {'component': m[1], 'qty': int(m[2])}
            m = re.search(r'PWR fase II nel medesimo riferimento: ([\d,]+)', l)
            if m: cur_type['phase2_total'] = num(m[1])
            m = re.search(r'0 < PF Correnti ≤ ?(\d+)\. Danno naturale sostituito da (\S+), stesso AP(\d), PEN(\d)', l)
            if m: cur_type['phase2'] = {'pf_threshold': int(m[1]), 'damage': m[2], 'AP': int(m[3]), 'PEN': int(m[4])}
        continue
    parts = l.split(' | ')
    idm = re.match(r'^(OST-[A-Z]+\d+)(-M\d\d)? — (.+)$', parts[0])
    tid, mid, name = idm[1], idm[2], idm[3]
    if 'Pilastri:' not in l:
        # intestazione di gruppo
        comp = int(re.search(r'Composizione: (\d+) membri', l)[1])
        m = re.search(r'PWR totale: noto ([\d,]+) \+ nativo ([\d,]+) = ([\d,]+)', l)
        cur_type = {'id': tid, 'name': name, 'class': cls, 'structure': 'Gruppo', 'members_declared': comp,
                    'role_desc': parts[1].split(': ', 1)[1], 'published_pwr': {'known': num(m[1]), 'native': num(m[2]), 'total': num(m[3])},
                    'collective': parts[4].split(': ', 1)[1] if len(parts) > 4 else None, 'body_ids': [], 'line': i + 1}
        types.append(cur_type); continue
    f = {p.split(': ', 1)[0]: p.split(': ', 1)[1] if ': ' in p else '' for p in parts[1:]}
    atk, pa, dodge = parse_attack('Attacco/Difesa: ' + f['Attacco/Difesa'])
    bm = re.match(r'\+(\d+) PF, \+(\d+) AP', f['Bonus nativi'])
    fac = [] if f['Facoltà'].startswith('nessuna') else [x.strip() for x in f['Facoltà'].split(',')]
    body = {'id': tid + (mid or ''), 'type_id': tid, 'name': name, 'class': cls,
            'role_desc': f['Ruolo descrittivo'], 'gdr': [x.strip() for x in f['GDR'].split(';')],
            'pillars': [int(x) for x in f['Pilastri'].split('/')], 'pillar_order': 'STR/COO/TAG/VIT/FAT/INT/EGO/CAR/COG',
            'native_bonus': {'PF': int(bm[1]), 'AP': int(bm[2])}, 'params': parse_params(f['Parametri']),
            'macros': {a: int(b) for a, b in re.findall(r'(M-\d+) (\d+)', f['Macro'])},
            'attack': atk, 'native_PA': pa, 'dodge': dodge, 'faculties': fac, 'published_pwr': parse_pwr('PWR: ' + f['PWR']), 'line': i + 1}
    bodies.append(body)
    if mid is None:
        cur_type = {'id': tid, 'name': name, 'class': cls, 'structure': 'Singolo', 'members_declared': 1, 'role_desc': body['role_desc'],
                    'published_pwr': {k: body['published_pwr'][k] for k in ('known', 'native', 'total')}, 'body_ids': [body['id']], 'line': i + 1}
        types.append(cur_type)
    else:
        cur_type['body_ids'].append(body['id'])

nat = []
for i, l in enumerate(L12[1802:1832], start=1803):
    m = re.match(r'^(NAT-F\d\d) — (.+?) \| Contratto: (.+?) \| GDR (.+?) \| PWR nativo (.+)$', l)
    if m:
        c = m[3]
        g = re.search(r'Gruppo funzionale: ([^.]+)\.', c)
        ap = re.search(r'(\d) AP', c); pm = re.search(r'(\d) PM', c)
        passive = c.startswith('Passiva')
        one_shot = 'una sola attivazione per istanza' in c
        pw = m[5]
        if pw.startswith('2/3'): coeff = '2/3'; mode = 'one_shot'
        elif pw.startswith('(2/3) × s'): coeff = '2/3'; mode = 'repeatable_s'
        elif '× s' in pw: coeff = re.match(r'(\d+) × s', pw)[1]; mode = 'repeatable_s'
        elif 'se disponibile' in pw: coeff = re.match(r'(\d+) se', pw)[1]; mode = 'passive'
        else: coeff = None; mode = '?'
        nat.append({'id': m[1], 'name': m[2], 'contract': c, 'functional_group': g[1] if g else None, 'gdr': m[4],
                    'cost_AP': int(ap[1]) if ap and not passive else (1 if m[1] == 'NAT-F08' else None) if passive else None,
                    'cost_PM': int(pm[1]) if pm and not passive else None, 'passive': passive, 'once_per_encounter': one_shot,
                    'pwr_coeff': coeff, 'pwr_mode': mode, 'pwr_text': pw, 'line': i})
nat_json = {'_meta': {'source': 'LB1 XII.14.1 "Contratti delle quattordici facolta native" (Sez.07 righe 1803-1831)', 'count': len(nat), 'declared': 14,
                      'notes': 'pwr_mode: one_shot = coeff fisso 2/3 (0 dopo uso); repeatable_s = coeff*s con s=min(1,floor(PM/costo)/3); passive = coeff se disponibile. cost_AP di F08 (riproduzione 1 AP in combattimento) annotato a parte.'},
            'faculties': nat}
dump('bestiary_nat.json', nat_json)

bodies_json = {'_meta': {'source': 'LB1 XII.14.3-XII.14.6 (Sez.07 righe 1857-2390)', 'count': len(bodies), 'declared': 156,
                         'per_class': dict(Counter(b['class'] for b in bodies)),
                         'notes': 'Ordine Pilastri XII.3.2: STR/COO/TAG/VIT/FAT/INT/EGO/CAR/COG. params = valori pubblicati (Parametri). published_pwr = valori stampati nella scheda. PNG neutri in pwr_rules.json (png_neutral_VI_16_7).'},
               'bodies': bodies}
dump('bestiary_bodies.json', bodies_json)

# reference configurations XII.15.3
refs = []
for i, l in enumerate(L12[2444:2611], start=2445):
    m = re.match(r'^(\d) PG · riferimento (\d\d) \| (.+?) \| G (\d+) \| Budget nominale T ([\d,]+) \| T ingresso ([\d,]+) \| ρ ([\d,]+) \| Corpi (\d+) \| AP (\d+) \| Colpi massimi (\d+) \| Grado effettivo ingresso (\d\d) \| (.+)$', l)
    if m:
        rest = m[12]
        p2 = re.search(r'T fase II ([\d,]+); Grado massimo (\d+)', rest)
        pr = re.search(r'Premio unico (\d+) PExp per PG', rest)
        refs.append({'n': int(m[1]), 'reference': int(m[2]), 'type_ids': [x.strip() for x in m[3].split('+')], 'G': int(m[4]), 'budget_T': num(m[5]),
                     'T_entry': num(m[6]), 'rho': num(m[7]), 'bodies': int(m[8]), 'AP': int(m[9]), 'max_hits': int(m[10]), 'grade_entry': int(m[11]),
                     'T_phase2': num(p2[1]) if p2 else None, 'grade_max': int(p2[2]) if p2 else None, 'reward': int(pr[1]), 'line': i})
comp_json = {'_meta': {'source': 'LB1 XII.14 (tipologie) e XII.15.3 (80 configurazioni di riferimento, Q=50, A=0)', 'types_count': len(types), 'types_declared': 80,
                       'types_per_class': dict(Counter(t['class'] for t in types)), 'reference_configurations_count': len(refs), 'reference_declared': 80,
                       'notes': 'types = 80 tipologie ostili (classe, corpi, PWR pubblicato, scarto, fase II). reference_configurations = 80 righe di XII.15.3.'},
             'types': types, 'reference_configurations': refs}
dump('bestiary_compositions.json', comp_json)

# ---------------------------------------------------------------- rewards
rew_tab = []
for l in L12[2410:2420]:
    m = re.match(r'^Gradi (\d+)–(\d+) \| Singolo (\d+) PExp \| Gruppo (\d+) PExp \| Mini Boss (\d+) PExp \| Boss (\d+) PExp\.$', l)
    if m: rew_tab.append({'grades': [int(m[1]), int(m[2])], 'Singolo': int(m[3]), 'Gruppo': int(m[4]), 'Mini Boss': int(m[5]), 'Boss': int(m[6])})
camp = []
for l in L12[2430:2440]:
    m = re.match(r'^(Singoli|Gruppi|Mini Boss|Boss) \| (\d+) incontri \| Gradi (\d+)–(\d+) \| (\d+) PExp per risoluzione e PG \| Totale ([\d.]+) PExp\.$', l)
    if m: camp.append({'class': m[1], 'encounters': int(m[2]), 'grades': [int(m[3]), int(m[4])], 'pexp_each': int(m[5]), 'total': int(m[6].replace('.', ''))})
rewards = {'_meta': {'source': 'LB1 XII.3.1, XII.15.1-XII.15.2, XII.15.5, XII.14.7', 'counts': {'table_rows': len(rew_tab), 'campaign_rows': len(camp)}, 'notes': 'Premio per PG partecipante, una sola volta per istanza ENC.'},
           'formula': 'PExp = 40 * (B + floor((g-1)/4))', 'B': {'Singolo': 1, 'Gruppo': 2, 'Mini Boss': 4, 'Boss': 8},
           'mixed': 'si usa una sola volta la base maggiore', 'multiphase': 'Grado massimo previsto fra le fasi; premio unico',
           'table': rew_tab,
           'long_campaign': {'sessions': 55, 'target_pexp': 20000, 'grade_max': 'XXXIII', 'dossiers': 27, 'dossier_sessions': 46, 'sandbox_sessions': 9, 'dossier_pexp': 3040, 'encounter_pexp': 16960,
                             'rows': camp, 'total_encounters_declared': 107, 'avg_per_session_declared': 1.95},
           'scrap': {'unit_mass_g': 10, 'quality': 'Q1', 'qty_range': [1, 8], 'procedure': 'ACT-SCART-XII-01: sorgente inerte, recipiente+utensile, 2 mani, 10 min, prova M-25 a 6 senza Possesso; un tentativo per SCART-istanza; Successo/Equal/Critico -> q massimo; Fallimento/Fumble -> resa inservibile', 'per_group': 'una sola resa totale'}}
dump('rewards.json', rewards)
