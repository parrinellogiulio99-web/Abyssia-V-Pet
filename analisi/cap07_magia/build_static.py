#!/usr/bin/env python3
"""Costruisce data/casting_rules.json (regole di VII.1-VII.12 in forma macchina).
Le tabelle presenti nel testo vengono estratte dal file sorgente; le regole in prosa sono
codificate a mano con riferimento al paragrafo. Uso: python3 -I build_static.py <cap VII .txt> <data/>"""
# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap07_magia')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
import sys, re, json, os
from collections import OrderedDict as OD

SRC, OUT = sys.argv[1], sys.argv[2]
L = open(SRC, encoding='utf-8').read().split('\n')


def sec(start, stop):
    a = next(i for i, l in enumerate(L) if l.startswith(start))
    b = next(i for i, l in enumerate(L) if i > a and l.startswith(stop))
    return L[a:b]


ROMRE = r'(VIII|VII|VI|IV|V|III|II|I)'
R = OD()
R['_meta'] = OD(source='LB1 3D6_ABYSSIS_Sezione_03_Capitolo_VII.txt', paragraph='VII.1-VII.12, VII.14',
                count=None, notes='Tabelle estratte dal testo (campo extracted=true) e regole in prosa codificate a mano con riferimento.')

# --- VII.3.1 matrice principale (estratta)
pm = []
for l in sec('VII.3.1 ', 'VII.3.2 '):
    m = re.match(r'^' + ROMRE + r' \| (\d+) \| ' + ROMRE + r' \| ([^|]+) \| (\d) G \| (\d) G$', l)
    if m:
        pm.append(OD(grade=m.group(1), cap_min=int(m.group(2)), lancio=m.group(3), previous=m.group(4).strip(),
                     cost_g=int(m.group(5)), cumulative_g=int(m.group(6))))
R['principal_matrix'] = OD(ref='VII.3.1', extracted=True, rows=pm,
                           rules=['acquisto in ordine; 1 G per Grado; 1 ora di studio con fonte',
                                  'Grado I include lo sblocco di 1 Sub-Qualità disponibile al Grado I (VII.3.2)',
                                  'linea principale termina al V per tutte le Architetture'])
# --- VII.3.4 matrice locale (estratta)
lm = []
for l in sec('VII.3.4 ', 'VII.3.5 '):
    m = re.match(r'^' + ROMRE + r' \| (\d+) \| ' + ROMRE + r' \| (\d) \| ([^|]+) \| (\d) G$', l)
    if m:
        lm.append(OD(grade=m.group(1), cap_min=int(m.group(2)), lancio=m.group(3), h_required=int(m.group(4)),
                     principal_required=m.group(5).strip(), cumulative_g=int(m.group(6))))
R['local_matrix'] = OD(ref='VII.3.4', extracted=True, rows=lm,
                       rules=['richiede incantesimo principale, accesso alla Sub-Qualità, H assegnate alla stessa SC',
                              'predecessori locali tutti acquistati', 'VI-VIII solo Architettura V',
                              'specifiche di record prevalgono (es. INC-NER-VEL-SC02 gate principale IV; SINC-NER-DEB-SC02-01 CAP 12/Lancio II)'])
# --- VII.1.3 Lanci
lan = []
for l in sec('VII.1.3 ', 'VII.1.4 '):
    m = re.match(r'^' + ROMRE + r' \| (\d+) \| ([IVXL]+) \| (.+)$', l)
    if m:
        lan.append(OD(lancio=m.group(1), cap_min=int(m.group(2)), char_grade_min=m.group(3), predecessor=m.group(4)))
R['lancio_levels'] = OD(ref='VII.1.3', extracted=True, rows=lan,
                        extra=['Lancio VII: P1+P2 >= 34', 'Lancio VIII: P1+P2+P3 >= 48',
                               'Architetture I-IV: max Lancio V; Architettura V: VI-VIII e capacità di Scuola'],
                        cap_formulas=OD(I_VII='floor((P1+P2)/2)', VIII='min(18, floor((P1+P2+P3)/3)+2)', ref='VII.1.2 / II.1.4'))
