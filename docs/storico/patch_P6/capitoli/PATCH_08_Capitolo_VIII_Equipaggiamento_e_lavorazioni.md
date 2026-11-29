Disposizioni della patch da integrare nel Capitolo VIII. Le procedure del gioco base non modificate da questo modulo conservano la propria disciplina. I cataloghi nominati sono documenti separati del medesimo pacchetto.

# Disponibilità e funzionamento

# P6 8 1 Lettura dei record

Ogni esemplare conserva ID di modello e ID d’istanza, quantità, collocazione, IP Correnti, scorte e contenuti. Prezzo e massa si riferiscono all’unità nuova e completa nominata. I contenuti si pesano separatamente e non sono inclusi senza dichiarazione espressa. Gli ID RCF, RIP e DIS identificano procedure sul medesimo esemplare e non creano copie di inventario. «—» indica un campo non applicabile; ND indica un dato necessario non determinato.

Mani, posizione e accessibilità si verificano prima dell’impiego. Un oggetto riposto deve essere reso accessibile; una mano occupata non è anche una mano libera. Preparazione e manipolazioni tattiche applicano VI.5.4. Macro, Sub-Competenza e Gate non sono intercambiabili: il Gate CAP controlla il CAP del parametro nominato; un ambito specialistico richiede l’accesso corrispondente. Il Gate di fabbricazione appartiene alla ricetta e non determina il PWR d’impiego.

Il PWR proprio e il contributo alla dotazione seguono P3.4 del modulo del Capitolo IX. Danno, PA, PEN, portata, mani e IP ordinari non sono proprietà aggiuntive da +5. Le funzioni di questi modelli non comprendono incantamenti, bonus o abilità aggiuntive. Una funzione indisponibile contribuisce per 0 nella lettura Operativa; la massa rimane nel carico. Le scorte finanziano soltanto gli impieghi realmente disponibili e non moltiplicano automaticamente il PWR.

# Produzione riparazione e scomposizione

## P6 8 4 3 Produzione

1\. Dichiarare ricetta e risultato; verificare accessi, CAP, strumenti, luogo e possibilità materiale.

2\. Identificare componenti e consumabili compatibili; impegnarli all’avvio con le altre risorse previste.

3\. Eseguire il lavoro per il tempo prescritto; risolvere la prova finale quando richiesta.

4\. Applicare resa, IP, consumi e scarti; registrare gli esemplari e aggiornare l’inventario.

Ogni voce RCF nel catalogo forma un lotto completo. I profili specialistici richiedono Possesso, accesso all’ambito e Gate del metodo di lavorazione, ricetta disponibile e postazione. Il Target usa il valore operativo della Macro con I. Una sola prova conclude il lotto. LAV-TRA e LAV-ASM non richiedono prova propria o Possesso quando tutti i requisiti materiali sono certi.

Il tempo è lavoro non combattivo, non convertibile in AP. Può essere frazionato se il lavoro conserva una configurazione valida: componenti impegnati e tempo completato restano sul lotto. Un impedimento iniziale blocca l’avvio senza consumo. Abbandonare un lotto avviato applica una sola volta il recupero del Fallimento e lo conclude. Trasferimenti e assemblaggi incompleti non iniziano.

Successo, Equal o Critico producono la quantità prescritta, con IP massimi quando applicabili. Lo scarto riuscito è input meno massa del risultato. Fallimento non produce oggetti e recupera floor(q/2) di ciascun componente iniziale, alla stessa qualità. Fumble non recupera componenti funzionali. Il residuo conserva massa e provenienza come scarto; non infligge danni personali o agli utensili senza una fonte specifica.

Lavorare personalmente non richiede anche il prezzo al dettaglio del risultato: si pagano componenti acquisiti e servizi realmente richiesti. Fabbricare una medicazione non esegue un trattamento: gli impieghi sanitari sono in VI.9.2, VI.11.4 e VIII.4.11. Le ricette magiche seguono VII per i loro effetti e costi; le operazioni fisiche speciali sono in VIII.6.

## P6 8 4 4 Riparazione

