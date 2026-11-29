# Cap. VIII – Anomalie verificate (E_cap08)

Base: `checks.py` → 4602 asserzioni superate, 1 fallita, 20 rilievi INFO (`checks_output.txt`).
I numeri del capitolo sono molto puliti. Tornano tutti: i 441 bilanci di massa ordinari più RCF-ALI-01, le 54 somme dei kit (massa e prezzo), le 12 righe di economia dei mezzi, le 22 combinazioni CAV/FIN/BAR, i 25 Carichi degli archetipi e tutti gli esempi numerici del testo. Le anomalie sono quindi soprattutto incoerenze minori, problemi di design e lacune che pesano per un videogioco.

## Anomalie

**VIII-01 [INCOERENZA fra parti, minore]** – VIII.4.2 / VIII.4.12. RCF-OGG-005 «Gate CAP di fabbricazione: 0» e RCF-OGG-072 «Gate CAP di fabbricazione: —». Entrambe sono LAV-TRA, che non richiede Macro né prova. Il testo di VIII.4.2 dice «Il suo Gate 0 è di fabbricazione». *Evidenza*: check 6 FAIL. *Correzione*: usare un unico valore, «—» (non applicabile) oppure 0, per tutte le LAV-TRA.

**VIII-02 [INCOERENZA prezzo/potenza]** – VIII.2.2. WM-PUG-11 (10 Cr, Gate 11) e WM-PUG-12 (12 Cr, Gate 12) hanno lo stesso danno «1», PEN 0 e massa 0,3 kg di WM-02 Coltello (5 Cr, Gate 9). PUG-12 è dominato anche da PUG-11. Costano 2× e 2,4×, chiedono un Gate maggiore e non migliorano nessuna funzione: alzano solo il PWR. In più CAT-M01 è l'unica categoria senza variante comune di Gate 10 (il testo dice «Gate 9 o 10», quindi è ammesso). *Correzione*: dare un danno distinto a PUG-11/12 (per esempio 1 contro 2 a PUG-12, oppure massa minore), oppure dichiarare l'eccezione.

**VIII-03 [NOTA – design]** – VIII.2.3–2.27. In 104 professionali su 104, il Gate pari ha lo stesso pool del Gate dispari precedente. Cambiano solo massa (×0,9), prezzo (+20…27%) e Gate +1, quindi PWR +1 senza differenze funzionali. In tutto ci sono 118 gradini in cui il prezzo sale e il danno medio no. Fra questi i passaggi «2 → 1D3»: la media resta uguale ma il rendimento contro PA cambia (danno atteso dopo PA 1: 1 contro 4/3). Il «danno medio» quindi non basta come metrica di potenza. Nessun outlier in senso stretto (danno medio maggiore e prezzo minore nella stessa categoria): 0 casi su 26 categorie.

**VIII-04 [NOTA – design]** – VIII.3.1–3.4. La PA è costante dentro ogni classe (leggera 1, media 2, pesante 3) in tutte le serie da 11 a 18. Le serie riducono solo la massa (−5% per gradino) e il prezzo sale fino a ×5,4. L'armatura non dà malus a Movimento, Schivata o Target (VIII.3.1), quindi una serie migliore conta solo per il carico e per il PWR. Non esistono campi «ingombro/malus»: in `armor.json` valgono null per dichiarazione del testo.

**VIII-05 [LACUNA per videogioco – exploit]** – VIII.8.2 / VIII.9.4. Il costo dei materiali è minimo rispetto al prezzo: mediana 7%, minimo 0,66% (WF-PMI-12: 2,77 Cr di materiali per 420 Cr). In 424 RCF su 441 i materiali costano meno della rivendita ordinaria floor(P/2). Esempio: WF-FAS-18 richiede 34,64 Cr di materiali e 690 min e si rivende a 1125 Cr. Il freno è solo testuale: «se un mercante accetta», «non esistono compratori o ricavi automatici per produzione». Fabbricare e rivendere diventa così un ciclo di denaro infinito, limitato solo dal tempo. *Correzione*: serve una regola deterministica. Le opzioni sono in D-1.

