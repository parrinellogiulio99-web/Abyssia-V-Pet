# Spec di implementazione – Capitolo VII Magia e specializzazioni (LB1)

Fonte: `txtA/3D6_ABYSSIS_Sezione_03_Capitolo_VII.txt` (righe 1–5571). Dati macchina in `data/`:
`spells.json` (52 madri + 260 Gradi principali), `sub_spells.json` (104 Sub-Qualità + 832 SINC),
`schools.json`, `school_capabilities.json` (98), `affinities.json`, `casting_rules.json`.
I JSON del catalogo sono generati da `parse_ch7.py` (stdlib); `casting_rules.json` da `build_static.py`.
Legenda: **[D]** deterministico, **[G]** lasciato alla Guida/narrativo, **[R]** casuale (dadi).
Il motore (3D6, R≤T riesce, Critico 3, Fumble 18, MdS, contrapposte) è quello di I; qui solo ciò che VII aggiunge.

---------------------------------------------------------------------------------------------------
## 1. Modello dati

```
School   {id SCU-01..07, p1,p2,p3, method, support}                       (VII.1.2/1.4)
Mother   {id INC-<SCU>-<XXX>, schools[], pool, contract, type, tags, text}  52   (VII.13)
SubQual  {id <mother>-SC01|SC02, mother, access_from_principal (I, II o IV)} 104  (VII.3.2)
Principal{id <mother>-0g (g=1..5), cap_min=10+g, lancio=g, predecessor, pm, ap, range, duration, effect} 260
SubSpell {id SINC-<...>-SCxx-0g (g=1..8), sub_quality, cap_min=10+g, lancio=g, h_required=(g<=5?1:2),
          arch_v=(g>=6), principal_ref=<mother>-0min(g,5), prev_local, pm, ap, ...}            832
```
ID: il suffisso `-0g` è il Grado dell'elemento, distinto dal numero di corpo evocato (`EVO-xxx-0n`) (VII.14).
Le Scuole ammesse sono quelle del record madre; un ID condiviso fra Scuole ha un solo archivio di acquisti (VII.1.4, VII.14).

**Attenzione:** il catalogo usa ≥30 layout di riga diversi (etichette, ordine e campi variabili). I campi
`pm`, `ap`, `range_m`, `duration`, `effect.*` sono estratti per regex; il testo integrale resta in `raw`/`fields`.
Durate dei rituali e tempi spesso stanno solo nel testo madre o nel contratto (`time_min` null = vedere contratto).

---------------------------------------------------------------------------------------------------
## 2. Scuole, CAP e Lanci (VII.1) [D]

| SCU | Scuola | P1 | P2 | P3 | Metodo |
|---|---|---|---|---|---|
| 01 | Bianca | FAT | INT | EGO | rituale (+istantanei nominati); libro OGG-021 |
| 02 | Nera | EGO | FAT | INT | idem; libro delle ombre |
| 03 | Elementare | INT | FAT | VIT | innato; affinità + FOC-MAG-01/02 |
| 04 | Occulto Innato | CAR | EGO | FAT | innato, solo istantanei condivisi; FOC-MAG-01; tipo Luce/Oscurità/Magico standard fisso |
| 05 | Tecnologia Aliena | COG | FAT | INT | protocolli tramite coppia INN/CAT (COP-ALI-01..10) |
| 06 | Animalista | FAT | CAR | VIT | innato + rituali di legame |
| 07 | Alchimista | FAT | COG | COO | preparazione (VII.11) |

