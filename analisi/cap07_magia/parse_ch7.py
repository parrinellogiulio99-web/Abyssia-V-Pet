#!/usr/bin/env python3
"""Parser stdlib-only del Capitolo VII di LB1 (3D6 ABYSSIS).
Uso: python3 -I parse_ch7.py <file Capitolo VII .txt> <dir output data/>
Produce: spells.json, sub_spells.json, mothers (dentro spells.json), schools.json,
school_capabilities.json, affinities.json (le regole di casting sono scritte a mano
in casting_rules.json da build_static.py)."""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap07_magia')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import sys, re, json, os
from collections import OrderedDict

SRC, OUT = sys.argv[1], sys.argv[2]
L = open(SRC, encoding='utf-8').read().split('\n')
SRC_NAME = os.path.basename(SRC)

ROM = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8}
ROMRE = r'(VIII|VII|VI|IV|V|III|II|I)'
SCU = {'SCU-01': 'Bianca', 'SCU-02': 'Nera', 'SCU-03': 'Elementare', 'SCU-04': 'Occulto Innato',
       'SCU-05': 'Tecnologia Aliena', 'SCU-06': 'Animalista', 'SCU-07': 'Alchimista'}


def num(s):
    return float(s.replace(',', '.')) if s is not None else None


def dice_mean(expr):
    """'2D4' -> 5.0, '3' -> 3, '1D6+1' -> 4.5"""
    m = re.fullmatch(r'(\d+)D(\d+)(?:\+(\d+))?', expr)
    if m:
        n, d, b = int(m.group(1)), int(m.group(2)), int(m.group(3) or 0)
        return n * (d + 1) / 2 + b, n + b, n * d + b
    if re.fullmatch(r'\d+', expr):
        v = int(expr)
        return float(v), v, v
    return None


# ---------------------------------------------------------------- blocchi
heads = [i for i, l in enumerate(L) if re.match(r'^VII\.13\.\d+ [A-ZÀ-Ú]', l)]
end_cat = next(i for i, l in enumerate(L) if l.startswith('VII.14 '))
blocks = []
for k, h in enumerate(heads):
    e = heads[k + 1] if k + 1 < len(heads) else end_cat
    blocks.append((h, e))

PRINC_RE = re.compile(r'^(INC-[A-Z]+-[A-Z0-9]+)-0([1-5]) \|')
SINC_RE = re.compile(r'^(SINC-[A-Z]+-[A-Z0-9]+)-(SC0[12])-0([1-8]) \|')
SCHEAD_RE = re.compile(r'^(INC-[A-Z]+-[A-Z0-9]+-SC0[12]) [—–-] (.+)$')


def first(pattern, text, group=1, flags=0):
    m = re.search(pattern, text, flags)
    return m.group(group) if m else None


def extract_cost(fields):
    """PM e AP: PM dal primo campo (dopo i requisiti) che li nomina; AP dallo stesso campo
    o da un campo AP/Impiego/Applicazione. 'AP n.a./N/A/non previsti' => None.
    Si escludono gli AP di resistenze imposte ('imposta 0 AP'), Schivate e AP nominali."""
    pm = ap = None
    pm_field = None
    skip = r'^(Requisiti|CAP|Principal|principal|Madre|Acquisto|acquisto|Predecessore|Prev|Precedente|GDR|PWR|TAG|Tag|Limiti|Limite|Lancio|Grado|Gr\.|Res\.)'
    def ap_in(f):
        g = re.sub(r'(imposta|impost[ao]|Schivata|Parata|nominali|condivisi)[^;|]*', ' ', f)
        g = re.sub(r'M-\d+[^;|]*?0 AP', ' ', g)
        m = re.search(r'(\d+)\s*AP\b', g) or re.search(r'\bAP(?:/tempo)?:?\s*(\d+)', g)
        return int(m.group(1)) if m else None
    for i, f in enumerate(fields):
        if re.match(skip, f):
            continue
        m = re.search(r'(\d+)\s*PM\b', f) or re.search(r'\bPM(?: produzione)?:?\s*(\d+)', f)
        if m:
            pm, pm_field = int(m.group(1)), i
            break
    if pm_field is not None:
        ap = ap_in(fields[pm_field])
    if ap is None:
        for f in fields:
            if re.match(r'^(AP|Impiego|Applicazione|Uso|Costo)', f) and not re.match(skip, f):
                ap = ap_in(f)
                if ap is not None:
                    break
    return pm, ap