Un oggetto con IP e ricetta ordinaria genera RIP-\[ID\]. Occorrono oggetto esistente, struttura e parti essenziali riparabili, Possesso della Macro di lavorazione, accesso all’ambito e postazione della produzione. LAV-MEC usa Riparazione meccanica; gli altri profili conservano l’ambito nominato. Sono riparabili anche esemplari a zero IP se materialmente completi; un oggetto distrutto o privo delle parti essenziali richiede ricostruzione.

Gfab è il Gate di fabbricazione; q la quantità di ciascun componente; tprod il tempo di produzione in minuti; Imax gli IP massimi. Floor significa arrotondamento per difetto. Le formule si applicano separatamente a ciascun componente, alla qualità del modello.

Gate RIP = max(7, Gfab − 2).

Componenti impegnati all’avvio; una prova finale a valore operativo della Macro, con I. Successo, Equal o Critico recuperano 1 IP entro il Massimo. La massa dei componenti sostituiti diventa scarto e la massa del modello resta invariata. Fallimento mantiene gli IP e recupera floor(qRIP/2) per componente; Fumble mantiene gli IP senza recupero di componenti. Le operazioni speciali di VIII.6 dichiarano le proprie diverse conseguenze.

Un dispositivo richiede stato inerte, configurazione identificata e nessun consumo definitivo precedente; se armato va prima disinnescato. M-34, KIT-F13 pronto e POST-M34 restano obbligatori anche quando un impiego di lancio usa M-29. Non si ripara un oggetto già al Massimo per ottenere residui. Riempimento, rifornimento, ricarica e manutenzione senza recupero IP sono operazioni distinte.

Per un intervento acquistato, il prezzo è il costo dei componenti del tentativo più una quota di servizio in microcrediti: max(1, floor(Pμ/(3 × Imax))). Materiali e servizio si pagano una sola volta. Il contratto dichiara se copre un tentativo o il risultato; fornitore, competenza e postazione devono essere disponibili. La tariffa specifica RIP-ALI-01 di VIII.6.4 prevale sul calcolo generale.

## P6 8 4 5 Scomposizione

DIS-\[ID\] richiede Possesso della Macro e ambito di riparazione, Gate GRIP e postazione compatibile. Tempo max(5, floor(tprod/4)) minuti. Non consuma componenti nuovi. La procedura avviata rende indisponibile l’originale e lo conclude come oggetto d’inventario alla risoluzione.

M è la massa dell’oggetto in grammi, I gli IP correnti e Imax il Massimo; R è il recupero massimo totale di componenti funzionali da 10 g. Per filtro, dispositivi e supporti speciali si applicano le eccezioni nominate.

# Assetti e unicità dei contributi

**RCF-OGG-037** \| Lavorazione: LAV-MAN \| Gate CAP di fabbricazione: 9 \| Qualità: Q1 \| Risultato: 1 unità \| Tempo: 30 min \| Componenti: MET × 6; MEC × 5 \| Scarto: 10 g

**RCF-OGG-038** \| Lavorazione: LAV-ELE \| Gate CAP di fabbricazione: 9 \| Qualità: Q1 \| Risultato: 1 unità \| Tempo: 120 min \| Componenti: MET × 31; ELE × 30 \| Scarto: 10 g

**RCF-OGG-042** \| Lavorazione: LAV-MEC \| Gate CAP di fabbricazione: 9 \| Qualità: Q1 \| Risultato: 1 unità \| Tempo: 60 min \| Componenti: MET × 21 \| Scarto: 10 g

# P6 8 5 Dotazioni e PWR

Le dotazioni iniziali e i proprietari PNG-N01–PNG-N10 rimangono nel Catalogo di alleati animali e famigli, P6.7.7. I PWR elencati per quei PNG sono una lettura Strutturale di riferimento: corpi ed esemplari integri, accessi registrati, strumenti accessibili, scrittura disponibile, scorte dichiarate e contesto compatibile. Gli impieghi tecnici richiedono postazioni e materiali realmente disponibili; questo riferimento non li aggiunge alla dotazione. Le funzioni si usano nelle rispettive finestre, con mani compatibili e costi di preparazione e cambio d’assetto, senza impieghi simultanei impliciti. Nella lettura Operativa si rivalutano disponibilità e dipendenze effettive secondo P3.1–5.

