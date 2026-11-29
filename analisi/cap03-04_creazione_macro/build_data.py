#!/usr/bin/env python3
"""Estrae i dati dei Capitoli III e IV di LB1 dal testo plain e scrive data/*.json.
Uso: python3 -I build_data.py <file_sezione_01.txt>
"""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap03-04_creazione_macro')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import json, re, sys, os

SRC = sys.argv[1]
OUT = DATA_DIR
os.makedirs(OUT, exist_ok=True)
L = open(SRC, encoding='utf-8').read().split('\n')
SRCNAME = os.path.basename(SRC)

def line(n):  # 1-based
    return L[n - 1]

def find(pattern, start=1, end=None):
    end = end or len(L)
    rx = re.compile(pattern)
    for i in range(start, end + 1):
        if rx.search(L[i - 1]):
            return i
    raise ValueError(pattern)

def nonempty(a, b):
    return [(i, L[i - 1]) for i in range(a, b + 1) if L[i - 1].strip()]

def dump(name, obj):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)

PILLARS = ['STR', 'COO', 'TAG', 'VIT', 'FAT', 'INT', 'EGO', 'CAR', 'COG']
ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI',
         'XVII', 'XVIII', 'XIX', 'XX', 'XXI', 'XXII', 'XXIII', 'XXIV', 'XXV', 'XXVI', 'XXVII', 'XXVIII', 'XXIX',
         'XXX', 'XXXI', 'XXXII', 'XXXIII']

def num(s):
    return float(s.replace('.', '').replace(',', '.')) if ',' in s else int(s.replace('.', ''))

# ---------------------------------------------------------------- Origini / Background / Religioni
def parse_sources(prefix, a, b, censo=False):
    recs = []
    for i, t in nonempty(a, b):
        if t.startswith(prefix + '-'):
            p = [x.strip() for x in t.split(' | ')]
            r = {'id': p[0], 'name': p[1], 'fixed': p[2], 'pool': [x.strip() for x in p[3].split(',')], 'line': i}
            if censo:
                m = re.match(r'(CEN-\d+) (.+)', p[4])
                r['censo'] = {'id': m.group(1), 'name': m.group(2)}
            recs.append(r)
    return recs

a = find(r'^III\.1\.3 Origine'); b = find(r'^III\.1\.4 ')
origins = parse_sources('OR', a, b)
dump('origins.json', {'_meta': {'source': 'LB1 III.1.3 (%s r.%d-%d)' % (SRCNAME, a, b), 'count': len(origins),
     'declared_count': 16, 'notes': 'fixed = Macro fissa; pool = 4 Macro fra cui sceglierne una. Ordine applicazione e sostituzioni: III.1.6.'},
     'records': origins})
a = find(r'^III\.1\.4 '); b = find(r'^III\.1\.5 ')
bgs = parse_sources('BG', a, b, censo=True)
dump('backgrounds.json', {'_meta': {'source': 'LB1 III.1.4 (%s r.%d-%d)' % (SRCNAME, a, b), 'count': len(bgs),
     'declared_count': 16, 'notes': 'Ogni BG concede anche KIT-BG, oggetto personale e denaro del Censo (contenuti/importi nel Cap. VIII, fuori ambito). Censo CEN-01..08.'},
     'records': bgs})
a = find(r'^III\.1\.5 '); b = find(r'^III\.1\.6 ')
rds = parse_sources('RD', a, b)
dump('religions.json', {'_meta': {'source': 'LB1 III.1.5 (%s r.%d-%d)' % (SRCNAME, a, b), 'count': len(rds),
     'declared_count': 16, 'notes': 'Alla creazione annotare principio, limite, tensione (allineamento narrativo, nessuna scala numerica).'},
     'records': rds})

# ---------------------------------------------------------------- Macro + SC
a = find(r'^IV\.3 Catalogo'); b = find(r'^IV\.4 Catalogo')
macros, scs = [], []
cur = None
rows = nonempty(a, b)
for k, (i, t) in enumerate(rows):
    if t.startswith('Categoria:'):
        name_line = rows[k - 1][1]
        m = re.match(r'(M-\d+) (.+)', name_line)
        f = dict(x.split(': ', 1) for x in t.split(' | '))
        node = [x.strip() for x in f['Nodo'].split('+')]
        pre = f['Prerequisito'].strip()
        if pre == 'Root':
            prereq = {'type': 'root', 'any_of': []}
        else:
            prereq = {'type': 'or', 'any_of': [x.strip() for x in pre.split(' OR ')]}
        cur = {'id': m.group(1), 'num': int(m.group(1)[2:]), 'name': m.group(2),
               'category': {'Generale': 'general', 'Combattimento': 'combat'}[f['Categoria']],
               'polo': int(f['Polo']), 'node': node, 'prerequisite': prereq,
               'declared_sc_count': int(f['Sub-Competenze']), 'boundary': '', 'raccordo': '', 'notes': [], 'line': i - 2}
        macros.append(cur)
        continue
    if cur is None:
        continue
    if re.match(r'^M-\d+ ', t) and k + 1 < len(rows) and rows[k + 1][1].startswith('Categoria:'):
        continue
    if t.startswith('IV.3.') or t.startswith('IV.4'):
        continue
    if t.startswith('SC-M'):
        p = [x.strip() for x in t.split(' | ')]
        m = re.match(r'(SC-M(\d{3})-(\d{2})) (.+)', p[0])
        scope = p[1].replace('Ambito: ', '', 1)
        gdr = [g.strip() for g in p[2].replace('GDR: ', '', 1).split(';')]
        scs.append({'id': m.group(1), 'mother': 'M-%d' % int(m.group(2)), 'index': int(m.group(3)),
                    'name': m.group(4), 'scope': scope, 'gdr': gdr, 'line': i})
        continue
    if t.startswith('Raccordo'):
        cur['raccordo'] = t
    elif not cur['boundary'] and not any(s['mother'] == cur['id'] for s in scs):
        cur['boundary'] = t
    else:
        cur['notes'].append(t)
