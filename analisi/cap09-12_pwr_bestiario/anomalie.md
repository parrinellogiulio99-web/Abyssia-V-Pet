# Issues F_cap09_12 – Cap. IX (PWR/GDR/incontri) e Cap. XII (Bestiario)

Esito checks.py: **5105 asserzioni superate, 7 fallite** (1 errore di ID, 5 monotonia, 1 adeguatezza). Tutti i 156 corpi, le 80 tipologie, le 80 configurazioni, le fasi II, le tabelle di danno/probabilità, le scale, le tariffe e le ricompense sono **aritmeticamente corretti** e coincidono con `final_compositions.json` e `phase2.json`. Le anomalie riguardano coerenza dei riferimenti e, soprattutto, l'**adeguatezza** del PWR come misura di difficoltà.

---

## A. Anomalie verificate

### IX-01 [INCOERENZA fra parti] IX.6.2 cita l'ID sbagliato
- Posizione: IX.6.2 «si consideri PNG-N01 Custode di VI.16.7: I 293; … E = 20 e totale 313».
- Evidenza: in VI.16.7 e XII.14.2 PNG-N01 = «Testimone locale», PWR 241 (I 240, E 1). I 293 / E 20 / 313 e quote 93,61/6,39 appartengono a **PNG-N02 «Custode degli accessi»** (Sez.02 riga 12489). Il randello WM-01 e ARM-001 sono dotazione di PNG-N02 (XII.14.1).
- Correzione: sostituire «PNG-N01» con «PNG-N02».

### IX-02 [INCOERENZA fra parti] Riferimento normativo residuo «R presenza»
- Posizione: XII.2.5 «si utilizza il contributo di R presenza e la migliore configurazione offensiva legalmente disponibile».
- Evidenza: «R presenza» non è definito in IX né in XII; il Registro LB1 (riga 311) dichiara «La matrice storica di R presenza e offesa candidata è sostituita dal raccordo P4.7». Inoltre «migliore configurazione offensiva» contrasta con IX.12.3–4 (si conta la fonte – 5 PWR per Grado – e la configurazione *realmente disponibile*).
- Correzione: «si utilizza il contributo della fonte secondo IX.12.3 nella configurazione realmente disponibile (IX.12.4)».

### IX-03 [INCOERENZA fra parti] Rinvio errato a IX.9
- Posizione: XII.2.11 «Lato alleato» – «La media Q rimane riferita ai soli PG, secondo IX.9.» IX.9 è «Corruzione e stato narrativo»; la regola è in IX.11.5/IX.11.7 (IX.12.7 la cita correttamente come IX.11).
- Correzione: «secondo IX.11».

### IX-04 [NOTA] Refusi e ordine dei Pilastri
- IX.10.7 «sviluppati nelil catalogo qualitativa»; IX.11.2 «Grado determinato dalil catalogo»; IX.10.10 «Negozziatore».
- IX.3.2 elenca i Pilastri come STR, COO, TAG, VIT, INT, COG, EGO, CAR, FAT, diverso dall'ordine canonico degli array (STR/COO/TAG/VIT/FAT/INT/EGO/CAR/COG, I e XII.3.2). Innocuo per la somma, rischioso per chi implementa leggendo IX.
- Correzione: uniformare all'ordine canonico.

### IX-05 [ERRORE di calibrazione / LACUNA per videogioco] Riferimento Q = 50 incompatibile con qualunque PG legale → 69/80 configurazioni al Grado 16
- Posizione: IX.11.8 (tabella Q 50) e XII.15.3 (80 configurazioni «Q 50, A 0»).
- Evidenza (checks.py): ricalcolo indipendente di T, ρ, Grado: **69/80 al Grado 16** (dato noto confermato), distribuzione {1:3, 2:2, 3:1, 6:1, 12:1, 13:1, 14:1, 15:1, 16:69}. Solo **7/80** configurazioni ricadono nel Grado nominale del proprio riferimento.
  - Ogni Archetipo BO-01…BO-25 ha già un subtotale intrinseco di **359** (IX.6.1, verificato da III.2.2), il soggetto sintetico minimo 273 (IX.6.2), il PNG civile più debole 241. Q = 50 non è raggiungibile da nessun PG: un singolo PG vale ≥ 7× il Q di riferimento.
  - Nel catalogo una creatura con tutti i Pilastri ≥ 7 vale almeno 9×21 = 189 PWR solo di Pilastri: un singolo OST-S13 (283) supera il budget del Grado 16 per 2 PG (170).
  - Il budget nominale minimo (Grado 01, 2 PG) è 20, ma solo 4 tipologie su 80 hanno PWR < 40 (S01 6, S02 4, S04 27, S03 33,5).
  - Il Registro LB1 (righe 49 e 361) spiega l'origine: le 80 composizioni sono state **conservate dal modello storico** e i PWR ricalcolati col modello corrente senza riclassificarle; le etichette «riferimento NN» sono quindi residui.
  - Il Q che massimizza la coincidenza col Grado nominale è **Q = 284**, e anche così solo 26/80 coincidono; il Q implicito per centrare ciascun riferimento va da 1,8 a 389 (mediana 270): non esiste un Q unico coerente.