```
CAP_lancio(s, g) = floor((P1+P2)/2)                         se g <= 7     (attuali per l'uso, permanenti per lo sviluppo)
                 = min(18, floor((P1+P2+P3)/3) + 2)         se g == 8
Lancio g richiede: CAP >= 10+g; Grado personaggio >= [I,V,IX,XIII,XVII,XXI,XXVI,XXXI][g-1];
                   Lancio g-1 della stessa Scuola; g=7: P1+P2>=34; g=8: P1+P2+P3>=48; g>=6: Architettura V.
```
(i Gate VII/VIII sono matematicamente equivalenti alle soglie CAP 17/18.) Ogni Lancio è una Macro distinta
M-MGKg con proprio valore permanente (parte normalmente da 7; IV.4.1, VII.1.3). La prova di un elemento usa
il valore operativo della M-MGK del Lancio indicato dal record (= Grado) → Target; il CAP serve solo da soglia.
Primo accesso: Elementare sceglie primaria (Acqua/Terra/Fuoco/Aria); Occulto tipo del Dardo; Animalista e
Alchimista registrano un dominio iniziale (non esclusivo). Supporti: impedimento totale blocca, parziale = malus scritto.

---------------------------------------------------------------------------------------------------
## 3. Apprendimento (VII.3)

### 3.1 Acquisti [D]
```
buyPrincipal(m, g): requires school∈m.schools legal, Lancio g (same school), CAP_att>=10+g,
                    all grades 1..g-1 of m owned, 1 G compatibile, freeKnowledge>=1, source, 1 h studio.
   g==1 => +1 accesso SC gratuito fra quelle con access_from_principal<=I.
buySub(sq, g): principal m owned up to min(g,5) (+ record gate: VEL-SC02 richiede INC-NER-VEL-04;
               SINC-NER-DEB-SC02-01 richiede CAP 12/Lancio II/principale II),
               access(sq), H(sq) >= (g<=5?1:2), Lancio g, CAP>=10+g, g>=6 => Arch V, prev local owned,
               1 G, freeKnowledge>=1, 1 h studio.
accessSQ: (a) incluso nel primo G; (b) 1 delle 6 scelte iniziali (Lancio I); (c) 2 G generici (no G vincolati),
          completato in avanzamento di Grado o 8 h studio (blocchi >=1 h). Occupa 0 conoscenza.
```
Costi tipici: linea principale 5 G; + linea locale I–VIII = 13 G/13 unità; principale + locale I–V = 10 G (VII.3.4).
Ogni Grado (principale o locale) = 1 unità di conoscenza, 5 PWR (25/40/65), 2 pagine di libro (10/16).
G generici possono anche dare +1 a una Macro (III.3.4); G vincolati Arch. V solo acquisti principali/locali.

### 3.2 Maestrie / CR / Erudizione (VII.3.3) [D]
- H su SC: 1ª = Vantaggio I, 2ª = Vantaggio II complessivo (mai III). Max 2 H per SC, max 3 SC con H per madre.
- CR (richiede >=1 H): Critico su 3 → 3–4 → 3–4–5 (max 2). Fumble resta 18. Critici 4/5 non danno i 15 PExp.
- Erudizione: ritiro una volta di un Fallimento Ordinario (non Fumble) con stessa configurazione; il nuovo
  risultato vale anche se peggiore; riserva comune IV.6, ricarica ogni 24 h di gioco.
- I benefici valgono solo se la prova usa effettivamente la SC assegnata (dichiarata in VII.2.1).

### 3.3 Conoscenza, SPELL, riserva (VII.3.5–6, VII.9.1) [D]
```
KnowledgeMax = floor((FAT+INT+EGO+COG)/3)  [permanenti] + bonus espliciti (cap. Scuola +1/+2 vincolati)
SPELL        = floor((FAT+INT+EGO+COG)/8)  [attuali]   -> numero di MADRI attive (repertorio)
R_mag        = floor((FAT+INT+EGO+COG)/8)  [attuali]   -> istanze dose/carica/sigillo valide del produttore
```
Tabella di controllo: somma 12/24/36/48/60/72 → Conoscenza 4/8/12/16/20/24, SPELL 1/3/4/6/7/9.
Cambio repertorio: 1 h consecutiva; interrotto = nessun cambio. Riduzione di capienza: elementi oltre il limite
sospesi secondo priorità registrata (predecessori prima). Un elemento si esegue solo se la madre è nel repertorio
(o con OBJ-MAG-01).