for mc in macros:
    mc['sc_ids'] = [s['id'] for s in scs if s['mother'] == mc['id']]

# Lanci
a4 = find(r'^IV\.4\.1 '); b4 = find(r'^IV\.4\.2 ')
lanci = []
for i, t in nonempty(a4, b4):
    m = re.match(r'(M-MGK(\d)) (Lancio [IVX]+) \| Predecessore: (.+)', t)
    if m:
        pred = m.group(4).strip()
        lanci.append({'id': m.group(1), 'level': int(m.group(2)), 'name': m.group(3), 'category': 'lancio', 'polo': 5,
                      'node': 'school', 'predecessor': None if pred == 'Nessuno' else pred, 'line': i})
# finestre III.4.4
a5 = find(r'^III\.4\.4 '); b5 = find(r'^III\.5 ')
for i, t in nonempty(a5, b5):
    p = [x.strip() for x in t.split(' | ')]
    if len(p) == 4 and p[0] in ROMAN[:8] and p[1] in ROMAN:
        lv = ROMAN.index(p[0]) + 1
        rec = lanci[lv - 1]
        rec['min_grade'] = p[1]; rec['min_grade_num'] = ROMAN.index(p[1]) + 1
        rec['cap_threshold'] = int(p[2]); rec['window_predecessor_text'] = p[3]
# Scuole II.1.4
schools = []
for i, t in nonempty(find(r'^II\.1\.4 '), find(r'^II\.1\.5 ')):
    m = re.match(r'(SCU-0\d) (.+?) \| A: (\w+) \| B: (\w+) \| C: (\w+)', t)
    if m:
        schools.append({'id': m.group(1), 'name': m.group(2), 'A': m.group(3), 'B': m.group(4), 'C': m.group(5), 'line': i})

dump('macros.json', {'_meta': {'source': 'LB1 IV intro, IV.3.1-IV.3.5 (%s r.%d-%d); Lanci IV.4.1' % (SRCNAME, a, b),
     'count': len(macros) + len(lanci), 'count_ordinary': len(macros), 'count_lanci': len(lanci),
     'declared': {'total': 61, 'general': 44, 'combat': 9, 'lanci': 8, 'ordinary': 53, 'roots': 49, 'or_destinations': 4},
     'notes': 'CAP ordinario = (A+B)/2 senza arrotondamento (II.1.3). node = coppia biologica. prerequisite.type root|or. '
              'boundary = confine operativo (prima riga descrittiva); raccordo = impieghi nominati dei Talenti (Cap. V); '
              'Lanci: nodo della Scuola (II.1.4), CAP floor((A+B)/2) per I-VII, min(18, floor((A+B+C)/3)+2) per VIII. '
              'tipo: category general|combat|lancio.'},
     'ordinary': macros, 'lanci': lanci})
dump('sub_competenze.json', {'_meta': {'source': 'LB1 IV.3 (%s r.%d-%d)' % (SRCNAME, a, b), 'count': len(scs),
     'declared_count': 251, 'notes': 'id SC-Mxxx-yy: madre M-xxx, destinazione yy. scope = campo Ambito; gdr = etichette funzionali (Cap. IX). '
     'La prova usa valore operativo e CAP della madre (IV.1.2).'}, 'records': scs})

modes = []
for i, t in nonempty(find(r'^IV\.4\.2 '), find(r'^IV\.4\.3 ')):
    for nm in ['Emissione diretta', 'Incantamento e imbuizione', 'Rituale', 'Attivazione di supporti magici', 'Interazione con effetti magici']:
        if nm + ' —' in t:
            seg = t.split(nm + ' —', 1)[1]
            seg = re.split(r'(?<=\.) (?=[A-Z][a-zà-ù ]+ —)', seg)[0].strip()
            modes.append({'name': nm, 'text': seg})
dump('lanci.json', {'_meta': {'source': 'LB1 IV.4.1-IV.4.3, III.4.4, II.1.4', 'count': len(lanci), 'declared_count': 8,
     'notes': 'Accesso tramite Talento TAL-LAN-SCUxx-0n (Cap. V/VII), non richiede R. Architetture I-IV: fino a Lancio V; V: fino a VIII. '
              'VIII richiede A+B>=34 (predecessore VII) e A+B+C>=48.'},
     'lanci': lanci, 'schools': schools, 'procedural_modes': modes,
     'cap_formulas': {'I-VII': 'floor((A+B)/2)', 'VIII': 'min(18, floor((A+B+C)/3) + 2)'},
     'architecture_limits': {'I-IV': {'max_lancio': 5, 'school_capabilities': False}, 'V': {'max_lancio': 8, 'school_capabilities': True}}})