- Correzione proposta: rigenerare le 80 configurazioni con Q realistico (p.es. Q = 359 per PG appena creati, più righe per traguardi di Grado) e scegliere composizioni il cui ρ cada nel Grado nominale; in alternativa dichiarare la tabella «solo esempio aritmetico» e rimuovere la colonna «riferimento = Grado nominale».

### IX-06 [INCOERENZA interna] Configurazioni non monotone rispetto al Grado nominale
- Posizione: XII.15.3, per ogni n.
- Evidenza: T d'ingresso ordinato per riferimento presenta 6/5/5/4/4 inversioni (n=2…6). Esempio n=2: riferimento 03 T=283, riferimento 04 T=178; **riferimento 10 (nominale «Dura») = OST-S01 con T = 6**, Grado effettivo 01. n=4 riferimento 09 = OST-G03 (378) dopo riferimento 08 (763,5).
- Correzione: riordinare o sostituire le composizioni (vedi IX-05).

### IX-07 [LACUNA per videogioco] Discontinuità della soglia 7 (cliff 0 → 21)
- Posizione: IX.3.2 (c_P = 0 se v < 7, 3v se v ≥ 7), applicata identica ai mostri (XII.6.4).
- Evidenza: OST-S01 (Pilastri 2–6, PF 3, 1 attacco da 2) = **6 PWR**; OST-S13 (Pilastri 7–10, PF 9, 1D6+1) = **283 PWR** (47×), con capacità di combattimento di pochi multipli. Un Pilastro da 6 a 7 vale +21, da 7 a 18 vale +3 per punto. La distribuzione dei Singoli ha un vuoto 46,5→97,5 e PWR < 40 solo per i corpi con tutti i Pilastri < 7.
- Impatto: budget bassi (Gradi 1–8 con Q piccoli) non sono componibili; piccoli cambi di statistica (variante «+1 STR») fanno saltare di Grado un incontro.
- Correzione (decisione autore): contributo continuo (p.es. 3·max(0, v−k) o 3v per ogni v) oppure soglia più bassa per le creature.

### IX-08 [LACUNA per videogioco] Il PWR non misura la pressione di combattimento (azione economy, focus fire, hit probability)
- Evidenza (checks.py, analisi informativa):
  - Il **73,6%** del PWR del catalogo deriva dai Pilastri, solo il **3,6%** dall'offesa nativa. INT, EGO, CAR, COG pesano 3×valore come STR anche in un incontro puramente fisico (la selezione «pertinente» di IX.11.10 è lasciata alla Guida).
  - Macro < 7 valgono 0 ma determinano il Target d'attacco (probabilità di colpo XII.8.5: da 2% a 97%).
  - PF crescono in modo non lineare (scala PF: indice 7 → 5 PF, indice 27 → 30 PF, più bonus nativi fino a +30) mentre il PWR cresce linearmente: i corpi con statistiche alte sono sottostimati.
  - Proxy «danno atteso per ciclo × PF totali» (contro Difesa pagata 11, PA 1): Spearman con PWR = 0,888 sull'ordine, ma il rapporto proxy/PWR ha mediana 0,158 nei Singoli e 1,818 nei Boss (≈ 11×). **OST-G05** (3 corpi PF 7/9/6, 1D6) = 678 PWR ≈ **OST-B05** (1 corpo PF 56, 3D6 PEN 2, PA 3, 12 AP, 4 facoltà) = 695 PWR: proxy 41 vs 1651 (×40).
  - La somma lineare dei Gruppi (XII.9.1, «nessun moltiplicatore») ignora la legge quadratica di Lanchester e il focus fire: N corpi fragili perdono output a ogni uccisione, un corpo unico no (e viceversa la presenza di più turni concentra il fuoco sul PG più debole).
  - Il numero di colpi (Σ min(3, ⌊AP/AP_attacco⌋)), la Schivata che consuma lo stesso budget AP, la portata 12 m vs 1 m, la PA che dimezza al massimo il danno, non entrano nel PWR (sono nel «pannello qualitativo» [G]).
