# Issues – Capitolo VII (LB1) – D_cap07

Evidenze riproducibili con `python3 -I checks.py` (output in `checks_output.txt`: 5527 asserzioni superate, 0 fallite, 1 avviso).
Conteggi tutti coerenti con il manuale (52/260/104/832/98, VII.14). Nessun errore di aritmetica nelle tabelle pubblicate
(matrici VII.1.3/3.1/3.4, Conoscenza/SPELL, PWR 25/40/65, G 13/10, T 8/12/12, esempio VII.5.3, Dardo lungo = Dardo+CUS-GIT).

## A. Bilanciamento (resa per PM rispetto ai pari Grado)

**VII-01 [INCOERENZA fra parti – bilanciamento] Impulso d'interfaccia domina Dardo di risonanza.**
VII.13.34 vs VII.13.4. Stessi PM e AP a ogni Grado; IV: IMP 2D4 (5,0) vs DAR 1D6 (3,5); V: 2D6 (7,0) vs 2D4 (5,0)
(+43%/+40% danno medio, danno/PM 1,17 vs 0,83). Linee locali: i SINC IMP costano quanto il principale e danno +1 Target al
Lancio locale; i SINC DAR costano +1 PM rispetto al principale (SC01-01: 3 PM vs 2) con lo stesso danno e solo +2 m;
a VIII IMP 2D6+2 (9,0) vs DAR 2D6. Unico contrappeso: Fumble IMP −1 IP al CAT, gittata IMP più corta ai Gradi I–II.
Correzione: allineare IMP-04/05 a 1D6/2D4 (o dare a DAR il +1 Target e PM pari al principale nei SINC).

**VII-02 [INCOERENZA – bilanciamento] Schermo d'interfaccia domina Manto protettivo.**
Grado I–V, stessi PM/AP: SCH riduce 1/2/3/4/5 per 1/1/2/2/3 round; MAN assorbe 1/1/2/2/3 "fino al prossimo turno".
SINC: SCH-SC01-05 riduce 5 (6 PM), MAN-SC01-05 assorbe 3 (6 PM). Rendita MAN 0,33–0,50 PF/PM vs SCH 0,50–0,83.
MAN ha in più solo il bersaglio altrui (SC02). Correzione: portare MAN a 1/2/3/4/5 o ridurre SCH.

**VII-03 [ERRORE di design – opzione inutile] Artigli di risonanza I peggiora l'attacco a mani nude.**
VII.13.45: il lordo "sostituisce quello del colpo"; REF-NU base = 2 Contundente (Sez. 02). ART-01 = lordo 1 (2 PM, 1 AP)
→ −1 per attacco; ART-02 1D3 = media 2,0 (nessun guadagno). Solo da III c'è un vantaggio (+0,5/attacco).
Correzione: ART-01 1D3+1 o "lordo max(profilo, REF-NU)".

**VII-04 [NOTA – bilanciamento] Gradi nulli (stesso profilo del precedente, costo maggiore o uguale).**
Rilevati confrontando il testo normalizzato dei record: INC-NER-VEL-05 = VEL-04 (+1 PM); INC-NER-MEM-05 = MEM-04 (5 min, +2 PM);
SINC-BIA-DEC-SC01-06 e SC02-06 = -05 (stesso PM 9: acquisto da 1 G e 1 unità di conoscenza senza effetto, serve solo per sbloccare VII);
SINC-ALI-LEN-SC02-02 = -01 (+1 PM); SINC-ALI-LEN-SC02-04 = -03 (+1 PM, +1 AP: peggiore). Inoltre SINC-ALI-SON-SC01-04..08:
portata reale sempre ≤1 m, cambia solo la "gittata nominale". Correzione: dare a ciascun Grado un incremento reale.

**VII-05 [NOTA – bilanciamento] Salto di costo al Grado V.** 35 linee su 52 crescono 1,1,1,2 PM (Grado V +2): la resa cala al V per
effetti lineari (Ricucitura 0,80 → 0,71 PF/PM; Velo, Ombra, Vigore, Stigma calano quasi monotonicamente: Vigore 0,50→0,29).
In generale la resa per PM non cresce con il Grado: i Gradi superiori comprano gittata/durata, non efficienza.

