# Capitolo VI – Anomalie verificate (C_cap06)

Esito numerico: tutte le tabelle e matrici del Cap. VI ricalcolabili sono **corrette** (checks.py: 583 asserzioni superate, 0 fallite). In particolare: VI.15.1 (30 valori), VI.15.2 (28), VI.15.3 (24), VI.15.4 (12 righe, comprese le % di zero PF), griglie di salti, cadute, danno, acquisto metri, distanza+copertura, conteggi del catalogo, tutti i derivati di II per 10 PNG, 6 FAM, 5 corpi EVO e 5 CAV, PWR e quote I/E, capienze e prezzi degli assetti. Nessun ERRORE matematico trovato. Le anomalie seguenti riguardano design, coerenza e determinismo.

## Anomalie

**VI-01 – NOTA (design, impatto sul bilanciamento)** – VI.4.3 + I.3.3 ("prevale il margine maggiore. Se anche i margini sono pari, prevale R più basso").
Evidenza (enumerazione esatta, checks.py §6): per ogni Target d'Attacco 4–17 e ogni grado G −3..+3, P(colpo | Td = Ta) = P(colpo | Td = Ta+1) (91 casi su 91), es. T12: D12 = D13 = 42,87%; T9: D9 = D10 = 28,93%. Causa: con Td = Ta+1 il margine del Difensore cresce di 1 ma, a margini pari, lo spareggio "R più basso" premia ora l'Attaccante; i due effetti si compensano esattamente. Non esiste un piatto analogo per +1 all'Attacco (asimmetria). Un +1 alla Difesa (bonus SC, Talento) è quindi inutile esattamente nel caso più frequente (Difensore pari all'Attaccante). La tabella VI.15.1 (Difese 6/9/12/15/18) non lo mostra.
Correzione proposta: vedi Decisione D1 (es. spareggio a margini pari = Target maggiore, oppure parità diretta al Difensore senza confronto di R in Attacco/Difesa).

**VI-02 – AMBIGUITÀ che blocca il determinismo** – VI.1.2 "Per una parità, la Guida fissa una sola volta l'ordine relativo". Nessun criterio. Proposta: COO maggiore, poi COG, poi seme casuale registrato (Decisione D2).

**VI-03 – AMBIGUITÀ che blocca il determinismo** – "Una sola prova iniziale quando l'esecuzione è incerta; un gesto certo riesce senza dadi" (VI.3.6 Correre, VI.3.8 Arrampicarsi, VI.3.9–10 Salti, VI.3.11 Nuoto, VI.8.6 Riassetto, VI.14.2 Arresto, VI.13.2 conduzione). Il motore non può stabilire l'incertezza: l'esito cambia radicalmente l'economia (es. Correre senza tiro = 4 m/AP garantiti). Proposta: Decisione D3.

**VI-04 – AMBIGUITÀ** – VI.2.4 conta come offensiva "manovra contro un avversario non consenziente". Non è detto se **ACT-M8-PRESA-MNT** (mantenimento a 1 AP) e **ACT-M8-SVIN-01** (Svincolamento contro il controllore) consumino la quota. Con 3 caselle per ciclo, mantenere una Presa per più turni cambia il numero di attacchi disponibili. Proposta: Decisione D5.

**VI-05 – LACUNA per videogioco** – VI.8.1 "Le coperture sono fasce nominali valutate dalla Guida dalla scena, senza misurazione al centimetro". Serve un algoritmo geometrico (es. frazione di raggi bloccati verso i punti della sagoma: 0 / ≤25 / ≤50 / ≤75 / 100%) con soglie esplicite. Idem per "terreno difficile", "spazio sufficiente", "segnale accessibile".

**VI-06 – AMBIGUITÀ (tempo)** – Timer in secondi dentro la scansione a turni: apnea a intervalli di 6 s (VI.8.6), Paura "6 secondi consecutivi senza percezione" e durata 1 min (VI.9.4), veleno a minuti (VI.9.5). XIV.2.3 impone un calendario unico ("la scadenza mantiene la stessa posizione temporale attraverso i round"), ma un turno non ha un timestamp entro il round. Proposta: timestamp = (round, posizione nell'ordine d'Iniziativa); scadenza di un timer di 6k s = stessa posizione k round dopo (Decisione D6).

**VI-07 – AMBIGUITÀ** – VI.8.4 "H è l'altezza effettiva di caduta libera in metri" con Lordo = 2 × max(0, H − 1): per H non intero (2,5 m) si ottiene lordo frazionario (3) o non intero (H = 2,25 → 2,5). Nessun arrotondamento prescritto (I.1.6 richiede il punto indicato dalla formula). Proposta: H = floor dell'altezza in metri (coerente con la griglia 1 m).