def extract_time(line):
    m = re.search(r'(?:[Rr]ito|Rituale:?|MAG-RIT|MAG-LEG:?|[Pp]roduzione|procedura di|AP/tempo Rito)\s*(\d+)\s*(minuti|minuto|min|ore|ora|h)\b', line)
    if not m:
        return None
    v = int(m.group(1)); u = m.group(2)
    return v * 60 if u in ('ore', 'ora', 'h') else v


LABELS = ['Gittata', 'Durata', 'Effetto', 'Esito', 'Uso', 'Costo uso', 'Costo', 'PM', 'AP', 'Rituale', 'Rito',
          'Contatto', 'Centro', 'Punto', 'Portata', 'Bersaglio', 'Dest.', 'Volume', 'Spostamento', 'Caselle',
          'IP condivisi', 'IP ripristinati', 'IP', 'PA', 'Protezione', 'Oggetto', 'Visione', 'Illuminazione',
          'TAG massimo', 'Massimo', 'Lordo', 'Incremento PC', 'Produzione', 'Conservazione', 'Impiego',
          'Applicazione', 'Limiti', 'Limite', 'TAG', 'Tag', 'GDR', 'PWR', 'Esecuzione', 'MAG-PRE', 'Res.',
          'Cura', 'Quota', 'EVO', 'Corpo', 'Requisiti', 'Principale', 'Principali', 'principali', 'Madre',
          'Acquisto', 'acquisto', 'uso', 'Precedente locale', 'Prev.', 'Predecessore', 'CAP magico', 'CAP',
          'Lancio', 'Consumabili']


def label_fields(fields):
    out = []
    for i, f in enumerate(fields):
        lab = None
        for l in LABELS:
            if f.startswith(l + ' ') or f.startswith(l + ':') or f == l:
                lab = l
                break
        val = f[len(lab):].lstrip(' :') if lab else f
        out.append([lab or ('f%d' % i), val])
    return out


def parse_range(text):
    if text is None:
        return None
    t = text.lower()
    if re.search(r'\bs[ée]\b', t) and 'altro' not in t:
        return 0.0
    m = re.search(r'≤\s*(\d+(?:,\d+)?)\s*m\b', text) or re.search(r'(\d+(?:,\d+)?)\s*m\b(?!³|²)', text)
    if m:
        return num(m.group(1))
    if 'contatto' in t:
        return 1.0
    return None


def find_range_text(fields):
    for f in fields:
        if f.startswith('Gittata') or f.startswith('Portata'):
            return f
    for f in fields:
        if re.match(r'^(Contatto|Centro|Punto|Un’immagine)', f) or re.match(r'^≤\d', f):
            return f
    for f in fields:
        if re.match(r'^(Su sé|Sé|sé)\b', f):
            return f
    for f in fields:
        if re.match(r'^(Requisiti|CAP|Principal|principal|Madre|Acquisto|acquisto|Prev|Precedente)', f):
            continue
        m = re.search(r'(gittata ≤?\s*\d+(?:,\d+)? m|entro \d+(?:,\d+)? m|[Cc]ontatto ≤1 m|[Cc]ontatto entro 1 m|su sé|Su sé|origine sul CAT)', f)
        if m:
            return m.group(1)
    for f in fields:
        if re.match(r'^(altro|Bersaglio)', f):
            return f
    return None


DUR_PAT = r'(Istantane[ao][^|;]*|istantane[ao][^|;]*|Fino al[^|;]*|[Ii]nizio del[^|;]*|inizio [^|;]*|\d+(?:,\d+)?\s*(?:round|minuti|minuto|min|ore|ora|secondi|turni)\b[^|;]*|Finché[^|;]*)'


def find_duration(fields, line):
    for f in fields:
        if f.startswith('Durata'):
            return f[len('Durata'):].strip(' :')
    m = re.search(r'durata (?:visibilità )?([^|;·]+)', line)
    if m:
        return m.group(1).strip()
    return None


