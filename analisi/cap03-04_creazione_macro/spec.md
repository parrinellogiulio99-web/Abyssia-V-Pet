# 3D6 ABYSSIS LB1, Capitoli III e IV: specifica per l'implementazione

Ambito: LB1 Sezione 01, righe 1239–4349 (III.1–III.5, IV.1–IV.7). Riferimenti incrociati al Cap. II (scale, CAP), al Cap. V (Talenti passivi), al Cap. VII (capacità di Scuola) e al Cap. VIII (Censo), usati solo per i ricalcoli.
Dati macchina: `data/*.json`, generati da `build_data.py` (parser del testo) e verificati da `checks.py`.
Convenzione: [D] = deterministico; [G] = lasciato alla Guida o al giudizio narrativo; [C] = scelta del giocatore, con dominio enumerabile.

---
## 1. Modello dati minimo

```
Pillars[9]      ordine fisso STR,COO,TAG,VIT,FAT,INT,EGO,CAR,COG (III.2.1, II.1.1); interi 1..18
Macro           id M-1..M-53 (ordinarie) | M-MGK1..8 (Lanci); campi: category general|combat|lancio, polo 1..5,
                node [A,B] (ordinarie) | school (Lanci), prerequisite root | or[any_of]
MacroState      {id, possessed:bool, permanent:int, source, unlock_source}
SC              id SC-Mxxx-yy (madre M-xxx, destinazione yy), 251 record; nessun valore numerico proprio
SCState         {sc_id, source, limitation?, S:0..2, CR:0..2, erudition_assigned:bool}
Grants ledger   per fonte: P,M,T,R,G(generic),Gb(bound),S,H,CR,uso(Erudizione),U,Sc,P3,T-Ln; con stato pending/consumed
InitialReserveM int (parte dei 32 M non assegnabile); destinazioni = 12 Macro iniziali; tetto 11 anche in seguito
PendingM        lista M di progressione non assegnati (senza scadenza)
Grade           1..33; PExp spent/balance
```
Regola generale (III intro): una concessione attribuisce solo ciò che la sua fonte indica. Gli elementi collegati vanno acquisiti a parte.

## 2. CAP e valori (II.1.3–5, IV.1.1, IV.5.1) [D]
- `CAP_ord(m) = (P[A]+P[B])/2` senza arrotondamento: il mezzo punto si conserva.
- `CAP_lancio(n≤7) = floor((P[A]+P[B])/2)`; `CAP_lancio(8) = min(18, floor((A+B+C)/3)+2)`. I nodi delle Scuole SCU-01..07 sono in `lanci.json.schools`.
- Valore permanente: intero. Ogni M dà +1 solo se `permanent+1 ≤ CAP` (CAP 12,5 consente al massimo 12).
- `operational = min(permanent, CAP_attuale)`. Può valere x,5 quando il CAP scende sotto il permanente. Il Target frazionario si legge con floor (I, r.429).
- Senza Possesso: `operational = min(6, CAP)`, solo se la procedura autorizza l'uso generale (IV.1.3). Non è sviluppabile e non soddisfa prerequisiti.
- `Macro ≥ N` = Possesso + operativo ≥ N. Bonus al Target e Vantaggi non contano (IV.2.1).
- Un +1 a un Pilastro dà +0,5 al CAP delle Macro collegate. Una perdita conserva l'addestramento (II.1.5).

## 3. Creazione (III.1)
### 3.1 Pacchetto [D] (III.1.2, `creation_rules.json`)
| Elemento | Valore |
|---|---|
| Pilastri | base 7 ×9 + 18 P; max 11 alla creazione; somma 81 prima dei benefici di Sottoclasse |
| Macro | 12 possedute, base 7, + 32 M; max 11 e ≤ CAP; somma attesa 12·7+32 = 116 (senza riserva) |
| Composizione | 6 professionali + 2 da Origine + 2 da Background + 2 da Religione/Dogma; nessuna Macro libera |
| SC | 6 accessi distinti; non consumano R; ammessi anche con madre operativa < 10 |
| Talento | 1 T iniziale (passivo o trasversale compatibile, oppure Talento di accesso magico) |
| Sottoclasse | I–III: 1 percorso della propria Architettura; IV: 2 moduli distinti; V: 1 Scuola primaria |
| Risorse | PF/PS/PM pieni al Massimo; AP primo budget (VI); Reputazione 0; PC 0 |