# ---------------------------------------------------------------- incidenza Pilastri IV.5.2
inc = {}
for i, t in nonempty(find(r'^IV\.5\.2 '), find(r'^IV\.6 ')):
    m = re.match(r'^(STR|COO|TAG|VIT|FAT|INT|EGO|CAR|COG) \| (.+)', t)
    if m:
        vals = re.findall(r'(Polo \d|Totale): (\d+)', m.group(2))
        inc[m.group(1)] = {k.replace('Polo ', 'polo_').lower(): int(v) for k, v in vals}
dump('pillar_incidence.json', {'_meta': {'source': 'LB1 IV.5.2', 'count': len(inc), 'declared': {'distinct_pairs': 25, 'presences': 106},
     'notes': 'Conteggio presenze di ciascun Pilastro nei nodi delle 53 Macro ordinarie, per Polo.'}, 'table': inc})

# ---------------------------------------------------------------- progressione
def parse_grants(s):
    s = s.strip()
    if s in ('—', '-', ''):
        return {}
    g = {}
    for tok in s.replace(';', ' ').split():
        m = re.match(r'^(P3\+1|PF\+\d|PS\+\d|PM\+\d|AP\+\d|[A-Za-z]+?)(\d*)$', tok)
        if not m:
            g.setdefault('_raw', []).append(tok); continue
        k, n = m.group(1), m.group(2)
        if '+' in k:
            base, v = k.split('+'); g[base + '+'] = g.get(base + '+', 0) + int(v); continue
        g[k] = g.get(k, 0) + (int(n) if n else 1)
    return g

grades = []
a = find(r'^Costi e soglie cumulative'); b = find(r'^III\.3\.2 ')
for i, t in nonempty(a, b):
    p = [x.strip() for x in t.split(' | ')]
    if len(p) == 3 and p[0] in ROMAN:
        grades.append({'grade': p[0], 'n': ROMAN.index(p[0]) + 1, 'cost': num(p[1]), 'cumulative': num(p[2]), 'line': i})
bands = []
for i, t in nonempty(find(r'^III\.3\.1 '), a):
    p = [x.strip() for x in t.split(' | ')]
    if len(p) == 3 and re.match(r'^[IVX]+–[IVX]+$', p[0]):
        lo, hi = p[0].split('–'); bands.append({'grades': p[0], 'from': ROMAN.index(lo) + 1, 'to': ROMAN.index(hi) + 1,
                                                  'cost_per_grade': num(p[1]), 'band_total': num(p[2])})
    if len(p) == 3 and p[0] == 'Totale':
        bands_total = num(p[2])
tiers = [{'name': 'Principiante', 'from': 1, 'to': 11}, {'name': 'Intermedio', 'from': 12, 'to': 22}, {'name': 'Avanzato', 'from': 23, 'to': 33}]

a = find(r'^III\.4\.2 '); b = find(r'^III\.4\.3 ')
mat14 = []
tot_pub, tot_post = {}, {}
section = None
for i, t in nonempty(a, b):
    p = [x.strip() for x in t.split(' | ')]
    if t.startswith('Totali nominali'):
        section = 'tot'; continue
    if t.startswith('Concessioni di Classe successive'):
        section = 'post'; continue
    if section is None and len(p) == 6 and p[0] in ROMAN:
        mat14.append({'grade': p[0], 'n': ROMAN.index(p[0]) + 1, 'I': parse_grants(p[1]), 'II': parse_grants(p[2]),
                      'III': parse_grants(p[3]), 'IV': parse_grants(p[4]), 'U': 0 if p[5] == '—' else int(p[5]), 'line': i})
    if section == 'tot' and len(p) == 10 and p[0] in ('I', 'II', 'III', 'IV'):
        tot_pub[p[0]] = dict(zip(['P', 'T', 'M', 'R', 'G', 'S', 'H', 'total_class', 'U'], map(int, p[1:])))
    if section == 'post' and len(p) == 8 and p[0] in ('I', 'II', 'III', 'IV'):
        tot_post[p[0]] = dict(zip(['P', 'T', 'M', 'R', 'G', 'S', 'H'], map(int, p[1:])))

a = find(r'^III\.4\.3 '); b = find(r'^III\.4\.4 ')
mat5 = []; tot5 = {}
for i, t in nonempty(a, b):
    p = [x.strip() for x in t.split(' | ')]
    if len(p) == 4 and p[0] in ROMAN:
        school = p[2]
        sg = {}
        if school != '—':
            for part in school.split(';'):
                part = part.strip()
                if part.startswith('T iniziale'):
                    sg['T_initial_ref'] = 1
                elif part.startswith('T-L'):
                    sg['T_Ln'] = part[2:]
                elif part.startswith('Sc'):
                    sg['Sc'] = int(part[2:] or 1)
                elif part.startswith('P3+'):
                    sg['P3'] = int(part[3:])
        spells = {}
        if p[3] != '—':
            m = re.match(r'G(\d+) vincolati', p[3]); spells['G_bound'] = int(m.group(1))
        mat5.append({'grade': p[0], 'n': ROMAN.index(p[0]) + 1, 'class': parse_grants(p[1]), 'school': sg, 'spells': spells, 'line': i})
    if len(p) == 9 and p[0] in ('Classe', 'Scuola', 'Incantesimi', 'Totale'):
        tot5[p[0]] = dict(zip(['P', 'T', 'M', 'G_generic', 'Sc', 'P3', 'G_bound', 'autonomous'], map(int, p[1:])))

