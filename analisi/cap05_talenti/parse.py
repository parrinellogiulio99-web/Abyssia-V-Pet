#!/usr/bin/env python3
"""Parser stdlib-only del Capitolo V di LB1 (Sezione 02, righe 1-10588).

Uso: python3 -I parse.py [percorso_txtA]
Produce data/*.json nella cartella dello script.
Ogni record conserva il numero di riga sorgente ("src_line") per il controllo a campione.
"""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap05_talenti')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SP = FONTI
TXT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SP, 'txtA')
F2 = os.path.join(TXT, '3D6_ABYSSIS_Sezione_02_Capitoli_V_VI.txt')
F1 = os.path.join(TXT, '3D6_ABYSSIS_Sezione_01_Capitoli_I_IV.txt')
OUT = DATA_DIR
os.makedirs(OUT, exist_ok=True)

with open(F2, encoding='utf-8') as fh:
    L = [l.rstrip('\n') for l in fh]
with open(F1, encoding='utf-8') as fh:
    L1 = [l.rstrip('\n') for l in fh]

def line_of(prefix, start=0, src=L):
    for i in range(start, len(src)):
        if src[i].startswith(prefix):
            return i
    raise ValueError(prefix)

CH5_START = line_of('Capitolo V Talenti')
CH6_START = line_of('Capitolo VI Combattimento')
V3 = line_of('V.3 Catalogo delle 53', CH5_START)
V4 = line_of('V.4 Talenti passivi ordinari', V3)
V5 = line_of('V.5 Talenti magici', V4)
V6 = line_of('V.6 Raccordi', V5)
V7 = line_of('V.7 Catalogo dei Sub Talenti', V6)

ROMAN = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8,
         'IX': 9, 'X': 10, 'XIII': 13, 'XVII': 17, 'XXI': 21, 'XXVI': 26, 'XXXI': 31}

def roman(s):
    s = s.strip()
    if s in ROMAN:
        return ROMAN[s]
    vals = {'I': 1, 'V': 5, 'X': 10, 'L': 50}
    tot = 0
    for i, c in enumerate(s):
        v = vals[c]
        if i + 1 < len(s) and vals[s[i + 1]] > v:
            tot -= v
        else:
            tot += v
    return tot

# ---------------------------------------------------------------------------
# Estrazione numerica e classificazione di determinismo
# ---------------------------------------------------------------------------
NUM = r'(\d+(?:,\d+)?)'
SIGNED = r'([+−\-]\s?\d+)'

def _ints(pat, text):
    return [x for x in re.findall(pat, text)]

def sval(s):
    s = s.replace('−', '-').replace(' ', '')
    return int(s)

def extract_numbers(text):
    """Estrae grandezze esplicite. Non interpreta: elenca i valori citati."""
    t = text
    d = {}
    pm = [int(x) for x in re.findall(r'(\d+)\s+PM\b', t)]
    ap = [int(x) for x in re.findall(r'(\d+)\s+AP\b', t)]
    tgt = [sval(x) for x in re.findall(SIGNED + r'\s+(?:al\s+)?Target', t)]
    tgt += [sval(x) for x in re.findall(r'bonus[^.;]*?diventa\s+' + SIGNED, t)]
    tgt += [sval(x) for x in re.findall(r'malus[^.;]*?diventa\s+' + SIGNED, t)]
    pen = [sval(x) for x in re.findall(SIGNED + r'\s+PEN\b', t)]
    pf = [int(x) for x in re.findall(r'(\d+)\s+PF\b', t)]
    ps = [int(x) for x in re.findall(r'(\d+)\s+PS\b', t)]
    ip = [int(x) for x in re.findall(r'(\d+)\s+IP\b', t)]
    pct = [int(x) for x in re.findall(r'(\d+)\s?%', t)]
    mins = [int(x) for x in re.findall(r'(\d+)\s+minut[io]', t)]
    hrs = [int(x) for x in re.findall(r'(\d+)\s+or[ae]\b', t)]
    secs = [int(x) for x in re.findall(r'(\d+)\s+second[io]', t)]
    m = [x.replace(',', '.') for x in re.findall(NUM + r'\s+m\b', t)]
    kg = [int(x) for x in re.findall(r'(\d+)\s+kg\b', t)]
    comp = [int(x) for x in re.findall(r'compens\w*\s+(\d+)\s+punt', t)]
    comp += [int(x) for x in re.findall(r'compensazione[^.;]*?diventa\s+(\d+)', t)]
    cost_new = [int(x) for x in re.findall(r'(?:costa|costo(?: scende a)?|scende a|diventa)\s+(\d+)\s+PM', t)]
    cost_new += [int(b) for a, b in re.findall(r'costo da (\d+) a (\d+) PM', t)]
    dmg = [sval(x) for x in re.findall(SIGNED + r'\s+dann[oi] lord[oi]', t)]
    dice = re.findall(r'[+−-]?\d*D\d+', t)
    WORDS = {'due': 2, 'tre': 3, 'quattro': 4, 'cinque': 5, 'sei': 6, 'sette': 7, 'otto': 8, 'dieci': 10}
    counts = [[WORDS[w.lower()], n] for w, n in re.findall(r'\b(due|tre|quattro|cinque|sei|sette|otto|dieci)\s+([a-zà-ù]+)', t, re.I)]
    for k, v in (('pm', pm), ('ap', ap), ('target', tgt), ('pen', pen), ('pf', pf),
                 ('ps', ps), ('ip', ip), ('percent', pct), ('minutes', mins),
                 ('hours', hrs), ('seconds', secs), ('meters', [float(x) for x in m]),
                 ('kg', kg), ('compensation_points', comp), ('new_pm_cost', cost_new),
                 ('damage_gross', dmg), ('dice', dice), ('word_counts', counts)):
        if v:
            d[k] = v
    if re.search(r'\bA standard\b', t):
        d['a_standard'] = True  # = 1 PM, AP della procedura, +1 Target (V.2.8)
    return d