- Lancio I alla creazione: è autorizzato dal Talento, occupa una delle 6 posizioni professionali e riceve M dal budget di 32. Non è una tredicesima Macro. Richiede `CAP_lancio ≥ 11`, quindi A = B = 11: 8 dei 18 P vanno sui due Pilastri della Scuola.
- Gli M non applicabili vanno nella riserva iniziale. Nessun residuo si converte in T, R, G, S, H, denaro o altro (III.1.7).
- Riga I delle matrici: P, M e T sono già compresi nel pacchetto e **non si riaccreditano**. Le U e, per la V, Sc2 e G3 vincolati sono invece concessioni autonome (III.1.2, III.4.3).

### 3.2 Ordine della procedura (III.1.1) [D/C]
1. Archetipo BO-01..25 oppure BO-26 Custom; registrare l'Architettura (una sola, permanente).
2. 9 Pilastri; 6 Macro professionali (prima i predecessori).
3. Origine → Background → Religione/Dogma (algoritmo 3.3).
4. 32 M entro CAP e 11. Il resto va nella riserva.
5. 6 accessi SC.
6. Talento iniziale e Sottoclasse (V: Scuola + Sc2 + G3 vincolati + capacità iniziali).
7. Benefici iniziali di Sottoclasse, applicati una sola volta. Quelli senza destinazione restano in attesa (III.5.4).
8. Dotazione: KIT-BO, KIT-BG, oggetto personale, denaro = Crediti del Censo (VIII) meno gli acquisti espressi.
9. Derivati (Cap. II), Definizioni GDR [G], controllo della scheda (checklist III.1.9).

Le concessioni dello stesso momento si applicano nell'ordine che ne rende verificabile la legalità. Per esempio, il Talento di Lancio precede logicamente la Macro M-MGK1 professionale e la Sottoclasse Guerriero Mago.

### 3.3 Algoritmo delle fonti (III.1.6) [D/C]
```
owned = set(professional)
for src in (origin, background, religion):
    picks = []
    f = src.fixed
    if f not in owned and legal(f, owned): picks.append(f)
    else: picks.append(choose(legal(x) for x in src.pool if x not in owned))   # sostituzione della fissa
    picks.append(choose(legal(x) for x in src.pool if x not in owned|set(picks)))
    # fallback 1: Macro legali dei Poli rappresentati da fissa+pool; fallback 2: cambiare fonte dello stesso tipo
    owned |= picks   # applicare la fissa prima della scelta: OR-04 M-25 abilita M-36
legal(x, owned) = x non posseduta AND (x.prereq root OR any(p in owned for p in x.prereq.any_of))
```
Macro dipendenti: M-17←M-13|M-16; M-28←M-5|M-26; M-34←M-32|M-33; M-36←M-25|M-32. Le duplicazioni non danno compensi. Se una fissa viene sostituita, le scelte che ne dipendevano vanno riverificate.

### 3.4 Accessi iniziali (III.1.8)
Ogni accesso registra madre, ID, nome, fonte «creazione» ed eventuale limitazione nominativa: «Boschi» non si estende a pianure e colline (IV.1.2). Con Lancio I e un incantesimo noto, uno dei 6 accessi può diventare una Sub-Qualità ulteriore. La Sub-Qualità base del primo elemento di ogni incantesimo è separata dai 6 accessi. Una Maestria iniziale (S o uso di Erudizione) va sul **primo** dei 6 accessi elencati nei prefabbricati (III.2.1).

### 3.5 Archetipi (III.2.2, `archetypes.json`)
I 25 prefabbricati contengono: Architettura, orientamento (2 etichette), array dei Pilastri, 6 professionali con valore, 3 fonti × 2 Macro con valore, Talento, Sottoclasse o Scuola, 6 accessi (alcuni con «oppure» = un solo accesso a scelta), incantesimi, acquisti e parametri pubblicati (PF/PS/PM/AP, Iniziativa, Movimento, Carico, Crediti residui). I parametri pubblicati **includono** i bonus di Talento, Sottoclasse e Scuola:
- TAL-P-STR-01 +10 kg; TAL-P-COO-01 +1 Movimento; TAL-P-COG-01 +1 Iniziativa; TAL-P-EGO-01 +2 PS; TAL-P-VIT-01 incide solo sul recupero PF; TAL-P-INT-02 dà solo +1 Percezione Passiva situazionale.
- Campione: PF+1. Erudità accademica: PS+1. Specializzazione critica: AP+1. Guerriero Mago: PM+1. CAP-SCUxx-05-1: PM+1.
- `Massimo = min(tetto, max(0, Base_scala + Σ bonus diretti))`.
Cambiando fonti, le Macro escluse perdono i loro aumenti e gli aumenti senza destinazione vanno nella riserva. Valori calcolati non pubblicati (Vs, Visione, Percezione Passiva, Conoscenza, SPELL, recuperi): `data/archetypes_derived.json`.