# Carico economia e recupero

**SIG-03** \| Prezzo: 10,00 Cr — Materiali e servizio inclusi; sigillo fisso e procedura in VII.10.

RIP-ALI-01 acquistata \| Prezzo: 7,00 Cr per parte e IP — Un componente speciale Aliena e servizio; operazione tecnica di VIII.6.3. Materiali e servizio non si addebitano due volte.

Configurazioni esemplificative: arma risonante = arma reale + ENCH-W-01; set vigilante = set completo + ENCH-A-01; lanterna di risonanza = FOC-MAG-01 + ENCH-O-01; pendente protettivo = FOC-MAG-01 + ENCH-O-02, con una posizione per collane se indossato. Il prezzo totale si ottiene dalle due voci pertinenti, senza creare nuovi ID fisici.

# P6 8 24 Carico e movimentazione

La capacità personale C è in II.3.3. L è la somma delle masse realmente portate, comprese dotazioni indossate, scorte, supporti e contenuti. Non si eliminano i decimali del catalogo. Lo sforzo prolungato segue X.

Con L ≤ C si usa il movimento ordinario. Con C \< L ≤ 1,5C si applica Sovraccarico moderato, COND-007: la Velocità sostenuta è dimezzata; costo tattico in metri e penalità delle prove pertinenti sono in VI.3.5. Con L \> 1,5C si applica COND-008: il movimento volontario ordinario è indisponibile. Sollevamento, trascinamento e assistenza richiedono una procedura espressa. Le azioni statiche restano possibili quando i requisiti materiali sono soddisfatti.

L’inventario distingue beni portati, deposti, installati o stivati. Un oggetto sul mezzo non pesa nel carico personale finché non viene portato; un oggetto indossato pesa anche nel carico aggiunto al mezzo insieme al corpo del soggetto. Si verificano due limiti distinti, senza duplicare l’esemplare o la massa in uno stesso conteggio.

Questi metodi riguardano oggetti liberi, solidi e movimentabili su piano uniforme. Non si applicano a porte bloccate, macerie ancorate, veicoli occupati o creature resistenti. Richiedono Possesso M-25, accesso a Presa e movimentazione, due mani e presa materiale valida. C è la capacità del soggetto che opera; non si sommano automaticamente le capacità dei partecipanti.

Quando una fase è incerta si effettua la prova nominata. Successo, Equal o Critico completano la fase senza aumentare il limite. Fallimento o Fumble non la completano e conservano i costi; il Fumble termina

il sostegno corporeo quando la fase lo richiedeva. Eventuali cadute si risolvono dalla posizione reale, senza danni o usure aggiuntivi inventati.

ACT-M25-LIFT-01 \| Requisiti specifici: M-25 posseduta, SC Presa e movimentazione, due mani, postura in piedi e presa materiale \| Limite: Massa dell’oggetto ≤2C, senza altri carichi nelle mani \| Costo e prova: 2 AP, M-25 se incerto — Solleva e sostiene nella propria posizione fino all’inizio del prossimo turno; niente spostamento incluso

ACT-M25-HOLD-01 \| Requisiti specifici: Sollevamento valido e requisiti invariati \| Limite: Medesimo oggetto ≤2C \| Costo e prova: 1 AP a inizio turno, nessun nuovo tiro se assetto invariato — Mantiene fino al turno successivo; nuovo sollevamento completo se il sostegno era cessato

ACT-M25-PUSH-01 \| Requisiti specifici: M-25/SC come sopra, due mani, oggetto libero scorrevole su piano uniforme \| Limite: Massa ≤2C \| Costo e prova: 1 AP per massimo 1 m; una prova per fase se incerta — Oggetto e operatore percorrono il metro; non consume anche Movimento gratuito