# --- VII.3.2 accessi Sub-Qualità
R['sub_quality_access'] = OD(ref='VII.3.2', rows=[
    OD(source='Primo G dell’incantesimo principale', cost='0 G aggiuntivi', grants='1 Sub-Qualità disponibile nel Grado I'),
    OD(source='Pacchetto iniziale (1 delle 6 scelte, con Lancio I)', cost='0 G; consuma 1 scelta', grants='seconda Sub-Qualità disponibile'),
    OD(source='Acquisto successivo', cost='2 G generici (non vincolati Arch. V)', grants='1 Sub-Qualità; durante avanzamento di Grado o 8 ore studio (blocchi >=1 h, max 1 accesso per intervallo)'),
    OD(source='Beneficio nominativo espresso', cost='secondo la fonte', grants='solo l’accesso indicato')],
    knowledge_units=0)
# --- VII.3.3 H / CR / Erudizione (estratte)
h, cr = [], []
for l in sec('VII.3.3 ', 'VII.3.4 '):
    m = re.match(r'^(Nessuna|Prima H|Seconda H) \| (.+)$', l)
    if m and not re.fullmatch(r'[\d–]+', m.group(2)):
        h.append(OD(h=m.group(1), benefit=m.group(2)))
    m = re.match(r'^(Nessuna|Prima CR|Seconda CR) \| ([\d–]+)$', l)
    if m:
        cr.append(OD(cr=m.group(1), critical_results=[int(x) for x in m.group(2).split('–')]))
R['mastery'] = OD(ref='VII.3.3', extracted=True, h_table=h, cr_table=cr,
                  limits=OD(max_h_per_sub_quality=2, max_sub_qualities_with_h_per_mother=3, max_cr_per_sub_quality=2,
                            cr_requires_h=True, fumble_stays=18, cr_4_5_no_15_pexp=True),
                  erudition=OD(retry='una volta per prova su Fallimento Ordinario (non Fumble); nuovo risultato vincola anche se peggiore',
                               keeps=['incantesimo, Grado, variante, Scuola, Lancio, SC', 'bersagli, metodo, supporti', 'Target Finale',
                                      'Vantaggio/Svantaggio', 'intervallo critico'],
                               pool='riserva comune IV.6; +1 uso per incremento; si ripristina ogni 24 ore di gioco'))
# --- VII.3.5-6 conoscenza / SPELL (estratta tabella)
kt = []
for l in sec('VII.3.6 ', 'VII.3.7 '):
    m = re.match(r'^(\d+) \| (\d+) \| (\d+)$', l)
    if m:
        kt.append(OD(sum_pillars=int(m.group(1)), knowledge_base=int(m.group(2)), spell_base=int(m.group(3))))
R['knowledge'] = OD(ref='VII.3.5-VII.3.6', extracted=True,
                    knowledge_max='floor((FAT+INT+EGO+COG)/3)  [Pilastri permanenti; max naturale 24]',
                    spell='floor((FAT+INT+EGO+COG)/8)  [Pilastri attuali; max naturale 9 madri attive]',
                    units=OD(principal_grade=1, sub_spell_grade=1, sub_quality_access=0, h_cr_erudition=0, lancio_or_school_capability=0),
                    table=kt, repertoire_change='1 ora consecutiva non combattiva; interruzione = nessun cambio',
                    reduction='priorità registrata; predecessori prima dei successori; eccedenti sospesi')
R['reserve'] = OD(ref='VII.9.1', formula='R_mag = floor((FAT+INT+EGO+COG)/8)  [Pilastri attuali]',
                  rules=['dosi, cariche e sigilli condividono la riserva del produttore (anche ceduti)',
                         'ogni istanza scade 24 h dopo il completamento', 'oggetto max 3 cariche',
                         'riduzione capienza: sospese le ultime istanze, la scadenza continua'])
R['books'] = OD(ref='VII.3.7', pages_per_principal_grade=2, pages_full_principal_line=10, pages_per_local_grade=2,
                pages_full_local_line=16, rebuild='fonte + pagine + 1 ora; nessun G')