dossier = []
for i, t in nonempty(find(r'^III\.3\.5 '), find(r'^III\.3\.6 ')):
    m = re.match(r'^(Breve|Medio|Lungo) — (.+?) segmenti \| (\d+) PExp \| (\d+) PExp \| (\d+) PExp', t)
    if m:
        segs = [int(x) for x in re.findall(r'\d+', m.group(2))]
        dossier.append({'length': m.group(1), 'segments': segs, 'low': int(m.group(3)), 'medium': int(m.group(4)), 'high': int(m.group(5))})

legend = []
for i, t in nonempty(find(r'^III\.3\.2 '), find(r'^P e M$', find(r'^III\.3\.2 '))):
    p = [x.strip() for x in t.split(' | ')]
    if len(p) == 2 and not t.startswith('Campi'):
        legend.append({'symbol': p[0], 'meaning': p[1]})

dump('progression.json', {'_meta': {'source': 'LB1 III.3.1-III.3.7, III.4.1-III.4.4', 'count': len(grades), 'declared_count': 33,
     'declared_total_pexp': 20000,
     'notes': 'cumulative = PExp spesi negli avanzamenti per raggiungere il Grado. Matrici: grant per Grado (solo quella riga). '
              'Riga I gia compresa nel pacchetto di creazione (non si riaccredita). U interpretate tramite la Sottoclasse (subclasses.json).'},
     'tiers': tiers, 'bands': bands, 'bands_total': bands_total, 'grades': grades, 'legend': legend,
     'matrix_I_IV': mat14, 'matrix_I_IV_published_totals': tot_pub, 'matrix_I_IV_published_post_creation': tot_post,
     'matrix_V': mat5, 'matrix_V_published_totals': tot5,
     'lancio_windows': [{k: l[k] for k in ('id', 'level', 'min_grade', 'min_grade_num', 'cap_threshold', 'window_predecessor_text')} for l in lanci],
     'dossier_rewards': {'table': dossier, 'gm_personal_bonus_max': 40, 'natural_critical_bonus': 15,
                         'natural_critical_limit': 'una volta per PG, per destinazione (ID SC/Sub-Qualita o ID Macro), per Scena',
                         'legacy_scale_500_multiplier': 40},
     'migration': {'scale_500': 'x40', 'scale_30000': 'floor(x*2/3)', 'scale_20000': 'invariato',
                   'example': {'old_total': 15000, 'old_scale': 30000, 'converted': 10000, 'reached_grade': 'XXI', 'cumulative': 9600, 'residual': 400}},
     'advancement_order': [
         'Acquistare il nuovo Grado e registrare le concessioni maturate',
         'Applicare aumenti dei Pilastri (inclusi Sottoclasse e P3)',
         'Ricalcolare CAP, indici e parametri derivati',
         'Applicare la parte legalmente spendibile della riserva iniziale Macro',
         'Applicare M maturati o in attesa',
         'Completare altri acquisti e benefici locali in ordine di predecessori',
         'Applicare modificatori diretti; aggiornare Massimi, Correnti, repertorio, PWR, registri',
         'Annotare concessioni ancora disponibili con la fonte']})

# ---------------------------------------------------------------- Sottoclassi
a = find(r'^III\.5\.2 '); b = find(r'^III\.5\.4 ')
paths, modules = [], []
for i, t in nonempty(a, b):
    p = [x.strip() for x in t.split(' | ')]
    if len(p) == 6 and p[0] in ('I', 'II', 'III'):
        boxes = []
        for s in p[2:]:
            g = {}
            for part in [x.strip() for x in s.split(',')]:
                mu = re.match(r'^(\d+) us[oi]$', part)
                if mu:
                    g['uso'] = g.get('uso', 0) + int(mu.group(1)); continue
                for k, v in parse_grants(part).items():
                    g[k] = g.get(k, 0) + v
            boxes.append(g)
        paths.append({'architecture': p[0], 'name': p[1], 'boxes': dict(zip(['I', 'XI', 'XXII', 'XXXIII'], boxes)),
                      'requires_lancio_I': p[1] in ('Guerriero Mago', 'Iniziato alla Magia', 'Aspirante esoterico'), 'line': i})
    if len(p) == 7 and p[0] in 'ABCDE':
        units = []
        for s in p[2:]:
            mu = re.match(r'^(\d+) us[oi]$', s)
            units.append({'uso': int(mu.group(1))} if mu else parse_grants(s))
        modules.append({'id': p[0], 'name': p[1], 'units': units, 'requires_lancio_I': p[0] == 'E', 'line': i})