# Parole chiave: giudizio umano esplicito / condizioni di finzione da modellare
GM_PAT = re.compile(r'discrezion|\b(?:dalla|alla|la) Guida\b|giudizio|ragionevol|appropriat|arbitr|a scelta del Narratore|se la situazione lo consente')
FICTION_PAT = re.compile(r'\brealmente\b|\breal[ie]\b|\breale\b|effettiv|osservabil|percepibil|credibil|coerent|verosimil|significativ|pertinent|praticabil|compatibil|adeguat|idone', re.I)
QUANT_KEYS = ('pm', 'ap', 'target', 'pen', 'pf', 'ps', 'ip', 'percent', 'minutes', 'hours',
              'seconds', 'meters', 'kg', 'compensation_points', 'new_pm_cost', 'a_standard', 'damage_gross', 'dice', 'word_counts')

INFO_PAT = re.compile(r'\b(identific\w*|individu\w*|rivel\w*|riconosc\w*|distingu\w*|ricostru\w*|interpret\w*|deduc\w*|dedu\w*|conferm\w*|accert\w*|stabilisc\w*|indica(?:no)? (?:concordanze|coerenze|se)|segnala)\b', re.I)

def classify(text, nums):
    gm = sorted(set(m.group(0).lower() for m in GM_PAT.finditer(text)))
    fic = sorted(set(m.group(0).lower() for m in FICTION_PAT.finditer(text)))
    info = sorted(set(m.group(0).lower() for m in INFO_PAT.finditer(text)))
    quant = any(k in nums for k in QUANT_KEYS) or bool(re.search(r'\d', text))
    if gm or not quant:
        det = 'non_quantified'
    elif info:
        det = 'informational'  # l esito e un informazione: serve un modello dati del mondo
    elif fic:
        det = 'conditional'  # numerico ma con predicati di finzione da modellare
    else:
        det = 'deterministic'
    return {'determinism': det, 'gm_keywords': gm, 'fiction_keywords': fic, 'info_keywords': info}

def write(name, obj):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)

# ---------------------------------------------------------------------------
# Riferimenti dal Capitolo IV (Sezione 01): Macro e Sub-Competenze
# ---------------------------------------------------------------------------
def parse_ch4():
    s = line_of('IV.3 Catalogo delle Macro ordinarie', 0, L1)
    macros, subs = {}, {}
    cur = None
    for i in range(s, len(L1)):
        l = L1[i]
        if l.startswith('IV.4 '):
            break
        m = re.match(r'^M-(\d+) (.+)$', l)
        if m and int(m.group(1)) <= 53 and i + 2 < len(L1) and L1[i + 2].startswith('Categoria:'):
            cur = 'M-%d' % int(m.group(1))
            info = L1[i + 2]
            g = dict(re.findall(r'(Categoria|Polo|Nodo|Prerequisito|Sub-Competenze): ([^|]+?)\s*(?:\||$)', info))
            macros[cur] = {'id': cur, 'name': m.group(2).strip(), 'category': g.get('Categoria'),
                           'polo': int(g['Polo']) if g.get('Polo', '').strip().isdigit() else g.get('Polo'),
                           'node': g.get('Nodo'), 'prerequisite': g.get('Prerequisito'),
                           'declared_sub_count': int(g['Sub-Competenze']) if g.get('Sub-Competenze') else None,
                           'raccordo': None, 'src_line_sez01': i + 1}
            continue
        m = re.match(r'^(SC-M(\d{3})-(\d{2})) (.+?) \| Ambito', l)
        if m and cur:
            subs[m.group(1)] = {'id': m.group(1), 'macro': 'M-%d' % int(m.group(2)),
                                'name': m.group(4).strip(), 'src_line_sez01': i + 1}
            continue
        m = re.match(r'^Raccordo — (.+?): (.+)$', l)
        if m and cur and macros[cur]['raccordo'] is None:
            macros[cur]['raccordo'] = {'line_name': m.group(1), 'text': m.group(2)}
    return macros, subs

MACROS_REF, SUBS_REF = parse_ch4()
write('macros_ref.json', {
    '_meta': {'source': 'Sezione 01, IV.3 (righe ~2947-4025)', 'count_macros': len(MACROS_REF),
              'count_sub_competences': len(SUBS_REF),
              'note': 'Estratto di riferimento per i controlli incrociati del Capitolo V; non sostituisce lo studio del Cap. IV.'},
    'macros': list(MACROS_REF.values()), 'sub_competences': list(SUBS_REF.values())})