R['pwr'] = OD(ref='VII.3.8/VII.4.1', per_grade=5, full_principal=25, full_local=40, both=65, per_school_development=5)
# --- VII.2.3 Riserva Zero
R['reserve_zero'] = OD(ref='VII.2.3', condition='PM Correnti == 0; max 1 volta per Scena; 0 < costo_PM <= L (max Lancio utilizzabile nella Scuola)',
                       payment='per ogni PM: 2 PF oppure 2 PS (ripartizione dichiarata per unità intere)',
                       post='dopo tutti i costi restano almeno 1 PF e 1 PS',
                       consumed='all’avvio anche se fallisce; non se respinta dalla verifica iniziale')
# --- VII.2.1-2 sequenza / costi
R['execution_sequence'] = OD(ref='VII.2.1', steps=['dichiarare (ID madre, elemento, Grado, Scuola, Macro, SC, variante, bersagli, origine, percorso)',
                                                    'verificare requisiti (acquisti, predecessori, accessi, CAP attuale, H, repertorio, supporti, componenti)',
                                                    'pagare costi (dopo legalità, prima dei dadi; rituali: all’avvio)',
                                                    'risposta del bersaglio (Difesa autorizzata) o resistenza imposta',
                                                    'Target dalla Macro di Lancio operativa + modificatori',
                                                    'risolvere (Cap. I)', 'aggiornare registro'],
                             offensive_quota='max 3 azioni offensive per ciclo AP (VI.2.4), incluse quelle comandate a presenze controllate',
                             ap_cost='AP del profilo = costo complessivo; "aggiuntivo" si somma, "complessivo" sostituisce',
                             no_refund='Fallimento/Fumble/Critico non rimborsano')
R['outcomes'] = OD(ref='VII.2.4', success_equal='riuscita (Equal riesce)', critical='nessun aumento automatico di danno/cura/portata/durata/bersagli',
                   fumble='nessun effetto; solo conseguenze espresse; niente danni/corruzione/usura impliciti',
                   persistent_tie='favorisce il difensore / mantiene lo stato precedente',
                   stored_result='categoria, risultato dadi, Target, MdS per effetti contrastabili in seguito')
# --- contratti (estratti)
con = OD()
for l in sec('VII.2.5 ', 'VII.2.6 '):
    m = re.match(r'^(MAG-[A-Z]{3}) \| (.+)$', l)
    if m:
        con[m.group(1)] = m.group(2)
R['contracts'] = OD(ref='VII.2.5', extracted=True, items=con,
                    own_procedure=['INC-BIA-MAN', 'INC-BIA-LUC', 'INC-NER-VEL', 'INC-UNI-DAR', 'INC-BIA-CUR', 'INC-NER-DEB', 'INC-ELE-MAT', 'INC-ALI-SON'])
R['shields'] = OD(ref='VII.2.6', members=['INC-BIA-MAN', 'INC-ALI-SCH', 'ENCH-O-02'],
                  rule='primo evento di danno netto positivo dopo PA e rapporti; solo la riduzione maggiore; tutte consumate; minimo 0; non protegge costi/privazioni')
comb = []
for l in sec('VII.2.7 ', 'VII.2.8 '):
    if ' | ' in l and not l.startswith('Campi'):
        a, b = l.split(' | ', 1)
        comb.append(OD(combination=a, rule=b))
R['combination'] = OD(ref='VII.2.7', extracted=True, rows=comb, one_element_per_execution=True,
                      frequencies_count_started=True)
R['interruptions'] = OD(ref='VII.2.8', rules=['perdita di una condizione necessaria interrompe', 'rituale interrotto: nessun effetto parziale, nessun progresso salvato',
                                              'istantaneo interrotto dopo pagamento: costi persi', 'danno non interrompe automaticamente',
                                              'perdita requisiti: sospende nuove esecuzioni, acquisti restano'])
R['school_capability_rules'] = OD(ref='VII.4.1', dev1='CAP Scuola >=11 + Talento di accesso I', dev2='CAP >=14 + sviluppo 1',
                                  cost='1 unità +1 Scuola (Arch. V)', replace='sviluppo 2 sostituisce il valore del 1', pm_cap=25)