def effect_struct(line, mother_id):
    """Estrazione numerica best-effort dei campi d'effetto (sempre accompagnata dal testo)."""
    e = OrderedDict()
    m = re.search(r'\b[Ll]ordo\s+(\d+D\d+(?:\+\d+)?|\d+)', line)
    if m:
        e['damage_dice'] = m.group(1)
        dm = dice_mean(m.group(1))
        e['damage_mean'], e['damage_min'], e['damage_max'] = dm
    m = re.search(r'PEN (\d+)( strutturale)?', line)
    if m:
        e['pen'] = int(m.group(1))
        if m.group(2):
            e['pen_structural_only'] = True
    m = re.search(r'(?:Ripristina|[Rr]ipristino di|recupera|Recupera) (\d+) (PF|PS)', line)
    if m:
        e['heal'] = int(m.group(1)); e['heal_resource'] = m.group(2)
    if mother_id == 'INC-BIA-CUR':
        m = re.search(r'\| (?:Effetto|Esito|Cura)[^|]*?(\d+) PF', line)
        if m:
            e['heal'] = int(m.group(1)); e['heal_resource'] = 'PF'
    m = re.search(r'(?:Assorbimento di |)(\d+) PF post-nett', line) or re.search(r'riduzione (\d+)', line) \
        or re.search(r'Assorbimento di (\d+)', line) or re.search(r'riduce fino a (\d+)', line)
    if m:
        e['absorb'] = int(m.group(1))
    m = re.search(r'[−-](\d+)\s*(?:Target|al Target|agli attacchi)', line)
    if m:
        e['target_malus'] = -int(m.group(1))
    m = re.search(r'\+(\d+)\s*Target', line)
    if m:
        e['target_bonus'] = int(m.group(1))
    m = re.search(r'([−+-]?\d+)\s*PC\b', line)
    if m:
        e['pc'] = int(m.group(1).replace('−', '-'))
    m = re.search(r'\bP([1-3])\b', line)
    if m:
        e['climate_protection'] = int(m.group(1))
    m = re.search(r'(EVO-[A-Z]{3}-\d{2})', line)
    if m:
        e['evocation_body'] = m.group(1)
    m = re.search(r'(\d+(?:,\d+)?)\s*m³', line)
    if m:
        e['volume_m3'] = num(m.group(1))
    m = re.search(r'[Rr]aggio(?: illuminato)?[^0-9|]{0,12}(\d+(?:,\d+)?)\s*m\b', line)
    if m:
        e['radius_m'] = num(m.group(1))
    m = re.search(r'\+(\d+)\s*IP\b', line)
    if m:
        e['ip_repair'] = int(m.group(1))
    return e


def gdr_of(fields):
    for f in fields:
        if f.startswith('GDR'):
            return f[3:].strip(' :')
    return None