- Il manuale stesso lo dichiara (IX.7.5, XII.4.5, XII.15.4: il Grado «non è una probabilità di vittoria»). Per un videogioco però serve una stima numerica affidabile: il PWR va usato come indice di *potenza contabile*, non come difficoltà.
- Correzione proposta: affiancare un indice di difficoltà dedicato (p.es. EHP × DPR attesi, con hit probability da Target/Difesa e PA/PEN reali dei PG; aggregazione Lanchester per i gruppi) e calibrare i 16 Gradi su simulazioni.

### IX-09 [INCOERENZA di metrica] PG e creature misurati con metri diversi nello stesso ρ
- Posizione: IX.4.2–4.3 (arma/armatura = Gate, danno e PA non danno PWR), IX.6.3 («la media del danno … non introduce un moltiplicatore generale») vs XII.6.4 (creature: offesa = 4×danno medio/AP, PA nativa = 4×PA).
- Evidenza: PA 1 vale **10 PWR** su un PNG/PG (ARM-001, Gate 10) e **4 PWR** su una creatura; un attacco da 2 danni a 1 AP vale **9** come randello WM-01 (Gate 9) e **4** come colpo naturale. IX.12.10 ammette «criteri specifici» per le facoltà native, ma il risultato è che T e G non sono nella stessa unità.
- Correzione: unificare (valutare anche le armi dei PG con la formula d'offesa, o dare alle armi naturali un «Gate equivalente»).

### IX-10 [INCOERENZA fra classe e potenza] Le classi non sono ordinate per PWR
- Evidenza: Singoli fino a 682 (OST-S38) > Mini Boss Singoli 469–677 e > Boss Singoli 568–973 (B01 568). Il manuale lo ammette (XII.3.1), ma i premi (B = 1/4/8) premiano la classe, non la potenza: un Boss da 568 PWR (quindi ρ minore) dà un premio base doppio (320 vs 160 PExp) rispetto a un Mini Boss da 677 PWR.
- Impatto videogioco: exploit di farming (scegliere i Boss più deboli per PExp/rischio).
- Correzione/decisione: legare B anche al PWR (o garantire PWR(Boss) ≥ PWR(MB) ≥ PWR(Singolo) per costruzione).

### IX-11 [LACUNA per videogioco] Campagna Lunga non riproducibile con il catalogo ai Q plausibili
- Posizione: XII.15.2 (Singoli Gradi 5–8, Gruppi/MB/Boss Gradi 9–12).
- Evidenza (n = 4): con Q = 50 0/10 Boss e 0/10 MB da soli nei Gradi 9–12 (tutti 16); con Q = 359 (PG appena creati) solo 1/10 Boss (Gradi 3–12), 1/10 MB, 3/20 Gruppi nei Gradi 9–12 e **0/40 Singoli** nei Gradi 5–8 (max Grado 4). Con la crescita dei PG fino al Grado XXXIII il PWR più alto del catalogo (OST-G20, 3668,5) diventa insufficiente («campo finito», XII.5.3).
- Conseguenza: i 16.960 PExp attesi presuppongono Gradi effettivi che il catalogo non produce da solo; servono composizioni multiple o varianti, non descritte.
- Correzione: tabella di composizioni per fasce di Q del party e/o generatore di varianti con PWR ricalcolato.

### IX-12 [NOTA] Coefficiente 2/3 sempre ridotto a 0,5
- NAT-F01, F11 (2/3 one-shot) e F02 ((2/3)×s) passano per floor½ → **0,5** in ogni caso (s ≤ 1). Il valore 2/3 non ha mai effetto osservabile; meglio scrivere 0,5 o cambiare la regola di arrotondamento.

### IX-13 [NOTA] Saturazione delle ricompense
- 40·⌊(g−1)/4⌋ cambia solo a g = 5, 9, 13: ρ = 1,45 e ρ = 11,14 (6 PG riferimento 16) danno lo stesso premio. Con Q = 50, 69/80 configurazioni pagano il massimo. In un videogioco non c'è incentivo/compensazione per incontri molto oltre la soglia (né rischio limitato da un tetto di ρ).

### IX-14 [AMBIGUITÀ che blocca l'implementazione deterministica] «Potenza pertinente allo scenario»
- Posizione: IX.11.10, XII.1.8 – inclusione di Pilastri, Macro, capacità «quando sostengono metodi … realmente pertinenti».
- Evidenza: non esiste una tabella metodo→Pilastri/Macro→scenario; G e T cambiano a seconda del giudizio (es. includere o no CAR/EGO in uno scontro). Nessuno dei 156 corpi e delle 80 configurazioni applica una selezione (usano il PWR totale).
- Proposta default: PWR operativo completo (come fa il catalogo), oppure mappa esplicita ambito→Pilastri/Macro pertinenti.

### IX-15 [AMBIGUITÀ] Selezione delle due Definizioni GDR e priorità
- IX.10.2/10.4: con più di due funzioni si scelgono «le due più rappresentative»; priorità basata su «orientamento effettivo, risultati, affidabilità»; quantità di PWR «non determina automaticamente». Non deterministico. Nei corpi del catalogo le GDR sono assegnate a mano (tutte esistono nel catalogo IX.10.10 – verificato).

### IX-16 [NOTA] Riferimento dei bonus oltre il tetto
- Il «noto» include i bonus nativi PF/AP come incrementi diretti (1 per punto effettivo). Nel catalogo nessun corpo supera i tetti (verificato), quindi «effettivo» = nominale; la regola va però implementata con il clamp (PF ≤ 60, AP ≤ 15) per le varianti.

---

## B. Conferme (nessuna anomalia)
- Tabelle IX.3.2, tariffa IX.3.10, oggetto 18+5×5 = 43, 8 fasce contigue, 16 Gradi contigui con nominale al centro (salvo Grado 01 = 0,20 per costruzione), matrici budget IX.11.6/IX.11.8 = n·ρn·Q, IX.11.9 (G 200, Q 50).
- IX.6.1: 25 BO, Pilastri 243 e Macro 116 riprodotti dagli array di III.2.2 (inclusa M-MGK1). IX.6.2–6.7: tutti gli esempi numerici corretti.
- PNG-N01…N10: PWR, quote e derivati verificati.
- XII.8.4 (14×4 medie) e XII.8.5 (16 probabilità, enumerazione 216×216 con gerarchia I.3 e stallo al Difensore): tutti entro l'arrotondamento.
- 156 corpi: 11 parametri derivati × 156 = 0 errori; PWR noto/nativo/totale 156/156; tipologie 80/80; MB09 1703,5, MB10 2455,5, B10 1883,5; 9 fasi II = phase2.json; soglie floor(PF/2) e tabella XII.11.1 coerenti.
- 80 configurazioni: T, ρ (4 decimali), Grado, corpi, AP, colpi massimi, T fase II, Grado massimo, premio: 80/80 e identiche a final_compositions.json.
- Ricompense: tabella = formula; Campagna 3.840+5.280+3.840+4.000 = 16.960; +3.040 = 20.000; 107 incontri; 107/55 = 1,945 ≈ 1,95.

---

## C. Decisioni per l'autore

1. **Q di riferimento** (IX-05/06/11): (a) sostituire Q = 50 con Q dei PG appena creati (≈ 359) e rigenerare le 80 configurazioni; (b) più tabelle per traguardi di Grado PG (I, X, XX, XXXIII); (c) lasciare Q = 50 come puro esempio aritmetico e togliere le etichette di Grado nominale.
2. **Soglia 7** (IX-07): (a) mantenere il cliff; (b) contributo continuo 3·v per tutti i valori; (c) soglia diversa per creature (es. 3).
3. **PWR come difficoltà** (IX-08): (a) il PWR resta solo «potenza contabile» e il videogioco usa un indice di difficoltà separato (EHP×DPR, Lanchester); (b) introdurre nel PWR termini per AP/colpi, Target d'attacco e PF effettivi; (c) aggiungere un moltiplicatore per numero di attori (es. √N o N^0,5 sul gruppo).
4. **Unità comune armi/armature vs attacchi naturali** (IX-09): (a) Gate per tutti; (b) formula d'offesa/PA per tutti; (c) tabella di conversione.
5. **Premi e classi** (IX-10/13): (a) B legato alla classe (attuale); (b) B legato al PWR; (c) vincolo costruttivo di PWR crescente per classe; e se introdurre un tetto o una scala oltre ρ 1,65.
6. **Pertinenza allo scenario** (IX-14): (a) PWR operativo completo; (b) mappa ambito→Pilastri/Macro; (c) lasciare alla Guida (non deterministico).
7. **Scelta delle due Definizioni GDR** (IX-15): criterio di ordinamento deterministico (PWR delle fonti che la sostengono? frequenza d'uso?).