**VII-06 [NOTA – bilanciamento] Effetti a bersaglio esclusivo (contromisure di catalogo chiuse).**
Cerchio di avversione (VII.13.7) applica il malus SOLO agli attacchi di EVO-DEM (Ombra servitrice); Dose antidotica
(VII.13.50) compensa SOLO il malus di INC-ALC-VEL. Senza quei nemici le due catene (10 Gradi + 32 SINC) sono inutili.
Al contrario Veleno velante V (−3 M-14 per 5 minuti, 7 PM preparati) supera Velo dei sensi V (−2 per 2 turni, 6 PM).

**VII-07 [NOTA – bilanciamento/videogioco] Il Target dei Gradi nuovi parte da 7.** Ogni Lancio è una Macro M-MGKg separata
che parte normalmente da 7 (VII.1.3, IV.4.1). P(3d6 riesce) 0,162 a T7 contro 0,5 a T10: il danno atteso per PM di DAR-05 a T7
(0,14) è un terzo di DAR-03 a T10 (0,44). È un "malus di Grado" implicito e forte che rende preferibili i Gradi bassi già
allenati; da esplicitare nel testo e da tenere nel bilanciamento di qualunque IA/AI di gioco.

## B. Coerenza costi / PM disponibili

**VII-08 [INCOERENZA fra parti] Occulto Innato: PM indipendenti dal CAP.** Per SCU-04 FAT è P3, mentre PM Base dipende solo da FAT
(II.2.4). Un Occulto legale a Lancio V–VII può avere FAT 3 → PM Base 5: Dardo-05 e Manto/Velo/Ombra-05 (6 PM) non sono lanciabili
nemmeno una volta (4 record a V; a VI 8 record, 4 anche con +2 PM; a VII 10 record, 8 anche con +2). Per le altre Scuole un
lanciatore bilanciato (FAT = CAP) copre sempre il costo massimo del proprio Grado (verificato); con FAT minimo legale a Lancio VIII
(FAT 16, PM 13) 2–8 SINC VIII da 14–15 PM restano fuori portata senza la capacità +2 PM.
Correzione: soglia minima FAT per l'Occulto, oppure PM Occulti ridotti. → Decisione D1.

**VII-09 [NOTA] Lanci per riserva piena.** PM Base con FAT=CAP: 9/9/10/11/12/13/13/15 (Lancio I–VIII). Lanci del costo
min/med/max del Grado: I 9/4/2 … V 3/1/1, VI–VIII 2/1/1. SINC VIII (7–15 PM): 1 lancio con 15 PM, 1–3 con il tetto 25.
Recupero 1 istanza/ora = floor((COG+FAT)/6). La magia di alto Grado è quindi "1 uso per riposo": va confermato come intento.

**VII-10 [NOTA] Riserva Zero quasi inaccessibile ai Gradi I.** Con L=I solo 9/156 record costano ≤1 PM; con L=V 579/780.
Coerente col testo (costo ≤ L), ma va segnalato al design.

## C. Struttura dati / determinismo

**VII-11 [LACUNA per videogioco] Catalogo non normalizzato.** I 1092 record usano ≥30 layout (etichette "Uso", "PM",
"Esecuzione", "MAG-PRE…", ordine variabile, campi posizionali senza etichetta in Dardo/Velo). La durata non è estraibile in modo
uniforme per 150 principali e 432 SINC (sta nel contratto o nel testo madre), gli AP dei rituali sono "N/A/n.a./non previsti".
Correzione: pubblicare una tabella normalizzata (ID, PM, AP, tempo, gittata_m, durata{valore,unità,ancoraggio}, area, prova, effetto{tipo,valore}).

**VII-12 [AMBIGUITÀ che blocca] Durate in turni.** Cinque diciture: "n round" (163), "inizio n° turno successivo" (16),
"inizio del n° prossimo turno" (15), "fino al (secondo) prossimo turno" (10), "inizio del prossimo turno" (1). La convenzione è
definita solo dentro VII.13.1; VII.2.6 dice che le durate in turni "identificano il lanciatore o il bersaglio" senza dire quale.
Per Manto SC02 (su altri) non si sa di chi è il turno. Correzione: un solo formato {n, anchor: caster|target, edge: start|end}.