# ---------------------------------------------------------------- parsing
mothers, spells, sqs, sincs = [], [], [], []
for (h, e) in blocks:
    sec = L[h].split(' ', 1)[0]
    name = L[h].split(' ', 1)[1].strip()
    body = [(i, L[i]) for i in range(h + 1, e) if L[i].strip()]
    # header madre: prima riga con POOL e un ID madre senza suffisso
    mid = None; header = None
    for i, l in body[:6]:
        m = re.search(r'(?:ID madre: |Madre: |^)(INC-[A-Z]+-[A-Z0-9]+)\b(?!-)', l)
        if m and 'POOL' in l:
            mid, header = m.group(1), l
            break
    assert mid, (sec, name)
    schools = sorted(set(re.findall(r'SCU-0[1-7]', header)))
    pool = first(r'(POOL-[A-Z0-9-]+)', header)
    contract = first(r'Contratto:? ([^|]+)', header)
    tipo = first(r'\| Tipo:? ([^|]+)', header)
    tag = first(r'\| (?:Tag funzione|TAG|Tag):? ([^|]+)', header)
    if tag is None:
        for i, l in body[:6]:
            if l.startswith('Tag funzionali:'):
                tag = l.split(':', 1)[1].split('|')[0].strip()
    gdr = first(r'\| GDR:? ([^|]+)', header)
    # testo descrittivo: righe non-record prima del primo record principale
    first_rec = next(i for i, l in body if PRINC_RE.match(l))
    desc = [l for i, l in body if i < first_rec and l != header and l != 'Incantesimo principale'
            and not re.match(r'^INC-[A-Z]+-[A-Z0-9]+-SC0[12] \|', l)]
    # tutti i testi di regola (non record) del blocco
    rules_text = [l for i, l in body if not PRINC_RE.match(l) and not SINC_RE.match(l)]
    blocktext = ' '.join(l for i, l in body)
    oppos = sorted(set(re.findall(r'M-\d+', ' '.join(desc + [header]))))
    mtext = ' '.join(desc + [header])
    resistance = None
    mres = re.search(r'(M-\d+)[ ,/→]*(Tenuta[^,;.|]*|Veleni)?[^.;|]{0,60}?(?:imposta|0 AP)', mtext)
    if mres:
        resistance = mres.group(1) + (' ' + mres.group(2).strip() if mres.group(2) else '') + ' (prova imposta, 0 AP)'
    elif 'MAG-MEN' in (contract or ''):
        resistance = 'M-39 Tenuta contro influenze mentali (prova imposta, 0 AP) [da MAG-MEN]'
    defense = 'Schivata 1 AP, nessuna Parata' if ('Schivata' in mtext or 'MAG-ATT' in (contract or '')) else None
    mother = OrderedDict(id=mid, section=sec, name=name, schools=schools,
                         school_names=[SCU[s] for s in schools], pool=pool,
                         contract=contract.strip() if contract else None,
                         type=tipo.strip() if tipo else None, tags=tag.strip() if tag else None,
                         gdr=gdr.strip() if gdr else None, macro_refs=oppos, resistance=resistance, defense=defense,
                         line=h + 1, header=header, text=' '.join(desc))
    mothers.append(mother)
    # Sub-Qualità: riga pipe nel blocco principale (accesso) + intestazione "ID — Nome"
    sc_meta = {}
    for i, l in body:
        m = re.match(r'^(INC-[A-Z]+-[A-Z0-9]+-SC0[12]) \| ([^|]+)\|(.*)$', l)
        if m and i < first_rec + 12 and m.group(1) not in sc_meta:
            acc = first(r'(?:dal principale|Gate principale|Gate: Grado|Gate: principale|principale) ' + ROMRE + r'\b', l)
            sc_meta[m.group(1)] = dict(short=m.group(2).strip(), line=l, access=acc)
    sc_heads = [(i, l) for i, l in body if SCHEAD_RE.match(l)]
    for k, (i, l) in enumerate(sc_heads):
        m = SCHEAD_RE.match(l)
        scid, scname = m.group(1), m.group(2).strip()
        nxt = sc_heads[k + 1][0] if k + 1 < len(sc_heads) else e
        sub = [(j, x) for j, x in body if i < j < nxt]
        meta = sc_meta.get(scid, {})
        acc = meta.get('access')
        if acc is None:
            for j, x in sub[:3]:
                acc = acc or first(r'(?:dal principale|Gate principale) ' + ROMRE + r'\b', x)
        hdr = next((x for j, x in sub if scid in x and '|' in x), None)
        target = first(r'Bersaglio ([^|]+)', hdr or '')
        method = [x for j, x in sub if not SINC_RE.match(x) and x != hdr]
        sqs.append(OrderedDict(id=scid, mother=mid, name=scname,
                               summary=meta.get('short'), access_from_principal=acc,
                               access_from_principal_n=ROM.get(acc) if acc else None,
                               target=target.strip() if target else None,
                               header=hdr, summary_line=meta.get('line'), text=' '.join(method),
                               line=i + 1))
    # principali
    for i, l in body:
        m = PRINC_RE.match(l)
        if not m:
            continue
        f = l.split(' | ')
        fid = f[0]
        g = first(r'Grado:? ' + ROMRE, f[1])
        cap = int(first(r'CAP[^|0-9]*(\d+)', f[2]))
        lan = first(r'Lancio:? ' + ROMRE, l)
        pred = first(r'Predecessore:? (\S+)', l)
        pred = None if pred in ('nessuno', 'Nessuno') else pred
        rest = f[5:]
        pm, ap = extract_cost(rest)
        rtxt = find_range_text(rest)
        dur = find_duration(rest, l)
        eff = [x for x in rest if re.match(r'^(Effetto|Esito|Lordo|Incremento|IP ripristinati|Volume|Visione|Illuminazione|Protezione|TAG massimo|Massimo|Un canale|Respirazione|Caselle)', x)]
        ritual = bool(re.search(r'AP n\.a\.|AP non previsti|Rito |Rituale|Produzione|\d+ min\b(?!.*AP)|procedura di', ' | '.join(rest)))
        rec = OrderedDict(id=fid, mother=mid, mother_name=name, schools=schools, grade=g, grade_n=ROM[g],
                          cap_min=cap, lancio=lan, lancio_n=ROM.get(lan), predecessor=None if pred in ('—', '-') else pred,
                          purchase=f[5].strip() if f[5].startswith('Acquisto') else None,
                          pm=pm, ap=ap, time_min=extract_time(l), ap_note=first(r'(AP n\.a\.[^|]*|AP non previsti[^|]*|AP/tempo [^|]*)', l),
                          range_text=rtxt, range_m=parse_range(rtxt), duration=dur,
                          effect_text=' | '.join(eff) if eff else None,
                          contract=mother['contract'], resistance=mother['resistance'], defense=mother['defense'],
                          effect=effect_struct(l, mid), gdr=gdr_of(rest),
                          fields=label_fields(rest), raw=l, line=i + 1)
        spells.append(rec)
    # SINC
    for i, l in body:
        m = SINC_RE.match(l)
        if not m:
            continue
        f = l.split(' | ')
        fid = f[0]
        scid = 'INC' + m.group(1)[4:] + '-' + m.group(2)
        g = first(r'^(?:Grado |Gr\. )?' + ROMRE + r'$', f[1].strip())
        cap = first(r'CAP[^|≥]*≥\s*(\d{2})', l) or first(r'CAP (?:magico )?(\d{2})\b', l)
        lan = first(r'Lancio:? ' + ROMRE, l)
        hreq = first(r'(?:(\d)\s*H\b|\bH\s?(\d))', l)
        hm = re.search(r'(\d)\s*H\b|\bH\s?(\d)', l)
        hreq = int(hm.group(1) or hm.group(2)) if hm else None
        pref = re.findall(r'(INC-[A-Z]+-[A-Z0-9]+-0[1-5])\b', l)
        prev = [x for x in re.findall(r'(SINC-[A-Z]+-[A-Z0-9]+-SC0[12]-0[1-8])', l) if x != fid]
        rest = f[2:]
        pm, ap = extract_cost(rest)
        rtxt = find_range_text(rest)
        dur = find_duration(rest, l)
        if dur is None:
            # formati compatti: campo posizionale dopo la gittata
            for x in rest:
                if re.match(r'^(istantane|inizio|Istantane|Fino)', x):
                    dur = x; break
        eff = [x for x in rest if re.match(r'^(Effetto|Esito|lordo|Lordo|Cura|[−-]\d|EVO|Corpo|Volume|Dest\.)', x)]
        sincs.append(OrderedDict(id=fid, mother=mid, sub_quality=scid, grade=g, grade_n=ROM[g],
                                 cap_min=int(cap) if cap else None, lancio=lan, lancio_n=ROM.get(lan),
                                 h_required=hreq, principal_refs=pref, prev_local=prev[0] if prev else None,
                                 resistance=(first(r'(M-\d+)[^|;]{0,25}?(?:imposta|0 AP)', l) or mother['resistance']),
                                 defense=mother['defense'],
                                 arch_v_required=('Arch. V' in l or 'Architettura V' in l),
                                 pm=pm, ap=ap, time_min=extract_time(l), range_text=rtxt, range_m=parse_range(rtxt), duration=dur,
                                 effect_text=' | '.join(eff) if eff else None,
                                 effect=effect_struct(l, mid), gdr=gdr_of(rest),
                                 fields=label_fields(rest), raw=l, line=i + 1))