# ---------------------------------------------------------------------------
# V.3 Talenti principali
# ---------------------------------------------------------------------------
def parse_main():
    lines_out, talents = [], []
    polo = None
    cur = None
    for i in range(V3, V4):
        l = L[i]
        m = re.match(r'^V\.3\.\d+ Polo (I|II|III|IV|V)\b', l)
        if m:
            polo = roman(m.group(1)); continue
        m = re.match(r'^M-(\d+) — (.+?): (.+)$', l)
        if m:
            cur = {'macro': 'M-%d' % int(m.group(1)), 'macro_name': m.group(2), 'line_name': m.group(3),
                   'polo': polo, 'gdr': None, 'scope': None, 'limits': None, 'talents': [], 'src_line': i + 1}
            lines_out.append(cur); continue
        if l.startswith('GDR:') and cur:
            parts = l.split(' | ', 1)
            cur['gdr'] = parts[0][4:].strip()
            cur['scope'] = parts[1].strip() if len(parts) > 1 else None
            continue
        if l.startswith('Limiti:') and cur:
            cur['limits'] = l[7:].strip(); continue
        m = re.match(r'^([IV]+) · (TAL-A-M(\d{3})-(\d{2})) \| ([^|]+?) \| (.+)$', l)
        if m:
            grade = roman(m.group(1))
            kind = m.group(5).strip()
            body = m.group(6).strip()
            nm = re.match(r'^(.+?)\.\s+(.*)$', body)
            name, eff = (nm.group(1), nm.group(2)) if nm else (body, '')
            if kind.startswith('Potenziamento'):
                role, caps = 'enhancement', kind.split(' ', 1)[1].split('/')
            else:
                role, caps = 'ability', [kind]
            nums = extract_numbers(body)
            fulltext = body + ' ' + (cur['limits'] or '')
            t = {'id': m.group(2), 'macro': 'M-%d' % int(m.group(3)), 'line_name': cur['line_name'],
                 'grade': grade, 'grade_roman': m.group(1), 'position': int(m.group(4)),
                 'role': role, 'capabilities': caps, 'kind_raw': kind, 'name': name,
                 'cost_t': 1,
                 'requirements': {'macro_possessed': 'M-%d' % int(m.group(3)),
                                  'macro_operative_min': 10 + grade,
                                  'predecessors': ['TAL-A-M%s-%02d' % (m.group(3), k) for k in range(1, grade)]},
                 'activation_pf_ps': 0, 'pwr': 5,
                 'effect_text': eff, 'numbers': nums, 'src_line': i + 1}
            t.update(classify(body, nums))
            talents.append(t)
            cur['talents'].append(t['id'])
    # limiti dopo i talenti: riassegna testo limiti alle classificazioni
    by_line = {x['macro']: x for x in lines_out}
    for t in talents:
        lim = by_line[t['macro']]['limits'] or ''
        t['line_limits_flags'] = classify(lim, extract_numbers(lim))
    return lines_out, talents

MAIN_LINES, MAIN = parse_main()

# Sblocchi espressi V.2.5
UNLOCKS = []
for i in range(CH5_START, V3):
    m = re.match(r'^(TAL-A-M\d{3}-\d{2}) \| (.+)$', L[i])
    if m:
        UNLOCKS.append({'talent': m.group(1), 'access': m.group(2), 'src_line': i + 1})

det_counts = {}
for t in MAIN:
    det_counts[t['determinism']] = det_counts.get(t['determinism'], 0) + 1
write('talents.json', {
    '_meta': {'source': 'LB1 V.3 (Sez. 02 righe %d-%d), regole comuni V.2.1, V.2.8' % (V3 + 1, V4),
              'count': len(MAIN), 'declared_count': 265,
              'lines': len(MAIN_LINES), 'declared_lines': 53,
              'abilities': sum(1 for t in MAIN if t['role'] == 'ability'), 'declared_abilities': 99,
              'enhancements': sum(1 for t in MAIN if t['role'] == 'enhancement'), 'declared_enhancements': 166,
              'determinism_estimate': det_counts,
              'note': ("'numbers' elenca le grandezze esplicitamente citate (regex): non è una semantica completa. "
                       "'A standard' = 1 PM, AP della procedura, +1 Target, una prova (V.2.8). "
                       "Requisiti da V.2.1: Macro operativa >= 10+Grado, tutti i predecessori, 1 T. "
                       "determinism (euristica): deterministic=solo grandezze numeriche; conditional=numerico ma con predicati di finzione "
                       "(realmente, effettivo, osservabile...); informational=l esito e un informazione (identifica, individua...); "
                       "non_quantified=nessuna grandezza (estensione di ambito) o rinvio esplicito alla Guida.")},
    'unlocks_V_2_5': UNLOCKS,
    'lines': MAIN_LINES,
    'talents': MAIN})

