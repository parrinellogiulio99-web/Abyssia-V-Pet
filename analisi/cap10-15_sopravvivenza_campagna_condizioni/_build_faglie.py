# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap10-15_sopravvivenza_campagna_condizioni')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
# Estrae il catalogo delle 40 Faglie (XIII.10-12) dal testo LB1 in data/faglie_catalog_raw (merge in faglie.json).
import re, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TXT = os.path.join(FONTI, 'txtA', '3D6_ABYSSIS_Sezione_07_Capitoli_XI_XV.txt')
lines = open(TXT, encoding='utf-8').read().split('\n')
# limiti catalogo
start = next(i for i,l in enumerate(lines) if l.startswith('XIII.10 Catalogo'))
end = next(i for i,l in enumerate(lines) if l.startswith('XIII.13 Fallimento'))
band_of = {'F':'Facile','N':'Normale','D':'Difficile'}
faglie = []
cur = None
for l in lines[start:end]:
    l = l.strip()
    if not l: continue
    m = re.match(r'^FAG-([FND]\d\d) — (.+)$', l)
    if m:
        cur = {'id':'FAG-'+m.group(1), 'code':m.group(1), 'title':m.group(2).strip(), 'band':band_of[m.group(1)[0]], 'evt':[]}
        faglie.append(cur); continue
    if l.startswith('Famiglia:') and cur:
        parts = [p.strip() for p in l.split(' | ')]
        fam = re.match(r'Famiglia: (AVV-[A-Z]{3})\.\s*(.*)$', parts[0])
        cur['family'] = fam.group(1); cur['text'] = fam.group(2)
        for p in parts[1:]:
            k, _, v = p.partition(':')
            key = {'Innesco':'trigger','Ancoraggio':'anchor','Pista A':'clue_a','Pista B':'clue_b','Via A':'way_a','Via B':'way_b'}.get(k.strip())
            if key: cur[key] = v.strip()
            else: cur.setdefault('extra', []).append(p)
        continue
    m = re.match(r'^EVT-FAG-([FND]\d\d)-Q([1-4]) \| Q([1-4]) \| (.+)$', l)
    if m and cur:
        assert m.group(1) == cur['code'], (m.group(1), cur['code'])
        txt = m.group(4)
        mm = re.search(r'([−-]\d) a (M-\d+)', txt)
        malus = int(mm.group(1).replace('−','-')) if mm else None
        macro = re.search(r'M-(\d+)', txt)
        meth = re.search(r'M-\d+ → ([^,.;]+)', txt)
        cm = re.search(r'Contromisura: (.+?)\.(?: Estensione|$)', txt)
        ext = re.search(r'Estensione (E-\s?(?:STN|PAU|COR|PS3))', txt)
        cur['evt'].append({'id':f'EVT-FAG-{cur["code"]}-Q{m.group(2)}','q':int(m.group(2)),'q_label_check':int(m.group(3)),
            'macro':'M-'+macro.group(1) if macro else None,'method':meth.group(1).strip() if meth else None,
            'malus_in_text':malus,'countermeasure':cm.group(1).strip() if cm else None,
            'extension':ext.group(1).replace(' ','') if ext else None,'text':txt})