ACT-M25-DRAG-01 \| Requisiti specifici: M-25/SC come sopra, presa o cinghia idonea e percorso libero \| Limite: Massa ≤2C \| Costo e prova: 1 AP per massimo 1 m; una prova per fase se incerta — Trascina senza sollevare, stessa economia di PUSH

Il metro di PUSH o DRAG è pagato dal suo AP e non anche dal Movimento gratuito. Su terreno incompatibile occorre un metodo espresso; il successo non crea una portata superiore. Prima del pagamento si controllano ingombro e percorso. Carrelli e veicoli seguono VIII.11.

Sostenere un oggetto restando fermi non autorizza camminare oltre il limite personale di VI.3.5. Depositare su un appoggio raggiungibile costa 1 AP, senza prova se certo. Se sostegno o mantenimento cessano, si perde o deposita la presa dalla posizione effettiva. Fuori combattimento ogni fase attiva richiede 6 secondi; il mantenimento richiede attenzione e due mani per tutto l’intervallo. Lo sforzo intenso E2 è registrato in X per il tempo effettivo. Argani e sistemi oltre il limite devono avere un record proprio.

# P6 8 25 Economia mercati e recupero

## P6 8 25 1 Unità monetarie

1 Macrocredito = 10 Crediti = 100 minicrediti = 1000 microcrediti. Cr indica il Credito; un microcredito vale 0,01 Cr ed è l’unità intera dei calcoli monetari. Le conversioni esatte conservano il valore. L’unità o il lotto del prezzo deve essere dichiarato; un valore assente non equivale a zero.

## P6 8 25 2 Stato rivendita e valore delle scorte

Sia Pμ il prezzo nuovo in microcrediti, I l’Integrità corrente e Imax il Massimo. Il prezzo base attuale di un oggetto completo con IP conserva il rapporto seguente, senza un floor anticipato:

Per un oggetto nuovo il prezzo attuale coincide con il prezzo di catalogo. L’acquisto non rende operativo un oggetto a zero IP. Consumabili e contenuti si valutano per la quantità reale; i lotti non si confondono con una singola unità.

La rivendita ordinaria rende floor(Pμ,attuale/2) microcrediti se un mercante accetta il bene. Non esistono compratori o ricavi automatici per produzione e scarti. Il prezzo del kit completo è la somma dei componenti iniziali; un kit incompleto si valuta dai componenti residui. Aprire o riassemblare gli stessi beni non aggiunge valore.

Le divisioni prescritte si eseguono sui microcrediti, con floor nel punto indicato, senza arrotondare prima i prezzi in Cr. Un prezzo proporzionale conserva la precisione fino al totale della transazione; il totale finale si registra per difetto in microcrediti interi. Lavoro personale e ricette non concedono reddito non registrato fra sessioni. Crediti e PWR restano misure distinte.

Esempio: SHD-001 a 2 IP ha Pμ attuale = 1500 × 3/7 microcrediti; rivendita ordinaria floor(4500/14) = 321 microcrediti, cioè 3,21 Cr, soltanto con un acquirente che accetta il bene. Si arrotonda la rivendita nel punto prescritto, senza arrotondare prima il prezzo proporzionale.

## P6 8 25 3 Otto Censi

Il Censo indica la condizione economica della fonte iniziale. L’importo è una concessione unica di creazione: non uno stipendio, una soglia di portafoglio, il prezzo del Censo o un reddito ricorrente. L’associazione fra Background e Censo è in III.1.4.

Spendere denaro non riduce automaticamente il Censo e riceverne non lo aumenta. Un cambiamento richiede una fonte o un evento registrato e non ripete l’importo. Censo e Reputazione sono distinti; il Censo non concede titoli, influenza, contatti garantiti, immobili o sconti senza una fonte espressa.

**CEN-01** — Indigente \| Crediti di creazione: 5,00 Cr — Privo di una riserva stabile.

**CEN-02** — Precario \| Crediti di creazione: 15,00 Cr — Riserva ridotta e condizione fragile.

**CEN-03** — Modesto \| Crediti di creazione: 30,00 Cr — Disponibilità contenuta.

**CEN-04** — Stabile \| Crediti di creazione: 60,00 Cr — Riserva ordinaria consolidata.