**VIII-06 [AMBIGUITÀ / LACUNA]** – VIII.8.4.
(a) MKT-02 e MKT-03 sono cumulativi («MKT-01;», «MKT-02;»). MKT-04 e MKT-05 non lo sono, quindi non si sa se includono il livello inferiore.
(b) Le protezioni delle serie 11–13 (ARM-L-11…13, ARM-M-12/13, ARM-P-13, SHD-P-11…13) non sono assegnate esplicitamente a nessun profilo: MKT-02 ha «protezioni iniziali», MKT-04 «protezioni avanzate».
(c) Mezzi, CAV, FIN, BAR, DEV e servizi magici non hanno un profilo di mercato.
(d) Le fasce di qualità (Q2 = Gate 13–14) non coincidono con le fasce d'arma dei mercati (11–13 e 14–16). Esempio: i componenti Q2 per un'arma di Gate 14 sono in MKT-03, l'arma è in MKT-04.
(e) Scorte, accettazione e rifornimento sono decisi dalla Guida.
*Correzione*: una tabella ID/categoria → MKT, con regola cumulativa esplicita e regole di generazione delle scorte.

**VIII-07 [AMBIGUITÀ che blocca il determinismo]** – VIII.8.6. «Le negoziazioni incerte usano I e il metodo di IV pertinente», ma non c'è una tabella degli esiti sul prezzo: «un successo non crea … un prezzo non dichiarato». Anche la Reputazione cambia di ±1 «per evento significativo» a giudizio della Guida (VIII.8.5).

**VIII-08 [LACUNA per videogioco]** – VIII.10.2. Le scorte di ricerca e recupero sono registrate dalla Guida per ogni zona. Non ci sono tabelle di ritrovamento, quantità, IP o qualità dei reperti.

**VIII-09 [NOTA – implementazione]** – VIII.6.1–6.2. RIP e DIS specifici di FOC, DOS e LAB derogano alle formule generali, e la deroga è dichiarata.
- Componenti RIP: FOC-MAG-01 1 contro 2 della formula; LAB-MAG-01 MET×2 contro [8, 4, 8, 16, 4].
- Recupero DIS: FOC-MAG-01 4 contro 2; FOC-MAG-02 9 contro 5; LAB-MAG-01 180 unità (72% della massa) contro 125 (50%).
- Esiti: il Fumble dà −1 IP, mentre nella RIP generale il Fumble conserva gli IP.
Il motore deve usare una tabella di override. Non nasce un ciclo: RCF-LAB costa 2,51 Cr, DIS-LAB restituisce 1,80 Cr di materiali Q1.

**VIII-10 [NOTA – riferimenti incrociati]** – VIII.9.2. CMP-ETH-01, CMP-RIT-01 e CMP-ALC-01 non compaiono in nessuna delle 442 RCF del capitolo. Vanno verificati contro le ricette di VII.

**VIII-11 [NOTA]** – VIII.8.1. «microcredito» = 0,01 Cr e «minicredito» = 0,1 Cr. La definizione è coerente (1 Macro = 1000 µ), ma i nomi sono controintuitivi. Nel codice conviene usare interi in µ.

**VIII-12 [NOTA]** – VIII.8.3. I Censi crescono ×3 al primo passo (5 → 15) e poi ×2. Va confermato se è intenzionale.

**VIII-13 [LACUNA per videogioco]** – VIII.11.
- VCL-004: «vento utile» non è definito (12 km/h oppure 0, senza modello del vento).
- La classe di fondo di ogni tratto, la diramazione d'errore di M-11 e il fondo «impraticabile» sono decisi dalla Guida.
- VCL-002 min(20; 2×Vs) presuppone Vs in km/h (VI).

**VIII-14 [NOTA]** – VIII.3.5. SHD-001 costa 15 Cr, mentre la base implicita della scala scudi è 12,50 (SHD-P-11 = 25 = 12,5×2). È innocuo, ma esce dalla regola usata per armi e armature.