dump('subclasses.json', {'_meta': {'source': 'LB1 III.5.1-III.5.4', 'count': len(paths) + len(modules),
     'declared': {'paths': 7, 'modules': 5, 'units_per_path': 10},
     'notes': 'Chiavi: P/M/T/G/H/S/CR = unita; PF+/PS+/PM+/AP+ = punti diretti al Massimo/budget; uso = incremento capacita Erudizione. '
              'Ogni punto diretto conta come 1 unita nominale (verificato: totale 10 per percorso). Architettura V: Sottoclasse = Scuola (no U).'},
     'u_grades': ['I', 'XI', 'XXII', 'XXXIII'],
     'module_schedule': {'I': [[1, 1], [2, 1]], 'XI': [[1, 2], [1, 3], [2, 2]], 'XXII': [[1, 4], [2, 3], [2, 4]], 'XXXIII': [[1, 5], [2, 5]]},
     'module_schedule_notes': '[modulo(1=primo alfabetico, 2=secondo), unita]',
     'paths': paths, 'modules': modules})

# ---------------------------------------------------------------- Tag di ruolo
tags = []
for i, t in nonempty(find(r'^III\.2\.3 '), find(r'^III\.3 Risorse')):
    p = [x.strip() for x in t.split(' | ')]
    if p[0].startswith('TAG-R'):
        tags.append({'id': p[0], 'pair': [x.strip() for x in p[1].split(' / ')], 'methods_text': p[2],
                     'macros': sorted(set(re.findall(r'M-\d+', p[2])), key=lambda x: int(x[2:]))})
dump('role_tags.json', {'_meta': {'source': 'LB1 III.2.3', 'count': len(tags), 'notes': 'Tag descrittivi: non concedono capacita, bonus o accessi. Max 2 Definizioni GDR complessive.'},
     'records': tags})

# ---------------------------------------------------------------- Archetipi
a = find(r'^III\.2\.2 '); b = find(r'^III\.2\.3 ')
starts = [i for i, t in nonempty(a, b) if re.match(r'^BO-\d\d ', t)]
starts.append(b)
arches = []
for si in range(len(starts) - 1):
    blk = nonempty(starts[si], starts[si + 1] - 1)
    hid, hname = re.match(r'^(BO-\d\d) (.+)', blk[0][1]).groups()
    r = {'id': hid, 'name': hname, 'line': blk[0][0], 'notes': []}
    for i, t in blk[1:]:
        if t.startswith('Architettura:'):
            m = re.match(r'Architettura: ([IV]+|una scelta fra I–V)\.?\s*(?:Orientamento(?: iniziale)?: (.+?)\.)?$', t)
            r['architecture'] = m.group(1)
            if m.group(2):
                r['orientation'] = [x.strip() for x in m.group(2).split(' / ')]
                r['orientation_initial'] = 'Orientamento iniziale' in t
        elif t.startswith('Pilastri:') and '/' in t and re.search(r'\d', t):
            vals = [int(x) for x in t.split(':')[1].strip().rstrip('.').split('/')]
            r['pillars'] = vals
        elif t.startswith('Professionali:'):
            r['professional'] = [{'id': m[0], 'value': int(m[1])} for m in re.findall(r'(M-(?:\d+|MGK\d))=(\d+)', t)]
        elif t.startswith('Fonti:'):
            srcs = []
            for m in re.finditer(r'((?:OR|BG|RD)-\d\d), (M-\d+)=(\d+) e (M-\d+)=(\d+)', t):
                srcs.append({'source': m.group(1), 'macros': [{'id': m.group(2), 'value': int(m.group(3))}, {'id': m.group(4), 'value': int(m.group(5))}]})
            r['sources'] = srcs
        elif t.startswith('Talento:'):
            m = re.match(r'Talento: (\S+?)\. (Sottoclasse|Scuola): (.+?)\.?$', t)
            r['talent'] = m.group(1)
            if m.group(2) == 'Sottoclasse':
                r['subclass'] = m.group(3)
            else:
                sm = re.match(r'(SCU-0\d), (.+)', m.group(3)); r['school'] = sm.group(1); r['school_name'] = sm.group(2)
        elif t.startswith('Scuola di riferimento:'):
            r['school_reference'] = t.split(':', 1)[1].strip().rstrip('.')
        elif t.startswith('Capacità iniziali:'):
            r['school_capabilities'] = re.findall(r'CAP-SCU\d\d-\d\d-\d', t)
        elif t.startswith('Sei accessi |'):
            items = []
            for part in t.split('|', 1)[1].split(';'):
                ids = re.findall(r'SC-M\d{3}-\d{2}', part)
                items.append({'options': ids, 'choice': len(ids) > 1, 'text': part.strip()})
            r['initial_accesses'] = items
        elif t.startswith('Incantesim'):
            r['spells'] = [{'spell': m[0], 'base_subquality': m[1]} for m in re.findall(r'(INC-[A-Z]+-[A-Z]+-\d\d) / (INC-[A-Z]+-[A-Z]+-SC\d\d)', t)]
            r['spells_text'] = t
        elif t.startswith('Parametri iniziali'):
            m = re.search(r'PF / PS / PM / AP: (\d+) / (\d+) / (\d+) / (\d+) \| Iniziativa: (\d+) \| Movimento: (\d+) m/round \| Carico: (\d+) kg \| Crediti residui: ([\d.,]+) Cr', t)
            r['published_params'] = {'PF': int(m.group(1)), 'PS': int(m.group(2)), 'PM': int(m.group(3)), 'AP': int(m.group(4)),
                                     'initiative': int(m.group(5)), 'movement': int(m.group(6)), 'load_kg': int(m.group(7)),
                                     'credits_residual': float(m.group(8).replace('.', '').replace(',', '.'))}
        elif t.startswith('Acquisto iniziale:') or t.startswith('Concessione del Talento:') or t.startswith('Supporto:'):
            r.setdefault('extra_acquisitions', []).append(t)
        else:
            r['notes'].append(t)
    if 'pillars' in r:
        r['pillars_named'] = dict(zip(PILLARS, r['pillars']))
    arches.append(r)
