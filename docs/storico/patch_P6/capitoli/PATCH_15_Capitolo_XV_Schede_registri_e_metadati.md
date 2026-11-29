Disposizioni della patch da integrare nel Capitolo XV. Le procedure del gioco base non modificate da questo modulo conservano la propria disciplina. I cataloghi nominati sono documenti separati del medesimo pacchetto.

# Registrazione della scheda

La scheda distingue Pilastri permanenti e attuali; Macro possedute, valori permanenti, CAP e operativi; accessi SC/SQ; acquisti principali e locali; S/H/CR/Erudizione; fonti delle concessioni e riserve. Per la magia distingue Conoscenza e repertorio attivo, elementi e ID madre, Scuola, supporti e riserve finite.

Il registro di Scena contiene partecipanti, posizioni, iniziativa, budget AP, quota offensiva, movimento consumato, condizioni e scadenze. Il registro PExp contiene fonte, istanza, destinatario, importo, scala e conversione eventualmente già applicata. Per i Critici annota PG, Scena, destinazione ed esito: lo stesso limite non si duplica fra Main e Sub.

# Inventari e presenze

Ogni istanza registra ID, quantità, massa, IP Correnti/Massimi, cariche, consumi, posizione e provenienza. Un kit è una composizione delle stesse istanze, non una seconda copia degli oggetti. Per ogni presenza si annotano regime autonomo o controllato, fonte, corpo, risorse, AP propri o limite nominale e condizioni di comando.

# P6 1 Formato dei record e verifica della copertura delle meccaniche

## P6 1 1 Formato comune dei cataloghi

I cataloghi utilizzano schede complete, organizzate per famiglia e progressione.

Ogni scheda comprende una testata comune, i record dei singoli elementi e le eventuali tabelle di sviluppo. Le condizioni comuni possono essere dichiarate una volta nella medesima scheda; ogni elemento indica esplicitamente le proprie differenze.

Il record completo deriva dalla testata, dalle condizioni comuni e dalla voce dell’elemento selezionato.

Una tabella riassuntiva facilita la consultazione, ma deve essere accompagnata dalle informazioni necessarie a eseguire la capacità. Nome, Grado e descrizione narrativa non sostituiscono costi, requisiti ed effetti.

Le regole generali restano nei capitoli pertinenti. I record definiscono gli impieghi specifici e le eventuali eccezioni autorizzate.

## P6 1 2 Identità appartenenza e riferimenti

Ogni elemento possiede un ID univoco e un nome.

L’ID identifica il contenuto regolamentare; il nome ne facilita la lettura. Due elementi con nomi simili rimangono distinti quando hanno ID differenti.

Gli ID esistenti si conservano quando identificano ancora lo stesso elemento. Un cambiamento di nome non richiede un nuovo ID. Un contenuto sostituito viene raccordato al nuovo record senza riutilizzare il vecchio identificatore per una capacità estranea.

Per ogni elemento registrare, quando pertinente:

famiglia e categoria;

Macro madre;

Sub-Competenza o Sub-Qualità;

linea di progressione;

Scuola e affinità;

Grado dell’elemento;

predecessori;

record modificati o richiamati.

Un requisito deve rimandare a un elemento identificabile. Espressioni come «Talento precedente», «magia adeguata» o «strumento adatto» devono essere precisate quando la legalità dipende da una scelta specifica.

## Convenzioni degli identificatori

Campi: Famiglia \| Convenzione

Macro ordinarie \| Conservare M-1–M-53

Lanci \| Conservare M-MGK1–M-MGK8

Talenti principali \| Conservare la famiglia TAL-A-Mxxx-xx

Talenti passivi \| Conservare gli ID TAL-P esistenti

Accessi magici \| Conservare TAL-LAN-SCUxx-xx

Capacità di Scuola \| Conservare CAP-SCUxx-xx-x

Incantesimi principali \| Conservare gli ID INC esistenti

Sub-Qualità \| Conservare gli ID locali esistenti, come INC-BIA-CUR-SC01

Nuove SC ordinarie \| SC-Mxxx-xx

Nuovi Sub-Talenti \| TAL-S-Mxxx-SCxx-xx

Nuovi Sub-Incantesimi \| SINC-famiglia-linea-SCxx-xx

Famigli, cavalcature e dotazioni \| Conservare gli identificatori esistenti della rispettiva famiglia

Nelle nuove progressioni, il suffisso finale identifica l’elemento acquistabile: 01–05 per le linee principali e 01–08 per quelle locali.