# ---------------------------------------------------------------------------
# V.4 Passivi ordinari
# ---------------------------------------------------------------------------
def parse_passives():
    singles, branched, groups = [], [], {}
    group = None
    limits = {}
    for i in range(V4, V5):
        l = L[i]
        m = re.match(r'^(TAL-P-([A-Z]{3})-(\d{2})) — (.+?) \| ([A-Z]{3}) (\d+) \| ([^|]+) \| (.+)$', l)
        if m:
            nums = extract_numbers(m.group(8))
            r = {'id': m.group(1), 'name': m.group(4), 'type': 'single',
                 'requirement': {'kind': 'pillar', 'pillars': [m.group(5)], 'min': int(m.group(6))},
                 'predecessor': None, 'gdr': m.group(7).strip(), 'effect_text': m.group(8),
                 'cost_t': 1, 'numbers': nums, 'src_line': i + 1}
            r.update(classify(m.group(8), nums))
            singles.append(r); continue
        m = re.match(r'^V\.4\.\d+ Gruppo ([A-Z]{3})', l)
        if m:
            group = m.group(1); groups[group] = {'id': group, 'src_line': i + 1}; continue
        if group and re.match(r'^\(([A-Z +]+)\) / (\d)$', l):
            mm = re.match(r'^\(([A-Z +]+)\) / (\d)$', l)
            pills = [p.strip() for p in mm.group(1).split('+')]
            groups[group]['pillars'] = pills; groups[group]['divisor'] = int(mm.group(2))
            groups[group]['formula'] = l; continue
        if group and l.startswith('GDR:'):
            groups[group]['gdr'] = l[4:].strip(); continue
        if group and l.startswith('Limiti:'):
            groups[group]['limits'] = l[7:].strip(); continue
        m = re.match(r'^(TAL-P-([A-Z]{3})-(\d)(\d)) \| (.+?) \| (\d+) \| (.+?) \| (.+)$', l)
        if m:
            nums = extract_numbers(m.group(8))
            pred = None if m.group(7).strip() == '—' else m.group(7).strip()
            r = {'id': m.group(1), 'name': m.group(5), 'type': 'branched', 'group': m.group(2),
                 'branch': int(m.group(3)), 'position': int(m.group(4)),
                 'requirement': {'kind': 'pillar_mean', 'pillars': groups[m.group(2)]['pillars'],
                                 'min': int(m.group(6))},
                 'predecessor': pred, 'effect_text': m.group(8), 'cost_t': 1,
                 'numbers': nums, 'src_line': i + 1}
            r.update(classify(m.group(8), nums))
            branched.append(r)
    return singles, branched, groups

P_SINGLE, P_BRANCH, P_GROUPS = parse_passives()
write('passive_talents.json', {
    '_meta': {'source': 'LB1 V.4 (Sez. 02 righe %d-%d)' % (V4 + 1, V5),
              'count_single': len(P_SINGLE), 'declared_single': 21,
              'count_branched': len(P_BRANCH), 'declared_branched': 18,
              'note': ('Costo 1 T, acquisibile una volta, attivazione 0 AP/PM/PF/PS (V.4.1). Requisito pillar = valore biologico '
                       'attuale; pillar_mean = media esatta (senza arrotondamento) dei Pilastri del gruppo (V.1.3). '
                       'PWR: contributo dell effetto (Cap. IX), nessuna quota fissa 5.')},
    'groups': list(P_GROUPS.values()),
    'single': P_SINGLE, 'branched': P_BRANCH})