meta_common = dict(source='LB1 ' + SRC_NAME, parser='parse_ch7.py')
os.makedirs(OUT, exist_ok=True)


def dump(name, obj):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)


dump('spells.json', OrderedDict(_meta=dict(meta_common, paragraph='VII.13 (VII.3.1 matrice)', count=len(spells),
                                           mothers=len(mothers), declared=dict(mothers=52, principal_grades=260),
                                           notes='Campi derivati (pm, ap, range_m, duration, effect.*) estratti con regex da righe '
                                                 'di formato eterogeneo; il testo integrale e i campi etichettati restano in raw/fields. '
                                                 'pm/ap null = non presente nel record (rituali/produzioni: tempo in minuti, AP non previsti).'),
                                mothers=mothers, spells=spells))
dump('sub_spells.json', OrderedDict(_meta=dict(meta_common, paragraph='VII.13 / VII.3.2 / VII.3.4', count=len(sincs),
                                               sub_qualities=len(sqs), declared=dict(sub_qualities=104, sub_spells=832),
                                               notes='sub_quality = genitore diretto; principal_refs = ID principali citati nel record.'),
                                    sub_qualities=sqs, sub_spells=sincs))

# ---------------------------------------------------------------- Scuole (VII.1.2-1.4)
def section(start, stop):
    a = next(i for i, l in enumerate(L) if l.startswith(start))
    b = next(i for i, l in enumerate(L) if i > a and l.startswith(stop))
    return a, b