Il numero locale di una SC non ne modifica il nome o il confine operativo.

Per i Lanci, la Scuola viene registrata separatamente dall’ID della Macro. Gli otto livelli non diventano nuove Macro ordinarie per ogni Scuola.

Per soggetti e oggetti concreti distinguere:

ID di modello: identifica il profilo di catalogo;

ID d’istanza: identifica il soggetto o l’esemplare effettivamente presente.

Due copie dello stesso modello conservano stati, risorse e proprietà distinti.

## P6 1 3 Campi comuni delle capacità

Ogni capacità attiva o condizionata utilizza i seguenti campi.

Campi: Campo \| Contenuto richiesto

Nome e ID \| Identità dell’elemento

Appartenenza \| Macro, SC, incantesimo, Sub-Qualità o Scuola pertinente

Grado e funzione \| Abilità, potenziamento, variante o beneficio passivo

Definizioni GDR \| Una o due etichette coerenti con gli effetti

Acquisizione \| Costo, fonte ammessa e finestra di acquisto

Prerequisiti \| Possesso, accessi, soglie, predecessori e altri Gate

Impiego \| Azione autonoma, modifica di una procedura o effetto passivo

Costi d’uso \| AP, PM, PF, PS, materiali, cariche o altre spese

Tempi e frequenza \| Preparazione, esecuzione, mantenimento e rinnovo

Bersagli e geometria \| Soggetti ammessi, portata, area e condizioni di percepibilità

Risoluzione \| Prova, parametro, modificatori e risposte consentite

Effetto \| Conseguenza concreta dell’esecuzione

Durata e cessazione \| Inizio, termine, interruzioni e condizioni di persistenza

Compatibilità \| Combinazioni autorizzate, sostituzioni e Anti-Stacking

Limiti \| Condizioni che circoscrivono il beneficio

PWR \| Contributo e criterio di conteggio secondo il Capitolo IX

Una soglia numerica nomina sempre il parametro verificato: Pilastro, media biologica, valore permanente, valore operativo, CAP o altro indice.

La dicitura ordinaria «Macro ≥ N» richiede Possesso e valore operativo almeno N. Quando il requisito riguarda il CAP, il record lo dichiara espressamente.

I requisiti di acquisizione e quelli d’uso sono distinguibili. Una sospensione conserva l’acquisto e applica le conseguenze previste dalle regole generali.

## Valori dei campi

0: quantità applicabile e pari a zero.

—: campo non applicabile.

ND: valore non determinato.

ND non equivale a zero. Può essere utilizzato nella valutazione PWR quando previsto dal Capitolo IX; non sostituisce una quantità necessaria a risolvere l’impiego della capacità.

## P6 1 4 Talenti principali passivi e Sub Talenti

## Talenti della Macro

Ogni Macro ordinaria dispone di una linea principale di cinque elementi sequenziali.

Campi: Grado \| Madre operativa minima \| Predecessori \| Costo

I \| Madre operativa minima: 11 \| Predecessori: — \| Costo: 1 T

II \| Madre operativa minima: 12 \| Predecessori: I \| Costo: 1 T

III \| Madre operativa minima: 13 \| Predecessori: I–II \| Costo: 1 T

IV \| Madre operativa minima: 14 \| Predecessori: I–III \| Costo: 1 T

V \| Madre operativa minima: 15 \| Predecessori: I–IV \| Costo: 1 T

La testata della linea indica gli ambiti di applicazione e distingue le abilità A, B ed eventualmente C.

Ogni linea comprende da una a tre abilità attivabili mediante un costo PM positivo. Gli altri elementi potenziano capacità già introdotte nella stessa linea.

Il record di un potenziamento identifica:

l’abilità modificata;

i campi aggiornati;

il nuovo valore complessivo;

eventuali condizioni o costi aggiuntivi.

I campi non modificati conservano la disciplina precedente. Un passaggio da +1 a +2 produce +2 complessivo.

La tabella della linea riporta, per ogni Grado, ID, nome, funzione, soglia, predecessori e modifica introdotta. Le descrizioni delle abilità completano costi, risoluzione, effetti e limiti.

La capacità generale della Macro conserva il proprio ambito. Una tecnica specifica di una SC viene sviluppata nella linea locale pertinente.

## Talenti passivi e trasversali

I passivi conservano il collegamento ai Pilastri e i propri percorsi.

Ogni record precisa:

Pilastri di riferimento;

soglia biologica e formula richiesta;