---------------------------------------------------------------------------------------------------
## 4. Esecuzione (VII.2)

### 4.1 Pipeline [D salvo dove indicato]
```
cast(caster, elem, school, sq, targets):
  1 declare(full profile of ONE element; no mixing of grades/elements)        # VII.2.1, VII.2.7
  2 verify: owned, predecessors, Lancio/CAP attuale (stessa Scuola), H se locale, mother in repertoire,
            supports (voce/mano/focus/libro/coppia), components, offensive quota (<=3 per ciclo AP)
     fail -> not started (nothing consumed)
  3 pay: PM (+PF/PS/componenti se scritti) after legality, before dice; rituals: all'avvio.
     AP del profilo = costo complessivo. Riserva Zero opzionale (4.2).
  4 response: target declares Difesa (MAG-ATT: Schivata 1 AP, mai Parata) or imposed resistance
     (MAG-MEN: M-39 a 0 AP, senza Schivata/PA)
  5 Target = valore operativo M-MGK<Lancio> + modificatori validi; H -> Vantaggio; CR -> range critico
  6 roll (I); Success/Equal -> effect; if opposed must also win; persistent tie -> defender/status quo
     Critical: no automatic bonus; Fumble: no effect, only written consequences
  7 log: categoria, dadi, Target, MdS (per effetti contrastabili in seguito), costi, durata
```
Interruzione (VII.2.8): perdita di una condizione → tentativo interrotto; istantaneo già pagato perde i costi;
rituale interrotto non salva progresso. Il danno non interrompe da solo.

### 4.2 Riserva Zero (VII.2.3) [D]
`if PM_cur==0 and usesThisScene==0 and 0<cost<=L(max Lancio della Scuola)`: paga ogni PM con 2 PF o 2 PS (mix per unità),
residuo ≥1 PF e ≥1 PS; consumata all'avvio. Non crea PM, non paga mantenimenti.

### 4.3 Contratti (VII.2.5) – testo integrale in `casting_rules.contracts`
MAG-INS (istantaneo su consenziente/oggetto), MAG-ATT (attacco diretto, Schivata 1 AP, no Parata, coperture VI.8),
MAG-MEN (M-39 imposta 0 AP), MAG-MAT (materia inerte), MAG-RIT (10 min, CMP-RIT-01 ×1, non in combattimento),
MAG-GRP (RIT + assistente; interruzione assistente = malus scritto), MAG-LEG (30 min, OGG-006 al posto di CMP-RIT-01),
MAG-PRE (produzione VII.11). Procedura propria: INC-BIA-MAN, -LUC, INC-NER-VEL, INC-UNI-DAR, INC-BIA-CUR, INC-NER-DEB, INC-ELE-MAT, INC-ALI-SON (nessun CMP-RIT-01 per analogia).

### 4.4 Durate, schermature, cumulo (VII.2.6–7) [D/ambiguo]
- Minuti/ore tempo reale; round VI.1.1; fuori combattimento le durate di Manto/Schermo in turni/round = intervalli di 6 s.
- "Inizio del n° prossimo turno": copre i n−1 turni interi successivi e scade all'inizio del n-esimo (convenzione in VII.13.1).
  Il catalogo usa 5 diciture (n round 163; "inizio n° turno successivo" 16; "inizio del n° prossimo turno" 15;
  "fino al (secondo) prossimo turno" 10; "inizio del prossimo turno" 1) — vedi issue VII-08.
- Schermature post-netto (INC-BIA-MAN, INC-ALI-SCH, ENCH-O-02): primo evento di danno netto positivo dopo PA e rapporto;
  più istanze sulla stessa risorsa: si applica solo la maggiore, tutte consumate; minimo 0.
- Un elemento per esecuzione; effetti identici → Anti-Stacking; frequenze contano le esecuzioni avviate.