# --- VII.7 ibridazione
tacc = []
for l in sec('VII.7.3 ', 'VII.8 '):
    m = re.match(r'^([^|]+) \| Primario (\d+) T \| Ibridazione[^|]*?(\d+) T \| (?:Accessi secondari|Secondario II–V) (\d+) T \| Totale (\d+) T$', l)
    if m:
        tacc.append(OD(path=m.group(1).strip(), primary_t=int(m.group(2)), hybrid_t=int(m.group(3)), secondary_t=int(m.group(4)), total_t=int(m.group(5))))
R['hybridization'] = OD(ref='VII.7', requirements='Arch. V, Grado XXI, Lancio VI primario, CAP primario >=16, CAP secondario >=11, niente Lancio VIII né ibridazione precedente',
                        cost='1 T (include Lancio I secondario); secondari II-V 1 T ciascuno con CAP 12/13/14/15',
                        caps='primario fino a VII (rinuncia permanente a VIII), secondario fino a V',
                        t_accounting=tacc, example_grade_XXI='9 T = primario I-VI (6) + ibridazione (1) + secondario II-III (2)')
# --- VII.8 compagni (estratti)
meth = []
for l in sec('VII.8.2 ', 'VII.8.3 '):
    if ' | ' in l and not l.startswith('Campi'):
        p = l.split(' | ')
        meth.append(OD(method=p[0], cost=p[1], conditions=p[2] if len(p) > 2 else ''))
evo = []
for l in sec('VII.8.4 ', 'VII.8.5 '):
    m = re.match(r'^([^|]+) \| (EVO-[A-Z]{3}) \| ([^|]+) \| (.+)$', l)
    if m:
        evo.append(OD(family=m.group(1), prefix=m.group(2), damage=m.group(3), trait=m.group(4)))
R['companions'] = OD(ref='VII.8', single_presence=True, command_range_m=5, command_range_with_voice=[10, 20],
                     methods=meth, familiars=OD(models=['FAM-COR', 'FAM-GAT', 'FAM-RAT', 'FAM-SER', 'FAM-CAN', 'FAM-ROS'], pa=0, pen=0,
                                               attack='1 AP, lordo 1 Contundente', carry='1/4 massa'),
                     evocations=evo, evocation_body_by_grade=OD(I='01', II='01', III='02', IV='02', V='03', VI='04', VII='04', VIII='05'),
                     custom_familiar=OD(ref='VII.8.5', pillar_shift_max=2, per_pillar_delta=2, pillar_range=[1, 11],
                                        pact='30 min, PM del Grado +2, OGG-006, prova Animalista SC Costituire'))
# --- VII.9 incantamenti (estratti)
ench = []
for l in sec('VII.9.2 ', 'VII.9.3 '):
    m = re.match(r'^(ENCH-[A-Z]-\d+) — ([^|]+) \| ([^|]+) \| (\d+) PM; (CMP-ETH-01 ×\d) \| (.+)$', l)
    if m:
        ench.append(OD(id=m.group(1), name=m.group(2).strip(), requirement=m.group(3).strip(), prep_pm=int(m.group(4)),
                       materials=m.group(5), activation=m.group(6)))
R['enchantments'] = OD(ref='VII.9.2', extracted=True, requirements='TAL-P-MAG-INC, Lancio III, M-49 Incantamento CAP>=13, ricetta, oggetto con IP>0',
                       per_charge='1 ora, OGG-021 2 pagine, PM+materiali all’avvio, prova M-49', outcomes=OD(success=1, critical=1, failure=0, fumble='0 e -1 IP oggetto'),
                       recipes=ench,
                       focus_OBJ_MAG_01=OD(ref='VII.9.3', holds='1 carica di un profilo istantaneo conosciuto con CAP richiesto <=14 (no evocazioni, controllo, dosi)',
                                           production='2 ore, FOC-MAG-01/02, CMP-ETH-01 ×3, PM del profilo +2'),
                       removal='REM-ENCH-01: 10 min, M-49, nessun PM')