### 3.6 Custom BO-26 (III.1.7)
Stessi budget. Nessun prezzo differenziato. Il PWR non finanzia acquisti. Il Custom magico deve soddisfare tutti i requisiti: Lancio I in posizione professionale, CAP 11.

## 4. Avanzamento (III.3)
### 4.1 Gradi e PExp [D] (`progression.json.grades`)
- 33 Gradi. Il Grado I è iniziale. II–XXXIII si comprano in ordine. Costo per fascia di 4 Gradi: 320, 400, 480, 560, 640, 720, 880, 1000. Cumulativo a XXXIII: 20.000.
- Fasce narrative: Principiante I–XI, Intermedio XII–XXII, Avanzato XXIII–XXXIII.
- Con PExp sufficienti per più Gradi, si applicano uno alla volta, completando ogni Grado prima del successivo. Oltre XXXIII il saldo non concede nulla.
- PExp, PWR, Crediti e concessioni non sono convertibili fra loro. Non serve un riposo di 8 h per salire di Grado.

### 4.2 Ordine dell'avanzamento (III.3.3) [D]
```
buy_grade(n): spend cost[n]; ledger += row(n, architecture) + subclass_box(n)
  1 applica P (Classe, Sottoclasse, P3)        2 ricalcola CAP, indici, derivati
  3 riserva iniziale: applica il massimo legalmente spendibile (destinazioni = 12 Macro iniziali, tetto 11)
  4 M maturati e PendingM                      5 altri acquisti (T, R, G, S, H, CR, Sc...) in ordine di predecessori
  6 modificatori diretti, Massimi/Correnti (un aumento del Massimo non riempie il Corrente), PWR
  7 tutto ciò che non è assegnabile resta registrato con fonte e vincoli, senza scadenza
```
Nessuna concessione di un Grado futuro è anticipabile. Le concessioni non si convertono fra loro. Un G generico destinato a +1 Macro si consuma solo quando l'aumento è applicabile.

### 4.3 Legenda delle concessioni (III.3.2)
P (+1 Pilastro, ≤ 18) · M (+1 permanente a una Macro posseduta, ≤ CAP) · T (Talento, Sub-Talento o accesso specialistico) · R (Marker ordinario) · G (Marker magico generico) · S (Maestria ordinaria su SC sbloccata) · H (Maestria magica su Sub-Qualità sbloccata) · U (unità di Sottoclasse) · CR (espansione critica; richiede una S) · PF/PS/PM/AP+n (diretti) · uso (Erudizione) · P3+1 (solo terzo Pilastro C della Scuola) · Sc (unità di capacità di Scuola) · T-Ln (T dedicata al Lancio n) · G vincolato (solo acquisti magici del tracciato; non finanzia +1 Macro né Sub-Qualità).
- T per le linee Macro: Gradi I–V del Talento della Macro con madre operativa 11..15. Sub-Talenti I–VIII con 11..18. I–V richiedono ≥ 1 S sulla SC; VI–VIII richiedono 5 Talenti della madre e 2 S (dettagli nel Cap. V).

### 4.4 Acquisti con Marker (III.3.4, IV.1.1) [D salvo tempi]
| Acquisto | Costo | Condizioni |
|---|---|---|
| Nuova Macro ordinaria | 1 R | prerequisiti, CAP ≥ 7, non posseduta → permanente 7 |
| Nuova SC | 2 R | madre posseduta e **operativa** ≥ 10 |
| Sub-Qualità base | inclusa nel primo elemento (1 G) | |
| Sub-Qualità ulteriore | 2 G generici | incantesimo/elemento noti |
| +1 Macro | 1 G generico | se immediatamente legale |
Gli acquisti di SC e Sub-Qualità si completano al passaggio di Grado oppure dopo 8 h non combattive: blocchi ≥ 1 h, interruzioni che conservano le ore, massimo 1 accesso per intervallo. «Metodo materialmente praticabile» è [G]. R e G non si mescolano. Se l'acquisto risulta illegale i Marker restano disponibili.