predecessore del ramo, quando presente;

parametro o procedura modificata;

condizioni di applicazione;

natura continua o condizionata del beneficio;

eventuale valore sostituito;

criterio PWR pertinente.

Con un solo Pilastro si utilizza il suo valore biologico attuale. Con due o tre si utilizza la media esatta prevista dal profilo.

I passivi ramificati mantengono fino a tre rami indipendenti di due elementi. Il secondo elemento richiede il primo del proprio ramo.

Il passivo non richiede AP o PM per attivarsi. Le azioni eventualmente rese disponibili conservano i propri costi.

## Sub Talenti

Ogni SC confermata dispone di una linea locale di otto elementi.

Campi: Grado locale \| Madre operativa minima \| S sulla stessa SC \| Talenti della madre \| Costo

I \| Madre operativa minima: 11 \| S sulla stessa SC: 1 \| Talenti della madre: I \| Costo: 1 T

II \| Madre operativa minima: 12 \| S sulla stessa SC: 1 \| Talenti della madre: I–II \| Costo: 1 T

III \| Madre operativa minima: 13 \| S sulla stessa SC: 1 \| Talenti della madre: I–III \| Costo: 1 T

IV \| Madre operativa minima: 14 \| S sulla stessa SC: 1 \| Talenti della madre: I–IV \| Costo: 1 T

V \| Madre operativa minima: 15 \| S sulla stessa SC: 1 \| Talenti della madre: I–V \| Costo: 1 T

VI \| Madre operativa minima: 16 \| S sulla stessa SC: 2 \| Talenti della madre: I–V \| Costo: 1 T

VII \| Madre operativa minima: 17 \| S sulla stessa SC: 2 \| Talenti della madre: I–V \| Costo: 1 T

VIII \| Madre operativa minima: 18 \| S sulla stessa SC: 2 \| Talenti della madre: I–V \| Costo: 1 T

Ogni elemento successivo al primo richiede tutti i predecessori locali.

La testata identifica la SC destinataria. Ogni record distingue tecnica attiva, potenziamento e beneficio passivo locale.

I costi d’acquisto restano separati dai costi d’impiego. PM, PF, PS e AP aggiuntivi devono essere dichiarati.

Per la stessa esecuzione si utilizza un solo Talento oppure un solo Sub-Talento, salvo combinazione espressamente autorizzata. Possedere il Talento della madre come prerequisito non ne applica contemporaneamente gli effetti.

## P6 1 5 Sub Competenze e confini dei metodi

Ogni SC ordinaria possiede un record di accesso distinto dalla propria linea di Sub-Talenti.

Campi: Campo \| Contenuto

Identità \| ID, nome e Macro madre

Metodo \| Attività autorizzate dall’accesso

Confine operativo \| Attività che richiedono una destinazione diversa

Accesso \| 2 R e madre operativa almeno 10; eccezione dei sei accessi iniziali

Requisiti specifici \| Strumenti, formazione, ambiente o altri Gate

Valore della prova \| Valore operativo della Macro madre

Benefici locali \| Destinazioni ammesse per S, CR ed Erudizione

Progressione \| Collegamento alla linea locale I–VIII

Definizioni GDR \| Funzioni effettivamente sostenute dal metodo

Il record distingue l’uso ordinario del metodo dalle ricette e dalle capacità che richiedono ulteriori acquisizioni.

Una SC non possiede un punteggio autonomo. Il suo accesso non concede Maestrie, espansioni critiche, Erudizione o Sub-Talenti.

Le limitazioni nominative rimangono registrate. Un accesso ristretto a un sottodominio non si estende automaticamente all’intera voce del catalogo.

Le modalità generali di Lancio restano classificazioni procedurali; le destinazioni magiche sono Sub-Qualità identificate per incantesimo.

## P6 1 6 Incantesimi Sub Qualità e Sub Incantesimi

## Incantesimi principali

Ogni linea principale comprende cinque elementi sequenziali, da I a V.

La testata indica:

ID della linea e dei singoli elementi;

Scuole ammesse, affinità e varianti;

accessi di Lancio necessari;

Sub-Qualità base;

componenti, gesti, voce e supporti;

natura istantanea, rituale o altra modalità prevista;

Definizioni GDR;

condizioni comuni di esecuzione.

Ogni elemento costa 1 G e costituisce un acquisto separato nella conoscenza massima.