### 4.5 Rapporti elementari e ordine del danno (VII.5) [D]
```
k = {R:0.5, N:1, V:1.5}[matrix[damageType][targetTrait]]       (affinities.json)
sottoelemento -> sua primaria (tipo e tratto); R+V -> N; R multipli non si moltiplicano; immunità -> 0
corpo:     dmg = floor(max(0, gross - PA_eff) * k) ; poi schermature post-netto    (PA personale <= 50% lordo, VI)
struttura: PA struttura -> k -> conversione IP (VI)
```
Ciclo: Acqua>Fuoco>Terra>Aria>Acqua (V); ciascuna resiste a sé e all'elemento che la batte; Luce/Oscurità V reciproca;
Magico standard sempre N. Esempio verificato: Fuoco 7, PA 2 → Terra 7, Acqua 2.
Tratti: CEL Luce, DEM Oscurità, ELM primaria (+immunità a primaria e 3 sottoelementi), OSS nessuno.

---------------------------------------------------------------------------------------------------
## 5. Catalogo (VII.13) – regole di lettura [D]
- Per madre: 5 principali (CAP 11–15, Lancio I–V), 2 SC, 2×8 SINC (CAP 11–18, H 1/1/1/1/1/2/2/2, Arch. V da VI).
- Costi PM: principali tipici 2/3/4/5/7 (35 linee) o 2/3/4/5/6 (16 linee); evocazioni 4/5/6/7/9; SINC VIII 7–15.
  PM non decrescente su tutte le 156 linee (verificato). AP ∈ {1,2,3} per gli istantanei, null per rituali/produzioni.
- SINC I–V costa = principale di pari Grado in 428/520 casi, di più negli altri.
- Profili: si applica integralmente il Grado dichiarato; chi possiede un Grado superiore può usare quelli inferiori.
- Evocazioni (BIA-EVO, NER-EVO, NER-OSS, ELE-EVO): corpo 01,01,02,02,03 per I–V; 04,04,05 per VI–VIII (verificato).
- Famiglie per Scuola (VII.14): condivise 5, Bianca 11, Nera 10, Elementare 6, Aliena 7, Animalista 7, Alchimista 6.
- Pool Occulto = Manto, Luce guida, Velo, Dardo, Ombra della paura.