# ---------------------------------------------------------------------------
# V.5 Accessi magici
# ---------------------------------------------------------------------------
def parse_magic():
    schools, lan_matrix, lan, ibr, ibr_ele, succ, subel, spec, hsrc = {}, [], [], [], [], [], [], [], []
    sec_matrix, succ_matrix = [], []
    school_name_to_code = {}
    i = V5
    mode = None
    col_heads = None
    while i < V6:
        l = L[i]
        if l.startswith('V.5.'):
            mode = l.split(' ')[0]
        if l.startswith('Campi:'):
            col_heads = [c.strip() for c in l[6:].split('|')]
        cells = [c.strip() for c in l.split(' | ')]
        if mode == 'V.5.2':
            m = re.match(r'^(.+?) \| (SCU-0\d) \| ([A-Z]{3}) \| ([A-Z]{3}) \| ([A-Z]{3})$', l)
            if m:
                schools[m.group(2)] = {'code': m.group(2), 'name': m.group(1), 'A': m.group(3), 'B': m.group(4),
                                       'C': m.group(5), 'src_line': i + 1}
                school_name_to_code[m.group(1).split()[0]] = m.group(2)
        elif mode == 'V.5.3':
            m = re.match(r'^(I|II|III|IV|V|VI|VII|VIII) \| (M-MGK\d) \| (\d+) \| ([IVXL]+) \| (.+)$', l)
            if m:
                lan_matrix.append({'lancio': roman(m.group(1)), 'macro': m.group(2), 'cap_min': int(m.group(3)),
                                   'char_grade_min': roman(m.group(4)), 'predecessor_text': m.group(5),
                                   'src_line': i + 1})
        elif mode == 'V.5.4':
            for c in cells[1:]:
                m = re.match(r'^TAL-LAN-SCU0(\d)-0(\d)$', c)
                if m:
                    lan.append({'id': c, 'school': 'SCU-0' + m.group(1), 'school_row_label': cells[0],
                                'lancio': int(m.group(2)), 'src_line': i + 1})
        elif mode == 'V.5.6':
            if l.startswith('Campi:'):
                pass
            for k, c in enumerate(cells[1:]):
                m = re.match(r'^TAL-IBR-0(\d)-0(\d)$', c)
                if m:
                    ibr.append({'id': c, 'primary': 'SCU-0' + m.group(1), 'secondary': 'SCU-0' + m.group(2),
                                'row_label': cells[0], 'col_label': col_heads[k + 1], 'src_line': i + 1})
            m = re.match(r'^(II|III|IV|V) \| (\d+) \| ([IVXL]+) \| (.+)$', l)
            if m:
                sec_matrix.append({'lancio': roman(m.group(1)), 'secondary_cap_min': int(m.group(2)),
                                   'char_grade_min': roman(m.group(3)), 'predecessor_text': m.group(4),
                                   'src_line': i + 1})
        elif mode == 'V.5.7':
            for k, c in enumerate(cells[1:]):
                m = re.match(r'^TAL-IBR-ELE-(\d)(\d)$', c)
                if m:
                    ibr_ele.append({'id': c, 'primary_affinity': cells[0], 'secondary_affinity': col_heads[k + 1],
                                    'p_idx': int(m.group(1)), 's_idx': int(m.group(2)), 'src_line': i + 1})
        elif mode == 'V.5.8':
            for c in cells[1:]:
                m = re.match(r'^(TAL-IBR-ELE-\d\d)-L0(\d)$', c)
                if m:
                    succ.append({'id': c, 'hybridization': m.group(1), 'level': int(m.group(2)), 'src_line': i + 1})
            m = re.match(r'^L0(\d) \| (M-MGK\d) \| (\d+) \| ([IVXL]+) \| (.+)$', l)
            if m:
                succ_matrix.append({'level': int(m.group(1)), 'macro': m.group(2), 'elemental_cap_min': int(m.group(3)),
                                    'char_grade_min': roman(m.group(4)), 'predecessor_text': m.group(5),
                                    'src_line': i + 1})
        elif mode == 'V.5.9':
            m = re.match(r'^(Acqua|Terra|Fuoco|Aria) \| (.+?) \| (TAL-ELE-SUB-(\d)(\d))$', l)
            if m:
                subel.append({'id': m.group(3), 'affinity': m.group(1), 'subelement': m.group(2),
                              'cost_t': 1, 'requirements': {'affinity_acquired': m.group(1),
                                                            'elemental_cap_ab_min': 13, 'lancio_min': 3,
                                                            'predecessor_primary': 'TAL-LAN-SCU03-03',
                                                            'predecessor_second_affinity': 'L03 della direzione',
                                                            'predecessor_secondary_school': 'accesso III secondario'},
                              'src_line': i + 1})
        elif mode == 'V.5.10':
            m = re.match(r'^(TAL-P-MAG-[A-Z]{3}) — (.+?) \| (.+?) \| (.+?) \| (.+?) \| (.+)$', l)
            if m:
                req = m.group(3)
                mm = re.match(r'^\(([A-Z+]+)\)/(\d) ≥ (\d+)$', req)
                spec.append({'id': m.group(1), 'name': m.group(2), 'cost_t': 1,
                             'requirement_bio': {'pillars': mm.group(1).split('+'), 'divisor': int(mm.group(2)),
                                                 'min': int(mm.group(3)), 'raw': req},
                             'other_requirements': m.group(4), 'gdr': m.group(5), 'effect_text': m.group(6),
                             'src_line': i + 1})
        elif mode == 'V.5.11':
            m = re.match(r'^(TAL-P-FAT-0\d) — (.+?) \| (\d+) \| Lancio ([IVX]+) legale \| (\d+) H$', l)
            if m:
                hsrc.append({'id': m.group(1), 'name': m.group(2), 'cost_t': 1,
                             'requirement': {'FAT_min': int(m.group(3)), 'lancio_min': roman(m.group(4))},
                             'grants_H': int(m.group(5)), 'src_line': i + 1})
        i += 1
    # arricchimento requisiti degli accessi
    mat = {r['lancio']: r for r in lan_matrix}
    for r in lan:
        x = mat[r['lancio']]
        r['cost_t'] = 1
        r['requirements_primary'] = {'cap_min': x['cap_min'], 'cap_formula': 'floor((A+B)/2)' if r['lancio'] <= 7 else 'min(18, floor((A+B+C)/3)+2)',
                                     'char_grade_min': x['char_grade_min'],
                                     'predecessors': ['TAL-LAN-%s-%02d' % (r['school'].replace('-', ''), k) for k in range(1, r['lancio'])],
                                     'architecture': 'I-IV ammesse fino a Lancio V; V fino a VIII'}
        r['macro'] = x['macro']
    for r in ibr:
        r['cost_t'] = 1
        r['requirements'] = {'architecture': 5, 'char_grade_min': 21, 'primary_lancio_VI': True,
                             'primary_cap_ab_min': 16, 'secondary_cap_ab_min': 11, 'no_previous_hybridization': True,
                             'no_lancio_VIII': True,
                             'predecessor': 'TAL-LAN-%s-06' % r['primary'].replace('-', '')}
        r['grants'] = 'Lancio I secondario ' + r['secondary']
        r['permanent_renounce'] = 'Lancio VIII primario; secondaria max V'
    for r in ibr_ele:
        r['cost_t'] = 1
        r['requirements'] = 'come V.5.5 (stessa Scuola Elementare, nodo Elementare per entrambe)'
        r['predecessor'] = 'TAL-LAN-SCU03-06'
    smat = {r['level']: r for r in succ_matrix}
    for r in succ:
        x = smat[r['level']]
        r['cost_t'] = 1
        r['requirements'] = {'macro': x['macro'], 'elemental_cap_min': x['elemental_cap_min'],
                             'char_grade_min': x['char_grade_min'],
                             'predecessor': r['hybridization'] if r['level'] == 2 else '%s-L%02d' % (r['hybridization'], r['level'] - 1)}
    return dict(schools=list(schools.values()), lancio_matrix=lan_matrix, lancio_access=lan,
                secondary_access_matrix=sec_matrix, hybridizations=ibr, elemental_hybridizations=ibr_ele,
                elemental_successor_matrix=succ_matrix, elemental_successors=succ, subelements=subel,
                specialist_passives=spec, mastery_sources=hsrc)