Il record precisa il livello di Lancio richiesto, la soglia numerica con il relativo parametro e i predecessori. Le soglie magiche seguono P2 e non si ricavano automaticamente dai requisiti dei Talenti ordinari.

Il Grado I introduce l’incantesimo. Gli elementi successivi identificano le funzioni modificate e i valori complessivi risultanti.

Un incantesimo disponibile a più Scuole conserva l’identità condivisa prevista dal proprio record. Le varianti che cambiano l’esecuzione dichiarano i campi modificati e le condizioni di accesso, senza attribuire duplicazioni gratuite.

## Sub Qualità

Ogni Sub-Qualità indica:

incantesimo di appartenenza;

ID e nome;

metodo o funzione autorizzata;

elemento principale necessario;

concessione base oppure costo di 2 G generici;

requisiti specifici;

destinazioni ammesse per H e altri benefici locali;

linea di Sub-Incantesimi associata.

Il primo acquisto dell’incantesimo comprende la Sub-Qualità base prevista. Gli accessi ulteriori restano separati.

Una H specializza una Sub-Qualità già sbloccata. Non ne acquista l’accesso.

## Sub Incantesimi

Ogni Sub-Qualità confermata dispone di una linea locale I–VIII.

Ogni elemento costa 1 G e occupa un acquisto nella conoscenza massima. La tabella indica predecessori locali, elementi principali richiesti, H necessarie, livello di Lancio e soglie pertinenti.

Per I–V occorre il corrispondente sviluppo principale. Per VI–VIII occorrono tutti i cinque elementi principali, due H sulla stessa Sub-Qualità e gli accessi specialistici richiesti.

Gli elementi oltre V rispettano le prerogative dell’Architettura V.

I record mantengono distinti:

conoscenza dell’elemento;

disponibilità nel repertorio;

accesso alla Sub-Qualità;

Maestrie assegnate;

possibilità concreta di esecuzione.

Archiviare o preparare un elemento non cancella il suo conteggio fra gli acquisti conosciuti.

## Accessi e capacità di Scuola

I Talenti di accesso ai Lanci utilizzano record specialistici separati dalle linee ordinarie I–V.

Ogni accesso indica Scuola, livello, Grado minimo del personaggio, CAP, predecessore, costo T e Architetture ammesse.

Ogni capacità di Scuola identifica i propri sviluppi, il costo in unità Scuola, i Gate e i campi modificati. Il secondo sviluppo sostituisce il valore precedente della medesima funzione.

Le unità Scuola restano riservate alla progressione V e non attribuiscono automaticamente H o acquisti magici.

## P6 1 7 Capacità dirette indirette e informative

Ogni capacità dichiara quale procedura modifica o introduce.

Campi: Tipo di contributo \| Informazioni richieste

Offesa diretta \| Attacco, bersagli, danno, costi e quota offensiva

Difesa o reazione \| Evento che la autorizza, finestra, costo ed effetto

Controllo e movimento \| Spostamenti, percorso, resistenza, durata e cessazione

Sostegno \| Destinatari, beneficio, durata e compatibilità

Preparazione tattica \| Tempo richiesto, dato utilizzato e impiego successivo

Investigazione \| Evidenza esaminata, prova e informazione ottenibile

Interazione sociale \| Interlocutori, metodo e conseguenze consentite

Produzione e intervento tecnico \| Ricetta o sistema, strumenti, materiali, tempi e risultato

Una capacità informativa precisa che cosa può rivelare, mediante quali evidenze e con quale grado di certezza.

Osservazione, dichiarazione e inferenza rimangono distinguibili. Un’analisi non rende automaticamente accessibili dati assenti o impercepibili.

La scoperta dei nemici è progressiva. Un record può autorizzare l’identificazione di proprietà concrete, entro i propri limiti; non rende pubblica l’intera scheda dell’avversario.

Le capacità indirette definiscono un contributo utilizzabile: un’informazione, una preparazione o una modifica espressa della procedura. La sola descrizione narrativa non assegna bonus.

## P6 1 8 PNG alleati animali famigli e cavalcature

Ogni soggetto dispone di un profilo autonomo e di un’identità d’istanza.

Campi: Area \| Campi richiesti

Identità \| Modello, istanza, natura del soggetto e Definizioni GDR

Accesso \| Fonte della disponibilità, legame e requisiti

Capacità \| Pilastri, Macro, accessi e capacità effettivamente possedute

Risorse \| Massimi, Correnti e budget nominale AP

Mobilità \| Movimento, modalità ammesse, massa e ingombro