out = os.path.join(DATA_DIR, '_faglie_catalog.json')
json.dump(faglie, open(out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(faglie), sum(len(f['evt']) for f in faglie), sum(1 for f in faglie for e in f['evt'] if e['extension']))
for f in faglie:
    for e in f['evt']:
        if e['macro'] is None or e['countermeasure'] is None: print('MISSING', e['id'], e['text'][:120])
    for k in ('trigger','anchor','clue_a','clue_b','way_a','way_b'):
        if k not in f: print('MISSING FIELD', f['id'], k)

# --- Composizione di faglie.json (regole XIII + catalogo estratto) ---
rules = {
 "_meta": {"source": "LB1 Capitolo XIII (XIII.1-XIII.15); catalogo XIII.10-12 estratto automaticamente da _build_faglie.py",
   "counts": {"identities": 8, "faglie": len(faglie), "evt": sum(len(f['evt']) for f in faglie),
              "extensions": sum(1 for f in faglie for e in f['evt'] if e['extension']),
              "by_band": {b: sum(1 for f in faglie if f['band']==b) for b in ('Facile','Normale','Difficile')}},
   "declared_counts": {"identities": 8, "faglie": 40, "evt": 160, "extensions": 15, "no_extension": 25, "by_band": {"Facile": 20, "Normale": 10, "Difficile": 10}},
   "notes": "malus_in_text e' null per le Faglie Facili (il testo non ripete -1: vale il profilo comune XIII.10). 'malus' = valore normativo da XIII.6.1."},
 "identities": [
   {"id":"AVV-NOM","name":"La Cancellatrice dei Nomi","faglie":["F05","F09","F14","N01","D01"]},
   {"id":"AVV-RIF","name":"L'Ospite del Rovescio","faglie":["F03","N02","N09","D02","D03"]},
   {"id":"AVV-TEM","name":"Colui che Divora l'Intervallo","faglie":["F06","F20","N03","N10","D04"]},
   {"id":"AVV-MAR","name":"Il Mare senza Riva","faglie":["F02","F11","F18","N04","D05"]},
   {"id":"AVV-LUM","name":"La Luce Sepolta","faglie":["F04","F12","F17","N05","D06"]},
   {"id":"AVV-SPA","name":"L'Architetto delle Soglie","faglie":["F07","F10","F16","N06","D07"]},
   {"id":"AVV-AST","name":"L'Occhio oltre il Firmamento","faglie":["F08","F15","F19","N07","D08"]},
   {"id":"AVV-UDI","name":"Il Coro delle Voci Assenti","faglie":["F01","F13","N08","D09","D10"]}],
 "draw_procedure": {"ref":"XIII.3.1","k":"36(a-1)+6(b-1)+(c-1), 0..215, tre D6 distinguibili","identity":"1 + (k mod 8)",
   "faglia_all":"scarta k>=200; 1 + (k mod 40) su F01-F20,N01-N10,D01-D10","faglia_band":"scarta k>=200; Facile 1+(k mod 20); Normale/Difficile 1+(k mod 10)","is_test": False},
 "bands": {
   "Facile":   {"radii_m":[3,6,9,12],  "malus":[-1,-1,-1,-1], "way_min":10},
   "Normale":  {"radii_m":[6,12,18,24],"malus":[-1,-1,-2,-2], "way_min":20},
   "Difficile":{"radii_m":[12,24,36,48],"malus":[-1,-2,-2,-3],"way_min":30}},
 "clue_min": 10,
 "min_times_table_min": {"Facile":{"one_clue":10,"way":10,"clue_plus_way":20,"two_clues_seq_plus_way":30},
                         "Normale":{"one_clue":10,"way":20,"clue_plus_way":30,"two_clues_seq_plus_way":40},
                         "Difficile":{"one_clue":10,"way":30,"clue_plus_way":40,"two_clues_seq_plus_way":50}},
 "footprint": "Impronta Qn = Zona F ∩ sfera(Rn, ancoraggio) ∩ canale praticabile; le impronte precedenti restano (XIII.4.2)",
 "instance_states": ["Latente","Aperta","Contenuta","Chiusa"],
 "evt_contract": {"ref":"XIII.6.2","activation":"primo raggiungimento di Qn (flag storico)","frequency":"verifica per ogni azione pertinente","affected":"azione volontaria con Macro e metodo indicati; difese e prove imposte escluse",
   "effect":"-m al Target Finale (Anti-Stacking: peggiore)","cost":"0 AP, 0 PM","duration":"dalla prima attivazione alla chiusura della fonte","suspension":"area/canale/condizione non soddisfatti, contromisura, contenimento"},
 "act_fag_01": {"ref":"XIII.8.2","anchor_range_m":1,"hands":2,"test_if_uncertain":"M-25 Manipolazione di oggetti / Manovre manuali sotto pressione (uso generale base 6 entro CAP)","test_count":1,"duration_by_band_min":{"Facile":10,"Normale":20,"Difficile":30},"retry":"solo se cambia un presupposto reale","is_stall":False,"fumble_relevant":"+2 C","failure":"nessun +1 C"},
 "containment": {"ref":"XIII.8.3","suspends":"impronte indicate dalla via","ends_at":"prossima nuova soglia oppure perdita materiale del contenimento"},
 "extensions": {
   "E-STN":{"trigger":"primo ingresso nella casella S dopo l'attivazione","test":"M-20 Concentrazione","ap":0,"fail":"COND-019","frequency":"1 attivazione globale per istanza","profile":"STN-01"},
   "E-PAU":{"trigger":"prima percezione diretta entro 10 m, canale libero","test":"M-39 Resistenza allo stress","ap":0,"fail":"COND-020","frequency":"1/persona/24 h/sorgente","success_immunity_h":24,"profile":"PAU-01"},
   "E-COR":{"trigger":"10 min consecutivi nell'impronta contaminata","test":"M-39 Tenuta contro influenze mentali","ap":0,"success":"0 PC","fail":"+1 PC","fumble":"+2 PC","frequency":"1/persona/24 h","profile":"COR-ENV-01","protected_post_excluded":True},
   "E-PS3":{"trigger":"manifestazione ostile diretta, entro 10 m, canale libero","test":"M-39 Resistenza allo stress","ap":0,"success":"0 PS","fail":"-3 PS","fumble":"-4 PS","frequency":"1/persona/24 h","scene_cap_ps":6,"profile":"STR-PS-03"}},
 "probabilities_XIII_6_3": {"6":[20,10,4,1],"9":[81,56,35,20],"12":[160,135,108,81],"15":[206,196,181,160],"denominator":216,"order":"nessun malus,-1,-2,-3"},
 "clock_link": "Le Faglie usano gli stessi trigger del Cap. XI; nessun incremento periodico automatico (XIII.7)",
 "pg_scaling": "nessuna scala per numero PG (XIII.14.2)",
 "stigma_pc_XIII_14_3": {"principali_I_V":[1,1,1,2,2],"locali_VI_VIII":[2,2,3]}
}
for f in faglie:
    b = rules['bands'][f['band']]
    for e in f['evt']:
        e['malus'] = b['malus'][e['q']-1]
        e['radius_m'] = b['radii_m'][e['q']-1]
rules['faglie'] = faglie
json.dump(rules, open(os.path.join(DATA_DIR,'faglie.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)
os.remove(out)
print('faglie.json scritto')