Funzioni numeriche principali (Grado I→V): Dardo lordo 2,1D4,1D6,1D6,2D4 (PEN 0); Impulso 2,1D4,1D6,2D4,2D6;
Manto assorbe 1,1,2,2,3; Schermo 1,2,3,4,5; Ricucitura 1–5 PF (rito 10 min); Cura del legame 1,2,3,4,6 (solo famiglio);
Dose ricostituente/lucidità 1–5 PF/PS (1 AP d'uso, 1 effetto/4 h/corpo); Velo −1,−1,−2,−2,−2 M-14; Ombra −1,−1,−1,−2,−2
agli attacchi contro il lanciatore; Stigma +1,+1,+1,+2,+2 PC; Vigore +1..+2 M-1; Veleno −1..−3 M-14.

---------------------------------------------------------------------------------------------------
## 6. Capacità di Scuola (VII.4) [D]
Solo Architettura V, famiglia primaria; 7 capacità × 2 sviluppi per Scuola = 98. Sviluppo 1: CAP≥11 + Talento accesso I;
sviluppo 2: CAP≥14 + sviluppo 1; 1 unità +1 Scuola ciascuno, 5 PWR; il 2° **sostituisce** il valore del 1°.
Valori (`value` = sviluppo): durate preparatorie ≥10 min al 90%/80% (ceil al minuto, min 1); Conoscenza +1/+2 vincolata;
compensazione malus Fatica/Veglia 1/2 (mai bonus residuo); Massimo PM +1/+2 (entro 25, non ricarica);
Target +1/+2 una volta per round (Elementare, Occulto, Aliena) dichiarato prima dei dadi; Sigillo di cura +1/+2 PF
(1/24 h); Sigillo di indebolimento +1/+2 round (1/24 h); Voce riconoscibile 10/20 m; ecc.

---------------------------------------------------------------------------------------------------
## 7. Sottosistemi

**Coppie Aliene (VII.6)**: 1 coppia per accesso; INN installato + CAT in mano, ciascuna ≥1 IP per nuovi protocolli
(eccezione Ricucitura del circuito); varianti COP-ALI-01..10 (bonus fissi: +1 m Sonda d'integrità, +1 m³ Sonda ambientale,
+1 m Faro...).

**Ibridazione (VII.7)**: Arch. V, Grado XXI, Lancio VI primario, CAP prim ≥16, CAP sec ≥11, niente Lancio VIII.
1 T (incl. Lancio I sec.); sec. II–V 1 T ciascuno (CAP 12–15). Primario max VII (rinuncia permanente a VIII → tutti i SINC VIII
indisponibili). T: 8 / 12 / 12 per i tre percorsi (verificato).

**Compagni (VII.8)**: una sola presenza controllata; comando udibile ≤5 m (10/20 con capacità); nessun turno autonomo:
ogni azione costa AP al controllore E al residuo nominale della creatura; attacchi nella quota offensiva (≤3/ciclo).
Metodi: attacco 1 AP (M-5), movimento gratuito/1 AP per 2 m, Schivata/Parata 1 AP, resistenze imposte 0 AP.
Famigli: PA 0, PEN 0, attacco 1 AP lordo 1 Contundente; 6 modelli (VI.16.2). Evocazioni: PA 0, PEN 0, attacco 1 AP,
cessano a 0 PF/scadenza/congedo/incapacità del controllore.

**Incantamenti (VII.9.2–3)**: TAL-P-MAG-INC, Lancio III, M-49 CAP≥13; 1 h e PM+materiali per carica; max 3 cariche per oggetto;
riuscita/Critico = 1 carica; Fumble −1 IP. ENCH-W-01 (3 PM; attivazione 1 PM: converte il tipo del colpo), ENCH-A-01
(4 PM; 1 AP+2 PM: +1 PA fino al primo evento o 30 min), ENCH-O-01 (2 PM; luce 2 m 10 min), ENCH-O-02 (3 PM; 1 AP+2 PM: schermo 1 PF un round).
OBJ-MAG-01: 1 carica di un istantaneo con CAP ≤14 (2 h, PM profilo +2).

**Sigilli (VII.10)**: TAL-P-MAG-SIG, M-49 CAP≥14, Lancio IV; 1 h; SIG-01..04 (4–5 PM), durata 24 h, riserva del produttore.

**Alchimia (VII.11)**: 1 h/dose, PM del profilo + CMP-ALC-01×2 + CMP-ETH-01×1 + 50 ml acqua; dose 24 h; uso 1 AP;
ricostituenti e lucidità 1 effetto/4 h per corpo e famiglia. Veleno: su arma T/P, 1 min o primo attacco; se ≥1 PF netto
→ M-3 Veleni imposta vs risultato di produzione conservato (parità protegge).

**Custom (VII.12)**: una trasformazione su tutti e 5 i Gradi: CUS-GIT (+2 m, +1 PM), CUS-DUR (durata ×2, +2 PM),
CUS-TEM (rituale ≥10 min dimezzato, min 5, +2 PM). Ricerca 8 h, 4 PM, M-49. Dardo lungo INC-CUS-BASE-01 = Dardo + CUS-GIT (verificato).

---------------------------------------------------------------------------------------------------
## 8. Determinismo
- [R] 60 record con dadi di danno; 189 con resistenza imposta (prova contrapposta); 42 con Difesa (Schivata).
- [G]/qualitativi: 18 madri hanno effetti senza valori numerici (illusioni, messaggi, divinazioni, comunicazione animale,
  diagnosi): richiedono un modello informativo del mondo di gioco (vedi issues).
- Riferimenti esplicitamente alla Guida: solo 2 (congedo del famiglio, ancoraggio Orologio di Decantazione).