a, b = section('VII.1.2 ', 'VII.1.3 ')
schools = OrderedDict()
for l in L[a:b]:
    m = re.match(r'^([^|]+) \| ID: (SCU-0\d) \| Metodo: ([^|]+) \| Supporto: (.+?) — (.*)$', l)
    if m:
        schools[m.group(2)] = OrderedDict(id=m.group(2), name=m.group(1).strip(), method=m.group(3).strip(),
                                          support=m.group(4).strip(), first_access_note=m.group(5).strip())
    m = re.match(r'^(SCU-0\d) \| ([^|]+) \| ([A-Z]{3}) \| ([A-Z]{3}) \| ([A-Z]{3})$', l)
    if m:
        schools[m.group(1)].update(p1=m.group(3), p2=m.group(4), p3=m.group(5))
a, b = section('VII.1.4 ', 'VII.2 ')
for l in L[a:b]:
    m = re.match(r'^(Bianca|Nera|Elementare|Occulto Innato|Tecnologia Aliena|Animalista|Alchimista) \| (.+)$', l)
    if m:
        for s in schools.values():
            if s['name'] == m.group(1):
                s['support_mode'] = m.group(2)
for s in schools.values():
    s['mothers'] = [mo['id'] for mo in mothers if s['id'] in mo['schools']]
a, b = section('VII.1.3 ', 'VII.1.4 ')
lanci = []
for l in L[a:b]:
    m = re.match(r'^' + ROMRE + r' \| (\d+) \| ([IVXL]+) \| (.+)$', l)
    if m:
        lanci.append(OrderedDict(lancio=m.group(1), lancio_n=ROM[m.group(1)], cap_min=int(m.group(2)),
                                 char_grade_min=m.group(3), predecessor=m.group(4)))
a, b = section('VII.14 ', 'ZZZ') if False else (end_cat, len(L))
summary14 = []
for l in L[a:b]:
    m = re.match(r'^([^|]+) \| (\d+) madri \| (\d+) acquisti principali$', l)
    if m:
        summary14.append(OrderedDict(group=m.group(1).strip(), mothers=int(m.group(2)), principal=int(m.group(3))))
a, b = section('VII.6.2 ', 'VII.7 ')
cop = []
for l in L[a:b]:
    m = re.match(r'^(\S+) \| ID: (COP-ALI-\d+) \| Parti: (\S+) / (\S+) — (.+)$', l)
    if m:
        cop.append(OrderedDict(id=m.group(2), name=m.group(1), inn=m.group(3), cat=m.group(4), property=m.group(5)))
dump('schools.json', OrderedDict(_meta=dict(meta_common, paragraph='VII.1.2-VII.1.4, VII.1.3, VII.6.2, VII.14', count=len(schools),
                                            declared=dict(schools=7, lanci=8, alien_pairs=10),
                                            formulas=dict(cap_I_VII='floor((P1+P2)/2)', cap_VIII='min(18, floor((P1+P2+P3)/3)+2)'),
                                            notes='mothers = madri del catalogo che elencano la Scuola (condivise incluse).'),
                                 schools=list(schools.values()), lanci=lanci, alien_pairs=cop,
                                 catalogue_summary_VII_14=summary14))