dump('archetypes.json', {'_meta': {'source': 'LB1 III.2.1-III.2.2 (%s r.%d-%d)' % (SRCNAME, a, b), 'count': len(arches),
     'declared_count': 26, 'declared_prefab': 25,
     'notes': 'pillars in ordine STR/COO/TAG/VIT/FAT/INT/EGO/CAR/COG. professional = 6 Macro professionali con valore permanente; '
              'sources = coppie Origine/Background/Religione. initial_accesses: options>1 = un solo accesso a scelta. '
              'published_params comprendono benefici di Talento e Sottoclasse (III.2.2 nota finale). BO-26 = Custom (procedura III.1.7).'},
     'records': arches})

# ---------------------------------------------------------------- Regole di creazione
dump('creation_rules.json', {'_meta': {'source': 'LB1 III.1.1-III.1.9, III.2.1, II.1.2-II.1.3', 'count': 1, 'notes': 'Vincoli deterministici della creazione.'},
    'start_grade': 'I',
    'pillars': {'order': PILLARS, 'base': 7, 'increases_P': 18, 'max_at_creation': 11, 'sum_at_creation_before_subclass': 81, 'biological_limit': 18},
    'macros': {'count': 12, 'professional': 6, 'from_sources': 6, 'base_permanent': 7, 'increases_M': 32, 'max_at_creation': 11,
               'cap_rule': 'value <= (A+B)/2 (mezzi punti conservati, valore intero)', 'expected_value_sum': 12 * 7 + 32,
               'unassignable_M': 'riserva iniziale (destinazioni = 12 Macro iniziali, tetto 11 anche dopo la creazione)'},
    'sources_order': ['Archetipo', 'Origine', 'Background', 'Religione/Dogma'],
    'source_grant': {'macros': 2, 'composition': '1 fissa + 1 scelta dal pool',
                     'substitution_steps': ['Applicare la fissa', 'Se fissa gia posseduta: sostituirla con una Macro legale del pool',
                                            'Scegliere dal pool una seconda Macro distinta e legale',
                                            'Se il pool non basta: Macro legali nei Poli rappresentati da fissa e pool della fonte',
                                            'Se ancora impossibile: cambiare fonte dello stesso tipo']},
    'dependent_macros': {'M-17': ['M-13', 'M-16'], 'M-28': ['M-5', 'M-26'], 'M-34': ['M-32', 'M-33'], 'M-36': ['M-25', 'M-32']},
    'initial_accesses': {'count': 6, 'distinct': True, 'consume_marker': False, 'min_mother_operational': None,
                         'notes': 'Anche con madre operativa < 10; una puo andare a Sub-Qualita magica ulteriore se Lancio I + incantesimo noto.'},
    'initial_talent': {'count': 1},
    'subclass': {'I-III': '1 percorso della propria Architettura', 'IV': '2 moduli distinti', 'V': '1 Scuola primaria'},
    'lancio_at_creation': 'Lancio I autorizzato dal Talento occupa una delle 6 posizioni professionali; riceve M dal budget 32',
    'start_resources': {'PF_PS_PM': 'pieni al Massimo', 'AP': 'primo budget assegnato una volta (Cap. VI)', 'reputation': 0, 'PC': 0},
    'creation_procedure': ['Scegliere BO-01..BO-25 o BO-26 Custom e registrare Architettura',
                           'Assegnare 9 Pilastri e 6 Macro professionali (prerequisiti)',
                           'Applicare Origine, Background, Religione/Dogma in ordine',
                           'Distribuire 32 M fra le 12 Macro entro CAP e massimo 11',
                           'Scegliere 6 accessi SC iniziali',
                           'Acquisire Talento iniziale e Sottoclasse legale (V: Scuola + concessioni iniziali Scuola/Incantesimi)',
                           'Applicare una volta i benefici iniziali della Sottoclasse (registrare quelli senza destinazione)',
                           'Registrare dotazione, oggetto personale, kit BG, denaro',
                           'Calcolare risorse e derivati; Definizioni GDR; controllo scheda'],
    'marker_purchases': {'new_macro': {'cost': {'R': 1}, 'conditions': 'prerequisiti, CAP>=7, non posseduta', 'value': 7},
                         'new_sc': {'cost': {'R': 2}, 'conditions': 'madre posseduta e operativa >=10'},
                         'spell_base_subquality': {'cost': 'incluso nel primo elemento (1 G)'},
                         'extra_subquality': {'cost': {'G_generic': 2}},
                         'training_time_h': 8, 'min_block_h': 1, 'max_per_interval': 1,
                         'g_generic_alt': '+1 a Macro posseduta se immediatamente legale'},
    'operational_value': {'without_possession': 'min(6, CAP attuale)', 'with_possession': 'min(permanente, CAP attuale)'},
    'talent_macro_line_thresholds': {'macro_talent_grades_I_V': [11, 12, 13, 14, 15], 'sub_talent_grades_I_VIII': [11, 12, 13, 14, 15, 16, 17, 18]},
    'mastery': {'S_per_sc_max': 2, 'sc_with_mastery_per_macro_max': 3, 'S1': 'Vantaggio I', 'S2': 'Vantaggio II complessivo'},
    'critical_expansion': {'requires_S': 1, 'max_per_destination': 2, 'ranges': {'0': [3], '1': [3, 4], '2': [3, 4, 5]}, 'fumble': 18},
    'erudition': {'reroll_failed_ordinary_test': True, 'max_per_test': 1, 'refresh_hours': 24, 'fumble_rerollable': False, 'pool': 'comune a tutti gli ambiti'}})