### 4.5 Premi (III.3.5–6)
- Dossier riuscito, per PG: Breve (16 segmenti) 40/80/120; Medio (48) 80/160/240; Lungo (64 o 80) 120/240/360, per difficoltà bassa/media/alta. Lunghezza e difficoltà le dichiara la Guida [G]. Bonus personale ≤ 40 [G]. Un Dossier fallito non dà il premio di completamento. PExp di incontro dal record, oppure dichiarati prima per un avversario improvvisato [G]. Ogni ricompensa vale una sola volta.
- Critico naturale: +15 PExp se il Risultato Definitivo è un 3 naturale. Una volta per PG, per destinazione (ID SC o Sub-Qualità, altrimenti ID Macro) e per Scena. CR sul 4 o sul 5 ed esiti automatici non contano. Che la prova sia «lecita e significativa» è [G]. In Sandbox l'accredito è immediato; in Missione va nel conteggio finale.
- Scala storica da 500: ×40. Migrazione (III.3.7): 500 → ×40; 30.000 → floor(2/3·x); 20.000 → invariato. Ricostruzione completa. Esempio verificato: 15.000 → 10.000 → Grado XXI (9.600) + 400 di saldo.

## 5. Matrici (III.4) (`progression.json`)
- I–IV: `matrix_I_IV[g][arch]` = dizionario delle concessioni. U = 2/3/3/2 ai Gradi I/XI/XXII/XXXIII. Totali verificati: I P22 T21 M45 S2; II P18 T9 M51 R8 G3 S1; III P20 T14 M43 G4 S6 H3; IV P18 T14 M46 R4 G4 S2 H2. Ognuna somma 90, più 10 U.
- V: tre tracciati. Classe P14 T5 M27 G3 (49). Scuola: T-Ln ×7 (V, IX, XIII, XVII, XXI, XXVI, XXXI), Sc 14, P3 7 (28). Incantesimi: G3 vincolati a I, V, IX, XIII, XVII, XXI, XXVI, XXXI (24). T generiche a VII/XIII/XXI/XXIX; G generici a IV/XIX/XXIX.
- Finestre dei Lanci (III.4.4 = V.5.3): Lancio n richiede Grado minimo I, V, IX, XIII, XVII, XXI, XXVI, XXXI; CAP 11..18; il predecessore n−1 della stessa Scuola; un Talento (T-Ln per la V, T generica per I–IV). I–IV arrivano al massimo a Lancio V. VIII: A+B ≥ 34 e A+B+C ≥ 48.
```
can_buy_lancio(n): grade ≥ win[n].grade AND CAP_lancio(n) ≥ 10+n AND owns(MGK[n-1], same school) AND T available
                   AND (arch == V or n ≤ 5)  → nuova M-MGKn a permanente 7 (se già posseduta resta il valore attuale)
```

## 6. Sottoclassi (III.5) (`subclasses.json`)
- I–III, caselle I/XI/XXII/XXXIII: Indomito, Campione, Guerriero Mago (I); Erudità accademica, Iniziato alla Magia (II); Specializzazione critica, Aspirante esoterico (III). 10 unità ciascuna (PF+2 conta 2).
- IV: due moduli tra A–E; il primo è quello alfabeticamente precedente. Calendario: I = 1.1 + 2.1; XI = 1.2, 1.3, 2.2; XXII = 1.4, 2.3, 2.4; XXXIII = 1.5, 2.5.
- Guerriero Mago, Iniziato alla Magia, Aspirante esoterico e modulo E richiedono Lancio I già legale alla scelta. Il loro G o H da solo non basta. Non danno la matrice V.
- I G dei percorsi sono generici, salvo vincolo. S, H, CR o uso senza destinazione restano in attesa fino al primo avanzamento con destinazione legale (III.5.4). Gli altri benefici della casella si applicano subito.