sig = []
for l in sec('VII.10.1 ', 'VII.10.2 '):
    m = re.match(r'^(SIG-\d+) \| ([^|]+) \| (\d+) \| ([^|]+) \| (.+)$', l)
    if m:
        sig.append(OD(id=m.group(1), name=m.group(2), pm=int(m.group(3)), materials=m.group(4), effect=m.group(5)))
R['seals'] = OD(ref='VII.10', extracted=True, requirements='TAL-P-MAG-SIG, M-49 Incisione CAP>=14, Lancio IV, voce, gesto, OGG-021, superficie 1 m²',
                time='1 ora', duration='24 ore', recognition='M-49 Riconoscimento simboli, 1 AP, contro risultato conservato',
                destroy='interazione 1 AP', removal='REM-SIG-01: 10 min, M-49', items=sig)
meth = []
for l in sec('VII.11.3 ', 'VII.11.4 '):
    if ' | ' in l and not l.startswith('Campi'):
        a, b = l.split(' | ', 1)
        meth.append(OD(method=a, cost=b))
R['alchemy'] = OD(ref='VII.11', production='1 ora/dose; PM del profilo + CMP-ALC-01 ×2, CMP-ETH-01 ×1, 50 ml acqua; DOS-MAG-01; OGG-021, OGG-033, LAB-MAG-01',
                  outcomes=OD(success=1, critical='1 (stessa intensità)', failure=0, fumble='0 + 10 min pulizia'),
                  storage='24 ore, 1 posto riserva produttore; dose 80 ml/80 g; contenitore pieno 0,13 kg',
                  cooldown='ricostituenti e lucidità: 1 effetto utile ogni 4 ore per corpo e famiglia, fra produttori',
                  poison='valido 1 minuto o fino al primo attacco risolto; se >=1 PF netto: M-3 Veleni imposta 0 AP vs risultato conservato; parità protegge il bersaglio',
                  use_methods=meth)
# --- VII.12 Custom (estratti)
cus = []
for l in sec('VII.12.1 ', 'VII.12.2 '):
    m = re.match(r'^(CUS-[A-Z]{3}) \| ([^|]+) \| \+(\d) PM$', l)
    if m:
        cus.append(OD(id=m.group(1), transform=m.group(2), pm_add=int(m.group(3))))
dl = []
for l in sec('VII.12.3 ', 'VII.12.4 '):
    m = re.match(r'^(INC-CUS-BASE-01-0\d) \| PM (\d+) \| AP (\d+) \| Gittata (\d+) m \| Lordo (\S+)$', l)
    if m:
        dl.append(OD(id=m.group(1), pm=int(m.group(2)), ap=int(m.group(3)), range_m=int(m.group(4)), gross=m.group(5)))
R['custom'] = OD(ref='VII.12', extracted=True, requirements='TAL-P-MAG-CUS, Lancio III, M-49 Interpretazione simbolica; fonte con tutti i 5 Gradi',
                 research='8 ore, OGG-021, OGG-022, CMP-ETH-01 ×3, 4 PM all’avvio; prova M-49', one_transform=True,
                 excluded=['preparazioni', 'Patti', 'evocazioni', 'Custom come fonte'], transforms=cus,
                 dardo_lungo=OD(mother='INC-CUS-BASE-01', source='INC-UNI-DAR', transform='CUS-GIT', grades=dl))
R['_meta']['count'] = len([k for k in R if not k.startswith('_')])
with open(os.path.join(OUT, 'casting_rules.json'), 'w', encoding='utf-8') as fh:
    json.dump(R, fh, ensure_ascii=False, indent=1)
print('sections', R['_meta']['count'], 'pm', len(pm), 'lm', len(lm), 'lan', len(lan), 'h', len(h), 'cr', len(cr), 'kt', len(kt),
      'con', len(con), 'comb', len(comb), 'tacc', len(tacc), 'evo', len(evo), 'ench', len(ench), 'sig', len(sig), 'cus', len(cus), 'dl', len(dl))