print('macros', len(macros), 'lanci', len(lanci), 'sc', len(scs), 'arch', len(arches), 'grades', len(grades),
      'mat14', len(mat14), 'mat5', len(mat5), 'paths', len(paths), 'modules', len(modules), 'tags', len(tags), 'modes', len(modes))

# ---------------------------------------------------------------- Riferimenti esterni (Cap. II scale; V, VII, VIII, IX per ricalcoli)
scales = {}
for key in ('PF', 'PS', 'PM', 'AP'):
    pts = []
    for i, t in nonempty(find(r'^II\.2\.2 '), find(r'^II\.3 ')):
        if t.startswith(key + ' Base |'):
            for x, y in re.findall(r'Indice ([\d,]+) → (\d+)', t):
                pts.append([float(x.replace(',', '.')), int(y)])
            if '0 < indice < 0,5 → 1' in t:
                pts.insert(0, [0.0001, 1])
    scales[key] = sorted(pts)
scales_meta = {'PF': {'index': '(STR+VIT+TAG)/2', 'base_max': 30, 'cap_total': 60},
               'PS': {'index': '(EGO+CAR)/2', 'base_max': 25, 'cap_total': 30},
               'PM': {'index': 'FAT/2+2', 'base_max': 15, 'cap_total': 25},
               'AP': {'index': '(COG+INT+COO)/8', 'base_max': 9, 'cap_total': 15}}
GDR_BASE = ['DPS', 'Nuker', 'Tank', 'Guardian / Guardiano', 'Grid Controller / Ground Controller', 'Controller', 'Nerfer / Debuffer', 'Disrupter',
            'Healer', 'Cleanser', 'Buffer', 'Resource Support', 'Scout', 'Rilevatore', 'Ricercatore', 'Repertatore', 'Intervistatore', 'Analista',
            'Esperto / Erudito', 'Decifratore', 'Profilatore', 'Verificatore / Autenticatore', 'Archivista', 'Coordinatore d’indagine',
            'Controinvestigatore', 'Comunicatore', 'Lettore sociale / Empatico', 'Connettore', 'Performer', 'Persuasore', 'Negozziatore', 'Mediatore',
            'Ingannatore', 'Intimidatore', 'Comandante', 'Risoluto', 'Sostenitore sociale', 'Diagnosta', 'Progettista', 'Fabbricatore / Artigiano',
            'Integratore / Assemblatore', 'Riparatore', 'Manutentore / Calibratore', 'Curatore / Operatore sanitario', 'Smontatore / Recuperatore',
            'Operatore', 'Specialista d’accesso', 'Sabotatore', 'Disinnescatore / Neutralizzatore', 'Navigatore', 'Esploratore / Scout',
            'Tracciatore / Tracker', 'Apripista / Pioniere', 'Conduttore / Pilota', 'Trasportatore / Carrier', 'Logista / Quartermaster',
            'Procacciatore / Forager', 'Allestitore di campo', 'Resistente ambientale', 'Soccorritore / Rescuer', 'Interdittore logistico']
GDR_COMPOUND = {'DPS fisico, magico, ranged, melee, tattico': 1, 'DPS Burst': 1, 'Tank fisico / Tank magico': 1, 'Buffer tattico / Buffer morale': 1,
                'Supporto magico': None, 'Bruiser': 2, 'Striker / Skirmisher': 1, 'Assassin': None, 'Summoner': None, 'Trapper': None,
                'Ritualista': 0, 'Demolitore': 1, 'Infiltrato / Impostore / Sottocopertura': None, 'Faccia / Face': None,
                'Diplomatico / Rappresentante': None, 'Oratore / Intrattenitore': None, 'Medico legale / Forense': None,
                'Medico / Tecnico sanitario': None, 'Sensitivo / Divinatore': None, 'Cacciatore d’Anomalie': None,
                'Sorvegliante / Sentinella / Watch': None, 'Investigatore / Detective': None,
                'Guida / Expedition Leader / Ranger / Survivalist': None, 'Sopravvissuto / Survivor': None, 'Supporto logistico': None}