## 7. Macro e Sub-Competenze (IV.1–IV.3) (`macros.json`, `sub_competenze.json`)
- 61 Macro: 44 generali, 9 di combattimento (M-4..8, M-27..29, M-31), 8 Lanci. 53 ordinarie con 251 SC. Poli per sezione: 1 = M-1..8, 2 = M-9..24, 3 = M-25..36, 4 = M-37..47, 5 = M-48..53. 49 Root; 4 destinazioni OR con alternative Root, quindi grafo aciclico di profondità ≤ 1.
- La SC usa il valore operativo e il CAP della madre. Il metodo va dichiarato prima del tiro e non si può cambiare dopo. Un accesso senza S non dà Vantaggio.
- Usi generali senza Possesso (IV.1.3): resistenze imposte con M-3/M-39; resistenza ambientale generica con M-3 (senza bonus di SC); movimento, allerta e reazione corporea di base; Parata e Schivata ordinarie (VI). Armi, tecniche e fabbricazione richiedono Possesso + SC.
- Gate (IV.2.2): narrativo [G], meccanico, materiale, equipaggiamento, magico, alieno. La legalità si verifica prima di consumare la concessione. Una sospensione d'uso conserva acquisti e fonte (IV.2.1).
- Ogni record IV.3 contiene un «Raccordo» A/B, cioè gli impieghi nominati dei Talenti del Cap. V. Non concede capacità.

## 8. Lanci (IV.4) (`lanci.json`)
Accesso tramite Talento, senza R. Il Possesso non si trasferisce fra livelli o Scuole. Cinque modalità (emissione, incantamento/imbuizione, rituale, attivazione di supporti, interazione), disponibili solo se previste dal record. H, CR ed Erudizione vanno su incantesimo + Sub-Qualità nominati, mai su un Lancio intero, una Scuola o una modalità.

## 9. Maestrie, Critici, Erudizione (IV.6) [D]
- S: max 2 per SC; max 3 SC con Maestria per Macro. S1 = Vantaggio I; S2 = Vantaggio II complessivo. Consentita anche su una SC iniziale con operativo < 10.
- CR: richiede ≥ 1 S sulla SC; max 2. Intervallo critico: 3 → 3–4 → 3–5, sulla somma definitiva dei 3 dadi conservati. Il Fumble resta 18. Gli automatici non generano Critico.
- Erudizione: riserva comune di usi = Σ incrementi «uso», ciascuno assegnato a una SC nominata di una Macro posseduta. Ritiro della prova ordinaria fallita: max 1 per prova, stesso Target e stessa configurazione di dadi, nuovo risultato obbligatorio, Fumble non ritirabile. Si dichiara dopo il fallimento e prima delle conseguenze. Ricarica ogni 24 h, senza accumulo oltre il massimo.

## 10. Raccordi (IV.7) (`method_destinations.json`)
16 destinazioni obbligate dei metodi (es. CAT-M07 → SC-M007-07 o SC-M004-03 secondo l'assetto). 11 famiglie di materiali → SC di M-23. 7 Macro informative sui nemici. 25 conversioni dagli ambiti precedenti (un accesso → una sola destinazione, senza duplicazioni). Fabbricazione magica a fasi con Target separati: M-49 e il Lancio non si sommano.

## 11. Formule del Cap. II usate per i derivati [D]
PF = scala((STR+VIT+TAG)/2), tetto 60 · PS = scala((EGO+CAR)/2), tetto 30 · PM = scala(FAT/2+2), tetto 25 · AP = scala((COG+INT+COO)/8), tetto 15 · Iniziativa = floor((COG+COO)/2) · Movimento = floor((COO+TAG)/4+2) m/round · Vs = 1+floor((COO+VIT)/4) km/h · Carico = floor(STR·TAG/4+15) kg · Visione = floor((INT+COG)/2+1) m · Percezione Passiva = floor((INT+CAR+EGO+COG)/4) · Conoscenza = floor((FAT+INT+EGO+COG)_perm/3), max 24 · SPELL = floor((FAT+INT+EGO+COG)_att/8), max 9. Le scale sono in `external_refs.json.scales` (inizio fascia → Base).

## 12. Cosa resta alla Guida (non deterministico)
Lunghezza e difficoltà del Dossier, bonus ≤ 40, premi degli incontri improvvisati; «prova lecita e significativa» e confini della Scena per il premio del Critico; praticabilità materiale dell'addestramento di 8 h; Gate narrativi; Definizioni GDR (IX); migrazione con scala non documentata (sospesa); equivalenze degli oggetti obsoleti.