**CEN-05** — Agiato \| Crediti di creazione: 120,00 Cr — Disponibilità superiore all’ordinario.

**CEN-06** — Facoltoso \| Crediti di creazione: 240,00 Cr — Ampia disponibilità personale.

**CEN-07** — Ricco \| Crediti di creazione: 480,00 Cr — Elevata disponibilità patrimoniale.

**CEN-08** — Molto ricco \| Crediti di creazione: 960,00 Cr — Disponibilità patrimoniale eccezionale nel modulo base.

## P6 8 25 4 Disponibilità e profili di mercato

Un mercato registra luogo, interlocutore, ID effettivamente disponibili, quantità, stati, soglia di Reputazione e condizioni di accesso. Il profilo descrive un assortimento potenziale, senza garantire scorte o tutte le categorie. Il possesso del denaro non soddisfa un Gate di impiego.

La Guida sceglie il profilo e registra le scorte prima della transazione. Restrizioni del luogo, provenienza, autorizzazioni e volontà dell’interlocutore sono dichiarate prima del pagamento. Munizioni, componenti e servizi richiedono compatibilità; acquistare un kit non fornisce una postazione.

Non c’è rifornimento automatico fra giorni o sessioni. Le scorte cambiano per una consegna o un evento registrato. Un ordine precisa ID, quantità, prezzo, anticipo, consegna e restituzione; non concede subito l’oggetto.

MKT-01 — Sussistenza \| Reputazione minima: −4 — Acqua, razioni, abiti, calzature, contenitori e beni di campo ordinari.

MKT-02 — Mercato generale \| Reputazione minima: −2 — MKT-01; utensili, kit ordinari, munizioni compatibili, armi comuni e protezioni iniziali.

MKT-03 — Fornitore professionale \| Reputazione minima: −1 — MKT-02; armi Gate 11–13, strumenti specialistici e componenti Q1–Q2.

MKT-04 — Fornitore specialistico \| Reputazione minima: 0 — Armi Gate 14–16, protezioni e strumenti avanzati del catalogo, componenti Q3; servizi di officina compatibili.

MKT-05 — Fornitore raro \| Reputazione minima: +1 — Modelli Gate 17–18 e componenti Q4, mediante contatto e scorta espressi.

## P6 8 25 5 Reputazione locale

La Reputazione riguarda una comunità, organizzazione o interlocutore identificati e va da −5 a +5. In assenza di una fonte espressa parte da 0. Non si trasferisce automaticamente fra relazioni. Regola le soglie di accesso dei profili MKT; non assegna Target, Crediti, redditi o sconti universali.

Un evento significativo concluso modifica la relazione pertinente di +1 o −1, entro i limiti. La Guida registra evento e motivo. Un servizio riconosciuto o il rispetto di un accordo importante può aumentarla; frode o violazione di un accordo può ridurla. Il semplice pagamento non la aumenta. Lo stesso evento si conta una sola volta, senza moltiplicarlo per oggetto o partecipante. Un prezzo di favore deve essere offerto e registrato prima dell’acquisto.

Reputazione −5 — Ostilità: commercio ordinario non disponibile. Reputazione −4 — Diffidenza estrema. Reputazione −3 — Diffidenza forte. Reputazione −2 — Affidabilità compromessa. Reputazione −1 — Riserva e cautela. Reputazione 0 — Relazione neutra. Reputazione +1 — Affidabilità riconosciuta. Reputazione +2 — Fiducia consolidata. Reputazione +3 — Stima elevata. Reputazione +4 — Rapporto privilegiato. Reputazione +5 — Massima fiducia nella relazione registrata.

## P6 8 25 6 Concludere una transazione

1\. Identificare venditore o acquirente, relazione e condizioni di accesso.

2\. Verificare ID, quantità, IP, contenuti e scorte effettivamente disponibili.

3\. Concordare prezzo totale in microcrediti e consegna, con eventuali condizioni differite.

4\. Pagare e trasferire solo gli esemplari consegnati; aggiornare entrambe le scorte.

5\. Registrare provenienza, collocazione, quantità, massa e stato degli esemplari.