**VII-13 [NOTA] Deroghe di record alla matrice VII.3.4.** SINC-NER-DEB-SC02-01 richiede CAP 12/Lancio II/principale II
(SC02 disponibile dal principale II); INC-NER-VEL-SC02 richiede INC-NER-VEL-04 anche per i locali I–III ("gate IV").
Coerenti con "la specifica prevale", ma un motore deve leggere il gate di SC (`access_from_principal`), non solo la matrice.

**VII-14 [NOTA] AP decrescenti.** SINC-ALI-SON-SC01-06, SC02-06 e SINC-ALI-LEN-SC02-06: AP 2→1 salendo di Grado (miglioria non
dichiarata come tale; altrove gli AP crescono). Confermare.

**VII-15 [LACUNA per videogioco] Effetti qualitativi.** 18 madri (Figura di luce, Eco del commiato, Acqua limpida, Scioglimento,
Vincolo ematico, Suggerimento, Incubo, Nota dimenticata, Legame simpatetico, Barriera, Sonde, Lente, Patto, Intesa, Senso,
Branchie, Antidoto, Tracciante) producono informazione, illusioni o comportamenti senza valore numerico: in un videogioco
richiedono un modello di "fatti" del mondo (cosa si rileva, cosa crede un PNG). Non sono indeterminati nel testo, ma non
sono implementabili senza quel modello.

**VII-16 [NOTA] Effetti non deterministici.** 60 record con dadi di danno; 189 con resistenza imposta contrapposta (M-39, M-3);
42 con Schivata. Nessun effetto casuale oltre a questi; Critico non aumenta mai gli effetti (VII.2.4) – positivo per il motore.

**VII-17 [NOTA] Ridondanze.** Gate "P1+P2≥34" (Lancio VII) e "P1+P2+P3≥48" (Lancio VIII) equivalgono esattamente alle soglie
CAP 17 e 18; R_mag ha la stessa formula di SPELL Base; in VII.2.8 il paragrafo sul risultato da conservare è ripetuto due volte,
in VII.4.1 "I requisiti valgono anche nell'uso" e il costo dello sviluppo compaiono due volte. Editoriale.

**VII-18 [NOTA] Cura in combattimento solo via dosi.** Ricucitura vitale e Cura del legame sono rituali di 10 minuti; l'unica
cura a 1 AP è la Dose ricostituente (prodotta prima, 1 effetto/4 h per corpo). Coerente, ma è una scelta di design rilevante.

## Decisioni per l'autore

- **D1 (VII-08)** Occulto Innato senza FAT nei nodi I–VII: (a) richiedere FAT ≥ X per i Lanci Occulti; (b) ridurre di 1–2 i PM dei
  profili Occulti; (c) accettare che l'Occulto a FAT basso dipenda da bonus PM/Riserva Zero.
- **D2 (VII-01/02)** Le Scuole Aliena devono essere strettamente più efficienti delle condivise (IMP>DAR, SCH>MAN)? (a) no, allineare;
  (b) sì, come compenso del vincolo coppia/IP: dichiararlo.
- **D3 (VII-04)** Gradi nulli: (a) dare a ogni Grado un incremento; (b) ammetterli come "gradini di sblocco" ma senza costo PM superiore.
- **D4 (VII-03)** Artigli I–II: (a) alzare il lordo; (b) "non inferiore a REF-NU"; (c) lasciarli come conversione di tipo (Tagliente).
- **D5 (VII-07)** Il Target dei Gradi nuovi a 7 è voluto? (a) sì, documentarlo; (b) una nuova M-MGK eredita il valore della precedente −k.
- **D6 (VII-12)** Formato unico delle durate in turni e ancoraggio (lanciatore o bersaglio).
- **D7 (VII-06)** Le contromisure "chiuse" (Cerchio solo vs EVO-DEM, Antidoto solo vs Veleno velante) vanno estese a famiglie più ampie?
- **D8 (VII-09)** Confermare la cadenza voluta: SINC VIII ≈ 1 lancio per riserva piena anche a tetto 25 (13–15 PM).