MAG = parse_magic()
write('magic_access_talents.json', {
    '_meta': {'source': 'LB1 V.5 (Sez. 02 righe %d-%d); formule CAP da II.1.4 (Sez. 01)' % (V5 + 1, V6),
              'counts': {k: len(v) for k, v in MAG.items()},
              'declared': {'lancio_access': 56, 'hybridizations': 42, 'elemental_hybridizations': 12,
                           'subelements': 12, 'specialist_passives': 5, 'mastery_sources': 3, 'elemental_successors': 48},
              'note': ('Ogni voce 1 T, 0 AP/PM/PF/PS. Accessi secondari II-V di altra Scuola riusano gli ID TAL-LAN '
                       '(nessun ID aggiuntivo). Il Talento sblocca la Macro M-MGKn a valore permanente 7 solo se nuova.')},
    **MAG})

# ---------------------------------------------------------------------------
# V.7 Sub-Talenti
# ---------------------------------------------------------------------------
STD_PATTERN = {1: 'A', 2: 'A', 3: 'B', 4: 'B', 5: 'A', 6: 'C', 7: 'C', 8: 'C'}
CAP_DEF = re.compile(r'^(?:Profilo |Abilità |Capacità )?([ABC])(?: comune)?(?: —|\.) ?(.*)$')

GROUP_HEAD = re.compile(r'^Regole (?:comuni alle linee|di famiglia|comuni della famiglia) M[- ](\d+)[–\- ]+M[- ](\d+)$')

def parse_subs():
    families, lines_out, recs, groups = [], [], [], []
    fam = None
    cur = None
    grp = {'id': 'G-M1-M5', 'macros': ['M-%d' % k for k in range(1, 6)], 'notes': [], 'capability_defs': {},
           'src_line': V7 + 1}
    groups.append(grp)
    in_group = True
    for i in range(V7, CH6_START):
        l = L[i]
        if not l.strip():
            continue
        mg = GROUP_HEAD.match(l)
        if mg:
            a, b = int(mg.group(1)), int(mg.group(2))
            grp = {'id': 'G-M%d-M%d' % (a, b), 'macros': ['M-%d' % k for k in range(a, b + 1)], 'notes': [],
                   'capability_defs': {}, 'src_line': i + 1}
            groups.append(grp); in_group = True; continue
        m = re.match(r'^V\.7\.(\d+) (M-(\d+)) (.+)$', l)
        if m:
            fam = {'section': 'V.7.' + m.group(1), 'macro': 'M-%d' % int(m.group(3)), 'macro_name': m.group(4),
                   'notes': [], 'capability_defs': {}, 'lines': [], 'src_line': i + 1}
            families.append(fam); cur = None
            in_group = False  # un blocco di gruppo termina al titolo V.7.x o al primo SC
            continue
        if in_group:
            if re.match(r'^SC-M\d{3}-\d{2} — ', l):
                in_group = False
            else:
                mm = CAP_DEF.match(l)
                ma = re.search(r'(?:^|, )A (?:si dichiara|costa|concede|modifica) ', l)
                if mm:
                    grp['capability_defs'].setdefault(mm.group(1), []).append({'text': l, 'src_line': i + 1})
                elif ma:
                    grp['capability_defs'].setdefault('A', []).append({'text': l, 'src_line': i + 1})
                else:
                    grp['notes'].append({'text': l, 'src_line': i + 1})
                continue
        if fam is None:
            continue
        m = re.match(r'^(SC-M(\d{3})-(\d{2})) — (.+)$', l)
        if m:
            rest = m.group(4).split(' — ')
            nm_, cat_ = rest[0].strip(), (rest[1].strip() if len(rest) > 1 else None)
            if nm_.startswith('Madre M-'):  # formato M-4: nome nella riga-titolo precedente
                j = i - 1
                while not L[j].strip():
                    j -= 1
                nm_ = L[j].strip()
                if fam['notes'] and fam['notes'][-1]['text'] == nm_:
                    fam['notes'].pop()
                elif cur is not None and cur['notes'] and cur['notes'][-1]['text'] == nm_:
                    cur['notes'].pop()
            if cat_:
                cat_ = re.sub(r'^Categoria\s+', '', cat_).rstrip('.')
            cur = {'id': m.group(1), 'macro': 'M-%d' % int(m.group(2)), 'name': nm_,
                   'category': cat_,
                   'meta': [], 'capability_defs': {}, 'notes': [], 'records': [], 'src_line': i + 1}
            mc = re.search(r'Categoria: (CAT-[A-Z0-9-]+)', l)
            lines_out.append(cur); fam['lines'].append(cur['id']); continue
        m = re.match(r'^(STAL-M(\d{3})-(\d{2})-(\d{2})) \| (?:Gr\. )?([IVX]+) \| (.+)$', l)
        if m:
            parts = m.group(6).split(' | ')
            if len(parts) >= 2:
                name, text = parts[0].strip(), ' | '.join(parts[1:]).strip()
            else:
                name, text = None, parts[0].strip()
            r = {'id': m.group(1), 'line': 'SC-M%s-%s' % (m.group(2), m.group(3)),
                 'macro': 'M-%d' % int(m.group(2)), 'grade': roman(m.group(5)), 'grade_roman': m.group(5),
                 'position': int(m.group(4)), 'name': name, 'record_text': text, 'src_line': i + 1,
                 'format': 'gr4' if name else ('gr3' if 'Gr.' in l else 'plain3')}
            recs.append(r)
            if cur is not None:
                cur['records'].append(r['id'])
            continue
        mm = CAP_DEF.match(l)
        if mm and (cur is not None or True):
            target = cur if cur is not None else fam
            target['capability_defs'].setdefault(mm.group(1), []).append({'text': l, 'src_line': i + 1})
            continue
        if cur is not None:
            if l.startswith(('Madre:', 'GDR:', 'Profilo ordinario', 'Categoria')) and not cur['records']:
                cur['meta'].append(l)
            else:
                cur['notes'].append({'text': l, 'src_line': i + 1})
        else:
            fam['notes'].append({'text': l, 'src_line': i + 1})
    return families, lines_out, recs, groups