**VIII-15 [NOTA – carico]** – VIII.5 / II.3.3.
- Tutti i 25 archetipi rispettano L ≤ C con la dotazione iniziale (KIT-BO + KIT-BG + oggetto personale); il massimo è BO-25 al 47%.
- Il Carico pubblicato coincide con floor(STR×TAG/4 + 15), più 10 kg per TAL-P-STR-01.
- Anche i Gate CAP delle dotazioni BO sono soddisfatti dal CAP biologico (A+B)/2.
- KIT-BO-01 (17,58 kg) richiede C ≥ 18: un BO-26 Custom con STR×TAG < 12 partirebbe in Sovraccarico. È coerente con l'obbligo di verifica di VIII.5.5.

**VIII-16 [NOTA – arbitraggio minore]** – VIII.4.2. OGG-005 Acqua costa 0,20 Cr; CMP-ACQ-01 costa 0,10 Cr e LAV-TRA richiede 1 min, senza prova. Comprare la scorta e trasferirla dimezza il prezzo. Per OGG-072 e CMP-CAR-01 il prezzo è uguale (0,20).

## Esito positivo (nessuna anomalia)
- **Conteggi**: 260 armi (26×8 + 51 + 1), 442 RCF, 54 kit, 100 OGG, 12 DEV, 12 VCL, 8 CEN, 24 ARM, 9 SHD, 8 AMM, 6 CMG. ID unici.
- **Elenchi interni**: 15/36/27/9/12/10 di VIII.4.1–4.2.
- **Scale prezzo e PWR**: prezzi d'arma = base × scala di Gate. PWR base = Gate.
- **Ricette**: qualità coerente con il Gate; Gate di fabbricazione = Gate d'impiego − 1.
- **Riparazione e scomposizione**: RIP-BAR coincide con la formula. DIS a IP pieni restituisce ≤ 50% della massa, quindi nessun ciclo RCF → DIS.
- **Mezzi**: autonomie, noleggio, deposito e servizio corretti.
- **Esempi del testo**: tutti tornano (Custode, borraccia, tanica, batteria, barella, catena 4 arresti/5 AP, SHD a 2 IP = 321 µ, esempio di creazione 12,890 kg / 210,95 Cr).

## Decisioni per l'autore
- **D-1 (VIII-05) Fabbrica-rivendi**: (a) i beni autoprodotti non si rivendono; (b) rivendita limitata a materiali + servizio di lavoro (formula in µ/min); (c) budget giornaliero del mercante più accettazione con tiro; (d) prezzo d'acquisto dei componenti molto più alto, per esempio ×10.
- **D-2 (VIII-03) Gate pari**: (a) mantenere (massa −10%); (b) dare un vantaggio funzionale (PEN +1, portata, IP 7); (c) ridurre a 4 gradini di Gate.
- **D-3 (VIII-04) Serie d'armatura**: (a) mantenere; (b) PA +1 a partire da una serie (per esempio 15); (c) introdurre un malus di massa per le pesanti, così che le serie leggere servano.
- **D-4 (VIII-02) WM-PUG-11/12**: rivedere danno, massa o prezzo, oppure dichiararli intenzionalmente dominati.
- **D-5 (VIII-06) Mercati**: tabella esplicita categoria/ID → MKT. MKT-04/05 cumulativi sì o no? Dove si vendono serie 11–13, VCL, CAV, FIN, BAR, DEV e servizi?
- **D-6 (VIII-07) Negoziazione**: tabella degli esiti (per esempio Successo −10%, Critico −20%, Fumble rifiuto o −1 Reputazione) oppure nessun effetto sul prezzo.
- **D-7 Difficoltà di fabbricazione**: il Target è solo il valore operativo della Macro, uguale per Gate 9 e Gate 17 una volta soddisfatto il Gate. Va bene così o serve un modificatore per Gate_fab o qualità?
- **D-8 (VIII-01)** Gate di LAV-TRA: «0» oppure «—».
- **D-9 (VIII-13)** Per il videogioco: modello di vento e fondo (tabelle casuali o dati di mappa)?