dump('external_refs.json', {'_meta': {'source': 'Riferimenti fuori ambito usati per i ricalcoli: LB1 II.2 (scale), II.3-II.5 (formule), V (Talenti passivi, tabella r.1165-1199 Sez.02), '
                                      'VII (CAP-SCU, Sez.03 r.1073-1157), VIII (Censo r.2449-2463, FOC-MAG-01 r.2289 Sez.04), IX.10.10 (vocabolario GDR, Sez.05 r.1163-1403)',
                                      'count': 6, 'notes': 'Scale: coppie [indice_inizio_fascia, Base]; fascia valida fino a <+0,5. GDR_COMPOUND: posizioni occupate (2 = Bruiser = DPS+Tank; 0 = qualificatore; None = 1-2 secondo funzioni).'},
    'scales': scales, 'scales_meta': scales_meta,
    'derived_formulas': {'initiative': 'floor((COG+COO)/2)', 'movement_m_round': 'floor((COO+TAG)/4+2)', 'vs_kmh': '1+floor((COO+VIT)/4)',
                         'load_kg': 'floor(STR*TAG/4+15)', 'vision_m': 'floor((INT+COG)/2+1)', 'passive_perception': 'floor((INT+CAR+EGO+COG)/4)',
                         'knowledge_max': 'min(24, floor((FAT+INT+EGO+COG)/3))', 'spell': 'min(9, floor((FAT+INT+EGO+COG)/8))',
                         'rec_PF_4h': 'floor((VIT+STR)/6)', 'rec_PS_1h': 'floor((EGO+CAR)/6)', 'rec_PM_1h': 'floor((COG+FAT)/6)'},
    'passive_talents': {
        'TAL-P-STR-01': {'req': {'STR': 11}, 'effect': {'load_kg': 10}, 'text': '+10 kg al Carico personale'},
        'TAL-P-COO-01': {'req': {'COO': 11}, 'effect': {'movement': 1}, 'text': '+1 m al Movimento gratuito'},
        'TAL-P-TAG-01': {'req': {'TAG': 11}, 'effect': {'PF': 3}, 'text': '+3 al Massimo PF'},
        'TAL-P-VIT-01': {'req': {'VIT': 11}, 'effect': {'rec_PF_4h': 1}, 'text': '+1 PF a ogni recupero 4h'},
        'TAL-P-FAT-01': {'req': {'FAT': 11}, 'effect': {'PM': 2}, 'text': '+2 al Massimo PM'},
        'TAL-P-INT-01': {'req': {'INT': 11}, 'effect': {'knowledge_max': 1}, 'text': '+1 conoscenza massima'},
        'TAL-P-EGO-01': {'req': {'EGO': 11}, 'effect': {'PS': 2}, 'text': '+2 al Massimo PS'},
        'TAL-P-CAR-01': {'req': {'CAR': 11}, 'effect': {}, 'text': '+1 Percezione Passiva situazionale (segnali corporei)'},
        'TAL-P-COG-01': {'req': {'COG': 11}, 'effect': {'initiative': 1}, 'text': '+1 Iniziativa'},
        'TAL-P-INT-02': {'req': {'INT': 11}, 'effect': {}, 'text': '+1 Percezione Passiva situazionale (meccanismi)'}},
    'school_capabilities': {'CAP-SCU01-05-1': {'PM': 1}, 'CAP-SCU04-05-1': {'PM': 1}, 'CAP-SCU05-05-1': {'PM': 1},
                            'CAP-SCU01-01-1': {}, 'CAP-SCU04-01-1': {}, 'CAP-SCU05-01-1': {}},
    'censo_credits': {'CEN-01': 5.0, 'CEN-02': 15.0, 'CEN-03': 30.0, 'CEN-04': 60.0, 'CEN-05': 120.0, 'CEN-06': 240.0, 'CEN-07': 480.0, 'CEN-08': 960.0},
    'item_prices': {'FOC-MAG-01': 0.5},
    'gdr_vocabulary': GDR_BASE, 'gdr_compound_positions': GDR_COMPOUND})

# ---------------------------------------------------------------- IV.7.4-IV.7.6 destinazioni e conversioni
a = find(r'^IV\.7\.4 '); b = find(r'^IV\.7\.5 '); c = find(r'^IV\.7\.6 ')
dest, mats, conv, intel = [], [], [], []
for i, t in nonempty(a, b):
    p = [x.strip() for x in t.split(' | ')]
    if len(p) == 3:
        dest.append({'case': p[0], 'destination': p[1], 'note': p[2]})
    elif t.startswith('MAT-'):
        m = re.match(r'(MAT-\w+) — (.+?) \| (.+)', t); mats.append({'family': m.group(1), 'name': m.group(2), 'destination': m.group(3)})
for i, t in nonempty(b, c):
    m = re.match(r'(M-\d+) — (.+?) \| (.+)', t)
    if m:
        intel.append({'macro': m.group(1), 'name': m.group(2), 'use': m.group(3)})
for i, t in nonempty(c, len(L)):
    p = [x.strip() for x in t.split(' | ')]
    if len(p) == 2:
        conv.append({'legacy': p[0], 'new': p[1]})
dump('method_destinations.json', {'_meta': {'source': 'LB1 IV.7.4-IV.7.6', 'count': len(dest) + len(mats) + len(conv) + len(intel),
      'notes': 'Destinazioni obbligate dei metodi, famiglie di materiali (M-23), Macro informative sui nemici, conversione ambiti precedenti.'},
      'method_destinations': dest, 'material_families': mats, 'enemy_info_macros': intel, 'legacy_conversions': conv})
print('scales', {k: len(v) for k, v in scales.items()}, 'dest', len(dest), 'mats', len(mats), 'intel', len(intel), 'conv', len(conv))