FAMS, SUBLINES, SUBRECS, GROUPS = parse_subs()
GROUP_BY_MACRO = {m: g for g in GROUPS for m in g['macros']}
LINE_BY_ID = {x['id']: x for x in SUBLINES}
FAM_BY_MACRO = {f['macro']: f for f in FAMS}

LETTER = re.compile(r'^(?:[A-Z][^|]*?\s\|\s)?([ABC])(?=[\s.:,;—/]|$)')
for r in SUBRECS:
    t = r['record_text']
    mm = re.match(r'^([ABC])(?:/([ABC]))?(?=[\s.:,;—]|$)', t)
    exp = STD_PATTERN[r['grade']]
    if mm:
        r['capability'] = mm.group(1)
        r['capability_source'] = 'explicit'
        if mm.group(2):
            r['capability_also'] = mm.group(2)
    else:
        r['capability'] = exp
        r['capability_source'] = 'inferred_standard_pattern'
    r['matches_standard_pattern'] = (r['capability'] == exp)
seen = set()
for r in SUBRECS:
    key = (r['line'], r['capability'])
    r['role'] = 'enhancement' if key in seen else 'introduction'
    seen.add(key)
    g = r['grade']
    r['cost_t'] = 1
    r['requirements'] = {'macro_operative_min': 10 + g, 'S_same_sub_min': 1 if g <= 5 else 2,
                         'main_talents_required': ['TAL-A-M%s-%02d' % (r['macro'][2:].zfill(3), k) for k in range(1, min(g, 5) + 1)],
                         'predecessors': ['%s-%02d' % (r['id'][:-3], k) for k in range(1, g)],
                         'sub_access_required': r['line']}
    r['pwr'] = 5
    # testo effettivo: record + definizione di capacità (linea o famiglia) per le introduzioni
    defs = []
    ln = LINE_BY_ID.get(r['line'])
    if r['role'] == 'introduction':
        if ln and r['capability'] in ln['capability_defs']:
            defs = [d['text'] for d in ln['capability_defs'][r['capability']]]
            r['capability_def_scope'] = 'line'
        elif r['capability'] in FAM_BY_MACRO[r['macro']]['capability_defs']:
            defs = [d['text'] for d in FAM_BY_MACRO[r['macro']]['capability_defs'][r['capability']]]
            r['capability_def_scope'] = 'family'
        elif r['capability'] in GROUP_BY_MACRO[r['macro']]['capability_defs']:
            defs = [d['text'] for d in GROUP_BY_MACRO[r['macro']]['capability_defs'][r['capability']]]
            r['capability_def_scope'] = 'group'
        else:
            r['capability_def_scope'] = 'record_only'
        # rinvio esplicito al profilo comune del gruppo
        if r['capability_def_scope'] in ('line', 'family', 'record_only') and \
                r['capability'] in GROUP_BY_MACRO[r['macro']]['capability_defs'] and \
                (not re.search(r'\d+\s+PM', ' '.join(defs) + r['record_text']) or
                 re.search(r'profilo %s comune' % r['capability'], ' '.join(defs))):
            defs = defs + [d['text'] for d in GROUP_BY_MACRO[r['macro']]['capability_defs'][r['capability']]]
            r['capability_def_scope'] += '+group'
    r['capability_def_text'] = ' '.join(defs) if defs else None
    eff = (r['record_text'] + ' ' + ' '.join(defs)).strip()
    nums = extract_numbers(r['record_text'] if r['role'] == 'enhancement' else eff)
    r['numbers'] = nums
    r.update(classify(eff, nums))
    # un potenziamento numerico puro ("A: +2 Target", "C: costo 2 PM") è deterministico come delta
    if r['role'] == 'enhancement' and r['determinism'] == 'non_quantified' and nums:
        r['determinism'] = 'deterministic'

dc = {}
for r in SUBRECS:
    dc[r['determinism']] = dc.get(r['determinism'], 0) + 1