Controllo \| Autonomo oppure controllato; controllore e condizioni

Ordini \| Comandi disponibili, canale, portata e comprensione

Azioni \| Metodi, costi, attacchi e reazioni consentite

Persistenza \| Richiamo, separazione, riposo, bisogni e cessazione

Danni e Stati \| PF, protezione personale e conseguenze pertinenti

Dotazione \| Oggetti e scorte realmente disponibili

PWR \| Componente propria e modalità d’inclusione nella valutazione

Una presenza controllata dichiara la condivisione degli AP e della quota offensiva con il controllore. Il suo budget nominale non si aggiunge a quello del personaggio.

Una presenza autonoma conserva il proprio ciclo e le proprie risorse.

Gli ordini vocali ordinari rispettano la portata di 5 metri. Estensioni a 10 o 20 metri richiedono la fonte espressa pertinente.

Il record distingue il costo dell’ordine da quello dell’azione, indicando quando il primo è già compreso.

Famiglio, animale e cavalcatura conservano il proprio corpo. Il loro Movimento e i loro PF non sono risorse aggiuntive del personaggio.

Per una cavalcatura, il profilo biologico e la voce economica del catalogo rimandano allo stesso modello. Sella, bardatura e altri oggetti sono dotazioni separate.

Prezzo e disponibilità di una cavalcatura non sostituiscono il suo profilo operativo.

## P6 1 9 Oggetti armi armature e mezzi

I record delle dotazioni distinguono modello, esemplare, configurazione e stato effettivo.

Campi: Famiglia \| Campi specifici

Oggetto ordinario \| Funzione, quantità, massa, prezzo, accessibilità e consumo

Arma \| Macro, SC, Gate, mani, modalità, AP, danno, tipo, PEN e portata

Munizione o caricatore \| Compatibilità, quantità, capienza e stato di caricamento

Armatura o scudo \| Posizioni, requisiti, protezione, massa, IP e degradazione

Oggetto con proprietà speciali \| Proprietà nominate, attivazione, cariche, durata e compatibilità

Supporto magico \| Scuola, contenuto, requisiti, capienza e riserve

Mezzo \| Propulsione, ambiente, conduzione, sagoma, posti, portata, IP e prestazioni

Ricetta \| Accessi, postazione, componenti, quantità, tempi, prove e risultato

Kit \| Composizione esatta, quantità, massa e funzioni disponibili

Ogni Gate nomina il parametro richiesto. Un Gate CAP conserva tale significato e non viene trasformato in una soglia operativa implicita.

Le modalità alternative di un’arma dichiarano separatamente tutti i campi che cambiano.

La protezione personale rispetta il limite del 50% del danno previsto dal combattimento. Protezione personale e Integrità strutturale mantengono procedure distinte.

I mezzi registrano separatamente azioni dell’equipaggio e Movimento del veicolo. Più occupanti non moltiplicano la quota di spostamento del medesimo mezzo.

Un oggetto può ospitare al massimo cinque proprietà speciali, salvo una deroga espressa. Ogni proprietà mantiene identità, condizioni e criterio PWR.

Le proprietà complesse ricevono la valutazione prevista dal Capitolo IX. Un valore ND resta dichiarato come tale e non viene conteggiato come zero.

## P6 1 10 Definizioni GDR e PWR

Ogni elemento riporta una o, quando necessario, due Definizioni GDR.

Le etichette descrivono gli effetti disponibili. Non concedono capacità, bersagli, danni, informazioni o eccezioni.

Un potenziamento può conservare le Definizioni della capacità modificata quando la funzione rimane la stessa. Se introduce una funzione diversa, le etichette vengono aggiornate entro il limite di due.

La valutazione PWR distingue:

acquisizione personale;

beneficio assegnato a una destinazione;

dotazione funzionale;

soggetto autonomo;

presenza controllata;

concessione ancora disponibile.

Ogni contributo si conteggia una sola volta secondo il Capitolo IX.

Il record indica se il valore è riferito al singolo elemento, alla progressione cumulativa o alla configurazione completa. Questi valori non si sommano nuovamente quando comprendono gli stessi contributi.

Una SC non duplica il valore numerico della Macro madre.

Le concessioni non assegnate non producono potenza applicata. I passivi vengono valutati mediante i coefficienti della funzione concessa quando previsto, senza attribuire loro automaticamente il valore di una capacità attiva.

Una presenza già inclusa nella valutazione del controllore non viene aggiunta nuovamente come alleato esterno.