# ---------------------------------------------------------------- Capacità di Scuola (VII.4)
a, b = section('VII.4.1 ', 'VII.5 ')
caps = []
cur_school = None
for l in L[a:b]:
    m = re.match(r'^VII\.4\.\d (.+)$', l)
    if m:
        cur_school = m.group(1)
    m = re.match(r'^(CAP-SCU0(\d)-0(\d)-1) \| (CAP-SCU0\d-0\d-2) \| ([^|]+) \| (.+)$', l)
    if m:
        txt = m.group(6)
        arrows = re.findall(r'([+−-]?\d+(?:%| m| PF| unità| round| minuti| ora)?) → ([+−-]?\d+(?:%| m| PF| unità| round| ora)?)', txt)
        for dev in (1, 2):
            caps.append(OrderedDict(id=m.group(1)[:-1] + str(dev), capability=m.group(1)[:-2], school='SCU-0' + m.group(2),
                                    school_name=cur_school, index=int(m.group(3)), development=dev, name=m.group(5).strip(),
                                    requirements=('CAP Scuola ≥11; Talento di accesso I' if dev == 1 else
                                                  'CAP Scuola ≥14; sviluppo 1 della stessa capacità'),
                                    cost='1 unità +1 Scuola (Architettura V)', pwr=5,
                                    value=(arrows[0][dev - 1] if arrows else None), text=txt))
dump('school_capabilities.json', OrderedDict(_meta=dict(meta_common, paragraph='VII.4', count=len(caps),
                                                        declared=dict(capabilities=49, developments=98),
                                                        notes='Ogni riga del manuale = 1 capacità con 2 sviluppi (valore "a → b"); '
                                                              'il secondo sostituisce il primo (VII.4.1). value = valore estratto dalla prima freccia.'),
                                             capabilities=caps))

# ---------------------------------------------------------------- Affinità (VII.5)
a, b = section('VII.5.1 ', 'VII.5.2 ')
prim = OrderedDict()
for l in L[a:b]:
    m = re.match(r'^(Acqua|Terra|Fuoco|Aria) \| (.+)$', l)
    if m:
        prim[m.group(1)] = [x.strip() for x in m.group(2).split(',')]
a, b = section('VII.5.2 ', 'VII.5.3 ')
matrix = OrderedDict()
for l in L[a:b]:
    m = re.match(r'^(Acqua|Terra|Fuoco|Aria|Luce|Oscurità|Magico standard) — (.+)$', l)
    if m:
        row = OrderedDict()
        for x in m.group(2).split(';'):
            mm = re.match(r'\s*contro ([^:]+): ([RNV])', x)
            row[mm.group(1).strip()] = mm.group(2)
        matrix[m.group(1)] = row
a, b = section('VII.5.3 ', 'VII.6 ')
example = next(l for l in L[a:b] if l.startswith('Esempio di calcolo'))
dump('affinities.json', OrderedDict(_meta=dict(meta_common, paragraph='VII.5', count=len(matrix),
                                               declared=dict(primaries=4, damage_types=7),
                                               notes='matrix[tipo_danno][tratto_bersaglio]; coefficienti R=0.5 N=1 V=1.5.'),
                                    primaries=prim, coefficients=dict(R=0.5, N=1.0, V=1.5), matrix=matrix,
                                    combination_rules=['Più R equivalenti non si moltiplicano; idem V',
                                                       'R + V applicabili => N', 'Immunità espressa prevale: danno pertinente = 0',
                                                       'Sottoelemento: si usa la primaria sia come tipo sia come tratto',
                                                       'CEL=Luce, DEM=Oscurità, ELM=propria primaria (+immunità a primaria e 3 sottoelementi); OSS nessun tratto'],
                                    damage_order=['danno evento', 'PA personale (max 50% del lordo, VI)', 'rapporto: floor(dopoPA*k)', 'schermature post-netto'],
                                    example_VII_5_3=dict(text=example, gross=7, pen=0, pa=2, type='Fuoco',
                                                         expected={'Terra': 7, 'Acqua': 2})))
print('mothers', len(mothers), 'spells', len(spells), 'sq', len(sqs), 'sinc', len(sincs), 'schools', len(schools),
      'caps', len(caps), 'aff', len(matrix))