write('sub_talents.json', {
    '_meta': {'source': 'LB1 V.7 (Sez. 02 righe %d-%d); requisiti V.6.1' % (V7 + 1, CH6_START),
              'count': len(SUBRECS), 'declared_count': 2008,
              'lines': len(SUBLINES), 'declared_lines': 251, 'families': len(FAMS),
              'determinism_estimate': dc,
              'note': ("capability: lettera A/B/C letta dal testo del record; se assente, dedotta dallo schema standard "
                       "I=A II=A III=B IV=B V=A VI=C VII=C VIII=C (capability_source). capability_def_text: definizione "
                       "della capacità (riga 'X — ...' o 'Profilo X — ...' della linea, oppure comune della famiglia). "
                       "numbers: grandezze citate (regex), per le introduzioni sul testo combinato. "
                       "Requisiti V.6.1: Macro operativa >= 10+Grado; S nella stessa Sub >= 1 (I-V) / 2 (VI-VIII); "
                       "Talenti principali I..min(Grado,5); predecessori locali; accesso alla Sub; 1 T; PWR 5.")},
    'groups': GROUPS,
    'families': [{k: v for k, v in f.items()} for f in FAMS],
    'lines': SUBLINES,
    'sub_talents': SUBRECS})

# ---------------------------------------------------------------------------
# rules.json: regole di acquisizione (tabelle V.2.1, V.6.1, V.5.3) parse dal testo
# ---------------------------------------------------------------------------
def table_after(header_prefix, start, stop, ncols):
    i = line_of(header_prefix, start)
    rows = []
    for j in range(i + 1, stop):
        l = L[j]
        if not l.strip():
            continue
        c = [x.strip() for x in l.split(' | ')]
        if len(c) != ncols:
            if rows:
                break
            continue
        rows.append(c + [j + 1])
    return rows

prog = table_after('Campi: Grado del Talento | Macro operativa minima', CH5_START, V3, 5)
abil = table_after('Campi: Abilità della linea | Potenziamenti', CH5_START, V3, 3)
loc = table_after('Campi: Grado locale | Macro operativa minima', V6, V7, 4)
rules = {
    '_meta': {'source': 'LB1 V.1, V.2, V.4.1, V.5.1, V.5.3, V.6.1, V.6.6, V.7', 'note':
              'Il Capitolo V non usa PExp: la valuta di acquisto è la concessione T (Talento), 1 T per voce/Grado. '
              'Le T si maturano secondo il Capitolo III.'},
    'currency': {'unit': 'T', 'cost_per_item': 1, 'source': 'V.1.2',
                 'unassigned_T': 'restano registrate con fonte e vincoli; non convertibili; non spendibili durante una prova',
                 'magic_T': 'conservano la destinazione magica'},
    'purchase_check_order': ['disponibilità concessione e vincoli fonte', 'Possesso e accessi', 'parametro e soglia',
                             'predecessori', 'condizioni ulteriori'],
    'requirement_parameters_V_1_3': {
        'main_talent': 'operative = min(permanent, CAP_attuale); CAP conserva i mezzi punti',
        'passive_1_pillar': 'valore biologico attuale',
        'passive_multi_pillar': 'media esatta (somma/n) senza arrotondamento',
        'lancio_access': 'CAP profilo Scuola + Grado personaggio + predecessore',
        'excluded': 'bonus al Target, Maestrie, modifiche dirette alle risorse; aumento biologico del Talento stesso'},
    'main_progression_V_2_1': [{'grade': roman(r[0]), 'macro_operative_min': int(r[1]), 'predecessors': r[2],
                                'cost': r[3], 't_cumulative': int(r[4]), 'src_line': r[5]} for r in prog],
    'abilities_split_V_2_2': [{'abilities': int(r[0]), 'enhancements': int(r[1]), 'total': int(r[2]), 'src_line': r[3]} for r in abil],
    'local_progression_V_6_1': [{'grade': roman(r[0]), 'macro_operative_min': int(r[1]), 'S_same_sub': int(r[2]),
                                 'main_talents': r[3], 'src_line': r[4]} for r in loc],
    'local_line_totals': {'purchases': 8, 'T_with_main': 13, 'pwr_line': 40, 'pwr_with_main': 65},
    'a_standard_V_2_8': {'pm': 1, 'ap': 'della procedura', 'target': 1, 'tests_assisted': 1,
                         'duration': 'fino alla risoluzione'},
    'frequency_V_2_6': 'ogni abilità 1/round (attività estese: 1/fase distinta); i tentativi falliti contano',
    'one_capability_per_execution_V_2_3': True,
    'pwr': {'main_grade': 5, 'sub_grade': 5, 'passive': 'contributo effetto (Cap. IX), nessuna quota fissa'},
    'catalog_totals_V_6_6': {'main': 265, 'passive_single': 21, 'passive_branched': 18, 'lancio_access': 56,
                             'hyb_schools': 42, 'hyb_elemental': 12, 'subelements': 12, 'specialist': 5,
                             'h_sources': 3, 'total_main': 434, 'successors': 48, 'total_with_successors': 482},
    'lancio_matrix_V_5_3': MAG['lancio_matrix'],
}
write('rules.json', rules)
print('main', len(MAIN), 'lines', len(MAIN_LINES), '| passives', len(P_SINGLE), len(P_BRANCH),
      '| magic', {k: len(v) for k, v in MAG.items()}, '| subs', len(SUBRECS), 'lines', len(SUBLINES),
      'fams', len(FAMS), '| macros_ref', len(MACROS_REF), 'subs_ref', len(SUBS_REF))
print('det main', det_counts, 'det subs', dc)