**VI-08 – INCOERENZA fra parti** – VI.11.4 Stabilizzazione d'emergenza: "AP: 2, proprio turno", nessun tempo fuori combattimento. Schermo della Guida, pag. 2: "Stabilizzare: M-9 Medicina d'emergenza, 2 AP / 12 secondi". Il 12 s compare in VI.9.2 solo per Arrestare Emorragia. Correzione: aggiungere "Fuori scontro: 12 s" a VI.11.4 oppure togliere "/ 12 secondi" dallo Schermo.

**VI-09 – NOTA (design/economia AP)** – Correre (VI.3.6): 1 AP = credito di 4 m; "Una nuova fase paga una nuova azione"; acquisto ordinario (VI.3.4): 1 AP = 2 m. Ogni fase rettilinea può essere riaperta in un'altra direzione, quindi in ogni movimento eretto non furtivo l'acquisto è dominato (es. 9 AP ⇒ 36 m + G con Correre contro 18 m + G acquistando). Non è un loop, ma rende l'acquisto residuale (solo Prono/furtivo/nuoto/arrampicata). Collegato a VI-03.

**VI-10 – AMBIGUITÀ** – VI.12.3: per famigli/evocazioni il Movimento gratuito "si rinnova per ciclo AP del controllore", ma il contatore diagonale K "riparte da zero soltanto all'inizio del round successivo" (VI.3.2). Non è detto se K della presenza segua il round o il ciclo del controllore. Proposta: K segue lo stesso rinnovo di G della presenza.

**VI-11 – LACUNA / stato non definito** – VI.11.1 tratta solo il "vivente portato a zero PF **dal danno**" e VI.12.6 le evocazioni ordinarie. Non è definito: (a) il soggetto non vivente non evocato (costrutti, corpi ostili non viventi) a 0 PF; (b) se una perdita diretta (pulsazione di Emorragia, veleno, REF-RESP-01) che porta a 0 PF conti come "danno" ai fini di COND-001/002 (XIV.8.1 lo implica solo per eventi a soggetto già a 0 PF). Il motore deve sapere quale stato assegnare.

**VI-12 – AMBIGUITÀ (economia AP)** – Più mantenimenti obbligatori all'inizio del turno (ACT-M8-PRESA-MNT, ACT-M1-CLIMB-MNT, ACT-M1-SWIM-MNT: "dopo il rinnovo e prima delle altre azioni") con AP insufficienti per tutti: ordine e scelta non specificati (es. 1 AP, aggrappato e in Presa: quale cessa?). Proposta: il giocatore sceglie l'ordine; i non pagati cessano subito.

**VI-13 – NOTA** – VI.15.3 WF-FAS-18 raffica "AP medi ciclo 7/3" presuppone 6 raffiche per caricatore da 20 e lo **scarto delle 2 cartucce residue** prima della sostituzione (verificato: (6·2+2)/6 = 7/3); l'ipotesi non è dichiarata (le 2 cartucce potrebbero servire per 2 colpi singoli).