In assenza di un’offerta diversa si applicano catalogo e VIII.8.2. Non si aggiungono sconti per Censo o Reputazione. Il baratto è un accordo su beni e quantità, senza convertirli automaticamente in Crediti disponibili. Un acquisto concordato ordinario non richiede tiro; le negoziazioni incerte usano I e il metodo di IV pertinente. Un successo non crea merce, proprietà o un prezzo non dichiarato.

## P6 8 25 7 Registrare l Integrità

I è un contatore intero da zero al Massimo del record. Armi e scudi: da 6 a 3 IP operatività normale; a 2–1 IP −1 al Target delle prove con l’esemplare; a 0 IP impiego indisponibile. Armature: da 6 a 3 IP PA registrata; a 2–1 IP PA ridotta di 1, minimo 0; a 0 IP PA 0. La degradazione dell’armatura non aggiunge la penalità al Target di un’arma.

Caricatori, dispositivi, catena dinamica e veicoli seguono le proprie soglie nei rispettivi cataloghi. Una soglia propria non cumula una penalità generica di un’altra classe di oggetti.

Gli strumenti ordinari con IP funzionano da 1 al Massimo senza penalità d’arma, salvo soglia specifica. Le perdite richiedono un evento espresso. Un uso riuscito non deteriora automaticamente un utensile. Il Fumble d’attacco o Parata applica VI.6.6 all’oggetto impiegato una sola volta; gli impieghi improvvisati OGG mantengono le proprie soglie.

Zero IP indica rottura funzionale, distinta dalla perdita fisica o dalla distruzione delle parti essenziali. L’oggetto conserva massa e collocazione. Perdere IP non sottrae PF al proprietario e non modifica retroattivamente un’azione conclusa. Riparazioni e manutenzioni recuperano soltanto quanto è espressamente previsto.

## P6 8 25 8 Ricerca e acquisizione di scorte

Un sito di recupero registra zona, beni realmente presenti, ID, quantità, IP, qualità, provenienza e accessibilità. Quantità finite: il tiro scopre o rende accessibile lo stock previsto, senza creare oggetti. Beni già manifestamente visibili non richiedono una prova di individuazione.

Esame di beni visibili — Identificare gli esemplari accessibili; nessuna prova per rilevare ciò che è già evidente.

Ricerca ordinaria — Dichiarare una zona e dedicarle 10 minuti fuori dalla scansione tattica. Se il ritrovamento è incerto, prova di M-14 — Percezione e Allerta sul valore operativo e modificatori di I. Nessun Gate aggiuntivo introdotto da VIII.

Successo o Critico — Individuare i beni assegnati alla ricerca ordinaria della zona; il Critico non moltiplica quantità o qualità.

Fallimento o Fumble — Non ottenere i ritrovamenti incerti. Il tempo è trascorso; nessuna rottura o attivazione automatica senza una regola dell’ambiente o del dispositivo.

Acquisizione — Verificare proprietà, accessibilità, spazio e carico; raccogliere un esemplare o un lotto materialmente maneggiabile costa 1 AP in scansione tattica, oltre al movimento o alle altre procedure necessarie. Fuori dalla scansione tattica si registra l’effettiva operazione.

Valutazione tecnica — Identità specialistica, contaminazione, funzionamento e rischi usano le proprie procedure; la sola individuazione non li risolve.

Scomposizione — Dopo acquisizione e con record DIS, accessi e postazione di VIII.9.6.

Una ricerca ordinaria riuscita comprende anche Equal. Dopo un esito negativo non si ripete lo stesso esame immutato per ottenere ulteriori tentativi; occorrono nuove informazioni, un nuovo accesso o un metodo materialmente diverso. Il medesimo stock resta finito e una zona esaurita si rinnova solo per un evento registrato.

I componenti speciali si recuperano solo se registrati come stock realmente presente. La sola ricerca non converte scarti, materie grezze o cadaveri in unità eteriche o Aliene. Dopo l’acquisizione si conservano lo stato effettivo e le condizioni di uso, senza attribuire IP massimi ai reperti.