**VI-14 – LACUNA** – VI.14.3 "Arrestare in crociera o passare da crociera a manovra richiede M-35 a difficoltà −2": costo AP non indicato (VI.14.2 dà 1 AP solo ad arresto in manovra e frenata d'emergenza). Proposta: 1 AP, comprensivo della conduzione del round.

**VI-15 – LACUNA per videogioco** – Sorpresa e consapevolezza (VI.1.3) sono valutate dalla Guida su "informazioni precedenti, avvisi ... segnali realmente accessibili"; la procedura numerica esiste solo contro una M-30 attiva (VI.1.4). Un motore necessita di un modello percettivo (linea di vista, raggio Visione/Lux, PP contro difficoltà 7/9/11 di II.4.3).

**VI-16 – NOTA (Anti-Stacking)** – Nel Cap. VI i malus rinviano a I.1.5 ("stessa funzione") o a "penalità equivalente peggiore" (VI.8.2, VI.13.4, VI.14.4), senza definire la funzione. Solo XIV.3.1 chiarisce: "Due o più penalità che modificano lo stesso Target sono equivalenti ... si applica soltanto la peggiore". Conseguenza da implementare: per prova, una sola penalità (con p = r + c già sommato) e un solo bonus; es. attaccante Prono (−1) che tira oltre R dietro copertura media: solo −4, non −5. Conviene ripeterlo in VI.4.1 (Decisione D7).

**VI-17 – NOTA** – VI.16.3 benefici SINC "una Parata nativa M-6 per round", "un Attacco nativo M-5 per round", mentre le presenze operano per ciclo AP del controllore (VI.12.3). Due basi temporali per lo stesso corpo: con variazioni d'Iniziativa il "round" e il "ciclo" non coincidono.

**VI-18 – LACUNA (generazione di nuove schede)** – Le Macro dei famigli seguono esattamente min(6, floor(CAP)) (regola dichiarata solo per il Custom, VI.16.5), quelle dei corpi EVO floor(CAP) senza tetto; le Macro dei CAV e dei PNG sono valori assegnati ≤ CAP (es. CAV-001 M-1 10 con CAP 12, M-5 6 con CAP 12) senza regola. Un generatore procedurale non può derivare nuove cavalcature/PNG coerenti.

**VI-19 – NOTA** – VI.15.2 Svantaggio III: "Colpo CR 3" e "CR 3–5" stampati entrambi 8,79% ma diversi in valore esatto (checks.py conferma CR 3–5 > CR 3); il testo avverte già sugli arrotondamenti. Nessuna correzione necessaria.

**VI-20 – NOTA (verifica exploit/loop: esito negativo)** – Verificato sul testo che non esistono loop nell'economia AP: (1) fuori turno solo reazioni autorizzate, gli AP residui non bastano (VI.2.3); (2) nessun attacco d'opportunità (VI.7.4); (3) Atterraggio controllato una volta per episodio; (4) dispositivi: innesco solo al primo ingresso **volontario**, il movimento forzato non innesca (nessuna catena Spintone→trappola); (5) azioni a 0 AP (Rilascio, istruzione semplice, prove imposte) non generano risorse; (6) aumenti del budget non restituiscono AP consumati (II.2.6, VI.2.1); (7) variazioni d'Iniziativa non danno un secondo turno nel round; (8) sostituire una presenza non azzera AP né quota (VI.12.3); (9) quota offensiva massima 3 indipendente dagli AP (VI.15.4: 9 e 15 AP danno le stesse 3 azioni). Unico effetto di bordo legittimo: passando da ultimo a primo nell'ordine si ottengono due turni consecutivi (due rinnovi ravvicinati).

## Decisioni per l'autore

- **D1 (VI-01)** Spareggio Attacco/Difesa a margini pari: (a) lasciare "R più basso" (attuale; +1 alla Difesa inefficace a Td = Ta); (b) a margini pari vince il Target maggiore; (c) in Attacco/Difesa i margini pari sono sempre parità ⇒ Difensore (rimuove il piatto, abbassa le probabilità di colpo).
- **D2 (VI-02)** Parità d'Iniziativa: (a) COO, poi COG, poi seme; (b) PG prima dei PNG; (c) tiro 1D6 registrato.
- **D3 (VI-03)** "Prova solo se incerta" nel motore: (a) in scansione tattica si tira sempre; (b) si tira solo con un modificatore o condizione attiva (terreno, Prono, carico, Stordimento, pericolo); (c) soglia: si tira se P(successo) < 100% con T operativo.
- **D4 (VI-05)** Copertura: (a) raycast su punti della sagoma con soglie 25/50/75; (b) celle-ostacolo tipizzate (mezzo muro = COV-001, ecc.); (c) mantenere scelta manuale del game master.
- **D5 (VI-04)** Quota offensiva: Mantenere Presa e Svincolamento contano? (a) nessuno dei due; (b) solo Svincolamento; (c) entrambi.
- **D6 (VI-06)** Timer in secondi nella scansione: (a) timestamp (round, slot d'Iniziativa); (b) tutti i timer scadono a fine round; (c) a fine turno del soggetto.
- **D7 (VI-16)** Confermare che tutte le penalità a uno stesso Target sono equivalenti (una sola penalità + un solo bonus per prova) e citarlo in VI.4.1? (a) sì; (b) no, definire famiglie di funzione (postura, distanza/copertura, stato mentale, stabilità).
- **D8 (VI-09)** Correre: (a) invariato; (b) una sola fase di Corsa per turno; (c) Correre aggiunge 4 m ma conta come metri acquistati (P) e non cumula oltre 2 fasi.
- **D9 (VI-11)** Non viventi a 0 PF: (a) distrutti/inerti immediatamente; (b) record di categoria in XII/XIV; (c) applicare VI.11 tranne Instabilità.
