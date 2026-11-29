"""Testo del frontespizio LB2 e del nuovo Capitolo XVI (regole della revisione)."""

FRONTESPIZIO = r"""
# 3D6 ABYSSIS — Gioco completo

## Edizione LB2 — revisionata e ottimizzata (29 novembre 2026)

Questa edizione riunisce in un unico volume il manuale **LB1** del 16 ottobre 2026, completo dei Capitoli I-XV, dei cataloghi e delle appendici, con le correzioni e i bilanciamenti decisi dall'autore dopo la verifica matematica e la simulazione.

**Cosa cambia rispetto a LB1**

- **Refusi e incoerenze** corretti direttamente nel testo: ID e rinvii errati, termini residui, simboli in conflitto, nomi uniformati. L'elenco puntuale è nel registro delle modifiche del repository (`reports/REVISIONE_LB2_registro.md`).
- **Spareggio delle contrapposte**: a parità di Margine prevale il Target più alto (I.3.3).
- **Bilanciamento** di magia offensiva, Artigli, Manto e Schermo, Gradi senza miglioramento, Occulto Innato, armi e armature, economia e fabbricazione. Le regole aggiornate sono raccolte nel **Capitolo XVI**, che prevale sulle parti precedenti in caso di differenza.
- **Regole ufficiali** per i casi prima lasciati interamente alla Guida (XVI.2): Iniziativa, copertura, sorpresa, prove «se incerte», timer, Dossier, sopravvivenza, mercati, negoziazione.
- **Difficoltà degli incontri** misurata con il nuovo **Indice di Pressione di Combattimento (IPC)**, calibrato su 24.000 scontri simulati. Il PWR resta la misura dello sviluppo del personaggio (XVI.5).

Le probabilità, le scale e le matrici del motore sono state verificate con oltre 40.000 controlli automatici. Il bilanciamento è stato misurato con simulazioni Monte Carlo; il beta test al tavolo resta lo strumento per confermarlo con persone reali (modulo A29).
"""

CAPITOLO_XVI = r"""
Capitolo XVI Revisione LB2: regole aggiornate e bilanciamento

Questo capitolo raccoglie le regole introdotte dall'edizione LB2. Prevale sui capitoli precedenti in caso di differenza. Le modifiche puntuali ai record (incantesimi, armi, armature, talenti) sono già riportate nei rispettivi cataloghi.

# XVI.1 Principi della revisione

XVI.1.1 Le regole di questo capitolo derivano dalle decisioni dell'autore del 29 novembre 2026, prese dopo la verifica matematica completa del sistema e la simulazione degli scontri.

XVI.1.2 Le regole di XVI.2 trasformano in procedure ufficiali le scelte che il testo lasciava interamente alla Guida. La Guida resta arbitro della narrazione e dei casi che queste procedure non prevedono; quando le applica, gioco al tavolo e versione digitale producono gli stessi esiti.

# XVI.2 Procedure ufficiali per le decisioni della Guida

## XVI.2.1 Prove e combattimento

**Spareggio delle contrapposte (I.3.3).** A parità di categoria e di Margine prevale il Target Finale più alto; a parità anche di Target si ha stallo. In Attacco contro Difesa lo stallo favorisce il Difensore (VI.4.3). La matrice VI.15.1 aggiornata è in XVI.8.

**Parità d'Iniziativa (VI.1.2).** Agisce prima chi ha COO più alta, poi COG più alta. Se la parità persiste, un tiro di 1D6 per ciascuno, ripetuto finché serve, fissa l'ordine una volta per tutto lo scontro.

**Prova «solo se incerta» (I.1.1, VI.3.6-3.11).** Fuori dalla scansione tattica un gesto ordinario riesce senza tiro, salvo che un fallimento comporti un pericolo (caduta, danno, perdita di galleggiamento). Durante la scansione tattica si tira quando è attivo almeno un modificatore o una condizione (terreno difficile, Prono, carico, Stordimento, Paura) oppure quando il fallimento comporta un pericolo.

**Copertura (VI.8.1).** Si stima la quota della sagoma del bersaglio nascosta all'attaccante: meno di un quarto COV-000 (0); da un quarto a metà esclusa COV-003 (−1); da metà a tre quarti esclusi COV-001 (−2); da tre quarti al totale escluso COV-004 (−3); totale COV-002 (tiro diretto indisponibile). Nelle versioni digitali la quota si misura con linee di vista su punti della sagoma.

**Sorpresa (VI.1.3-1.4).** Un soggetto è sorpreso se, all'avvio della scansione, non ha percepito la minaccia: Percezione Passiva inferiore alla difficoltà del segnale (II.4.3), oppure Reattività M-14 non prevalente sulla Furtività M-30 attiva.

**Quota offensiva (VI.2.4).** Mantenere una Presa e lo Svincolamento non consumano la quota offensiva.

**Timer in secondi (VI.8.6, VI.9.4-9.5).** In scansione tattica ogni intervallo di 6 secondi di un timer (apnea, Paura, veleno, Fatica) scade alla fine del turno del soggetto interessato.

**Penalità sullo stesso Target (I.1.5, XIV.3.1).** Per una prova si applicano una sola penalità, la peggiore, e un solo bonus, il maggiore, salvo le somme espressamente previste (distanza + copertura, VI.8.2).

**Correre (VI.3.6).** Al massimo una fase di Corsa per turno.

**Non viventi a zero PF (VI.11).** Costrutti, oggetti animati e corpi non viventi a 0 PF sono distrutti o inerti, senza Instabilità.

**Mantenimenti con AP insufficienti (VI.2).** Si pagano nell'ordine Nuoto, Arrampicata, Presa; quelli non pagati cessano.

**Incidenti dei mezzi (VI.14).** La gravità dipende dalla velocità d'impatto: fino a 10 km/h grado I, fino a 40 km/h grado II, oltre grado III.

**Durate in round degli incantesimi (Cap. VII).** Una durata di «n round» parte dal turno del lanciatore e termina all'inizio del suo n-esimo turno successivo.

**Margine con Target frazionario (I.7.6).** MdS = parte intera inferiore di (T − R).

## XVI.2.2 Progressione e campagna

**Premio del Critico naturale (III.3.6).** È significativa una prova richiesta da una procedura il cui esito modifica lo stato di gioco. Si assegna al massimo un premio per Sub-Competenza per Scena.

**Erudizione (IV.6.4).** Si ricarica 24 ore dopo l'ultimo uso.

**Addestramento (III.3.4).** Richiede un luogo o un istruttore pertinenti alla Macro, dichiarati dalla Guida o dallo scenario.

**Blocco del Dossier (XI.3.2, XI.12.13).** Un Dossier si può bloccare al massimo due volte per istanza; ogni ripresa aggiunge +1 al contatore C dell'Orologio.

**Rilevanza per l'Orologio (XI.6).** Sono rilevanti gli eventi dichiarati come trigger del Dossier; un'attività che non persegue un obiettivo dichiarato conta come stallo.

**Stato Ritirato (XI.3.1).** Un Proposto ritirato dalla disponibilità passa allo stato terminale Ritirato, senza debito D.

**Arretramento magico (XI.5.12).** È ammesso solo se il Dossier ha un ancoraggio registrato. Un Dossier senza Faglia può registrare come ancoraggio un luogo-chiave dichiarato in preparazione.

**Partecipazione al premio (XI.10.2).** Riceve il premio il PG presente ad almeno metà delle scene del Dossier o alla scena di completamento.

**Reputazione (XI.13.2).** Varia solo per eventi dichiarati con la variazione esplicita.

## XVI.2.3 Sopravvivenza

**Intensità di sforzo (X.3.2).** E0: riposo, veglia, marcia lenta. E1: marcia, lavoro ordinario. E2: corsa, nuoto, arrampicata, combattimento, trasporto pesante.

**Intensità climatica (X.5).** Temperatura percepita da 10 a 25 °C: 0. Da 0 a 10 °C o da 25 a 32 °C: 1. Da −10 a 0 °C o da 32 a 40 °C: 2. Oltre: 3.

**Corpi senza fabbisogno idrico (X.2).** Non hanno il contatore S.

**Granularità.** Il cibo si misura a mezze porzioni, l'acqua a 0,05 L.

**Sonno volontario (COND-026).** Dura il tempo dichiarato (8 ore se non indicato); termina alla scadenza o se il soggetto subisce danno.

**Stabilizzazione dopo l'Emorragia (XIV.9).** Quando ACT-XIV-02 stabilizza, non richiede un secondo OGG-030.

**Percezione.** Un canale è libero se c'è linea di vista oppure se il suono non incontra barriere solide entro 10 m.

## XVI.2.4 Economia

**Rivendita (VIII.8.2).** Un bene si rivende alla metà del prezzo, arrotondata per difetto. Un bene autoprodotto si rivende al massimo per il costo dei materiali più il compenso di lavoro (1 microcredito al minuto).

**Negoziazione (VIII.8.6).** Effetto sul prezzo: Critico −20%, Successo −10%, Equal −5%, Fallimento invariato, Fumble: trattativa rifiutata per 24 ore. In vendita gli stessi valori si applicano a favore del PG.

**Mercati (VIII.8.4).** Ogni mercato è cumulativo: vende tutto ciò che ha Gate non superiore al proprio massimo. Le categorie prima non assegnate (armature delle serie 11-13, mezzi, cavalcature, finimenti, bardature, dispositivi, servizi) si trovano nel mercato corrispondente al loro Gate.

**Vento e fondale (VIII.11).** Una volta al giorno si tira 1D6. 1-2 calmo (nessun modificatore); 3-4 moderato (−1 alla conduzione di mezzi a vela o leggeri); 5 forte (−2 e velocità di crociera ridotta di un terzo); 6 burrasca (−3, crociera dimezzata, uscita sconsigliata). Lo stesso tiro determina il fondale, con le stesse fasce di difficoltà.

## XVI.2.5 Talenti e magia

**Fase distinta (V.2.6).** È un evento procedurale con proprio inizio e fine; fra due usi della stessa abilità passano almeno 10 minuti di gioco.

**Durata fuori combattimento delle azioni in AP (V.2.4).** 6 secondi per ogni ciclo di budget AP necessario a pagarle.

**Predicati del mondo («realmente», «pertinente», «effettivo»).** Sono soddisfatti se l'elemento della scena possiede la caratteristica richiesta dal record.

# XVI.3 Creazione e progressione

XVI.3.1 **Destinazioni di P e M (III.3.2).** I punti P e M concessi da Classe e Sottoclasse si assegnano liberamente fra i Pilastri e le Macro citati dal modulo o dal percorso, oppure appartenenti al suo Polo. Se il modulo non ne cita, la destinazione è libera entro il CAP.

XVI.3.2 **Finestre dei Lanci (III.4.4).** Il requisito di CAP per aprire la finestra di un Lancio si verifica con la migliore coppia fra i tre Pilastri A, B e C della Scuola.

XVI.3.3 **G vincolati in eccesso (III.4.3).** Quando la Conoscenza massima è piena, i G vincolati residui si possono spendere come G generici.

XVI.3.4 **H senza Lanci (III.3.2).** Un personaggio che non possiede alcun Lancio può spendere ogni H come una S.

XVI.3.5 **Valore iniziale di un nuovo Lancio (IV.4, VII.3).** Quando si acquisisce un nuovo livello di Lancio, la sua Macro parte dal valore del livello precedente meno 2, con minimo 7 ed entro il CAP del nuovo livello.

XVI.3.6 **Passivi con effetto equivalente (V.4).** I Talenti passivi di fonti diverse con lo stesso effetto si sommano: ciascuno è una funzione distinta.

XVI.3.7 **Preparazioni attive (V.7).** In tutti i gruppi di famiglie un personaggio mantiene al massimo una preparazione B e una C attive per linea.

XVI.3.8 **Definizioni GDR (III.2.3, IX.10.10).** «Demolitore» è un qualificatore e non occupa posizioni: la coppia «Bruiser / Demolitore» occupa le 2 posizioni di Bruiser. Entrano nel catalogo IX.10.10 tre nuove definizioni:
- **Supporto Tecnico**: sostiene il gruppo con riparazioni, strumenti, dispositivi e interfacce;
- **Supporto Tattico**: coordina posizioni, tempi e risorse del gruppo durante l'azione;
- **Analista dell'Anomalo**: studia e classifica fenomeni, entità e tracce anomale.

Quando un elemento ha più di due funzioni, si scelgono le due sostenute dal PWR più alto delle fonti; a parità si segue l'ordine del catalogo IX.10.10.

XVI.3.9 **Nomi delle Sub-Competenze.** Sono canonici i nomi di IV.3. Gli ID restano invariati.

# XVI.4 Magia

XVI.4.1 **PM dei lanciatori senza FAT nella coppia della Scuola (II.2.4, VII.1).** Per l'Occulto Innato (SCU-04) l'indice PM usa il migliore fra FAT e CAR: Indice PM = max(FAT, CAR)/2 + 2, letto nella stessa scala. Le altre Scuole hanno FAT nella coppia A/B e restano invariate.

XVI.4.2 **Curva del danno magico diretto.** Dardo di risonanza e Impulso d'interfaccia (principali e Sub-Incantesimi) usano la stessa curva, a costi in PM invariati. Gradi principali: I 1D4+1, II 1D6+1, III 2D4+1, IV 2D6, V 2D6+2. Sub-Incantesimi: VI 3D6, VII 3D6+2, VIII 4D6. Fino al Grado III costano 1 AP.

XVI.4.3 **Allineamento della Tecnologia Aliena.** I Sub-Incantesimi di Impulso d'interfaccia hanno gli stessi PM e AP di quelli del Dardo (3, 4, 5, 6, 7, 8, 10, 11 PM; 1 AP fino al Grado III, poi 2). Schermo d'interfaccia riduce 1/1/2/2/3 danni per evento durante la sua durata; Manto protettivo assorbe 1/2/3/4/5 PF in un solo evento.

XVI.4.4 **Artigli di risonanza.** Il danno di ogni Grado aumenta di 1 (Grado I: 2 Tagliente), così da non essere mai inferiore al colpo a mani nude REF-NU.

XVI.4.5 **Gradi con miglioramento.** Ogni Grado migliora il precedente:
- Velo dei sensi V: −3 a M-14;
- Memoria V: effetto di 10 minuti;
- Decantazione VI: −3 PC;
- Lente d'interfaccia, Sub SC02: durata pari al Grado, in round.

XVI.4.6 **Contromisure estese.** Cerchio di avversione protegge da tutte le evocazioni e le entità ostili della natura indicata, non solo dagli attacchi EVO-DEM. Dose antidotica neutralizza tutti i veleni ordinari (COND-021), non solo il Veleno velante.

XVI.4.7 **Cadenza dei Gradi alti.** I Gradi VIII restano colpi decisivi: circa un lancio per riserva piena.

XVI.4.9 **Talenti della magia offensiva.** Ogni Maestria magica (H) sulla Sub-Qualità di un incantesimo d'attacco aggiunge +1 al danno lordo di quell'incantesimo (massimo +3). Il Talento di accesso al Lancio concede +1 al Target degli incantesimi d'attacco della propria Scuola. Il lanciatore offensivo raggiunge così il 56-70% dell'offesa del combattente da mischia ai Gradi avanzati, e resta il ruolo con più gittata, aree e controllo (`reports/PROGRESSIONE_IPC.md`).

XVI.4.8 **PM e carriera magica.** Ogni livello di Lancio posseduto aggiunge +1 al Massimo dei PM, fino a +8, entro il tetto totale di 25 (II.2.6). Effetto verificato, a confronto con un'arma senza Talenti: il lanciatore offensivo ottiene circa il 78% del danno per scontro alla creazione, il 50% a metà carriera, il 59% ai Gradi avanzati e il 53% al vertice. A questo si aggiungono gittata, aree, assenza di Parata e controllo.

# XVI.5 PWR, IPC e difficoltà degli incontri

XVI.5.1 **Ruolo del PWR.** Il PWR misura lo sviluppo: progressione, fasce, quote e Definizioni GDR. Il contributo di Pilastri e Macro diventa continuo: c(Pilastro) = 3 × valore e c(Macro posseduta) = valore, per ogni valore da 1 in su. Scompare il salto a 7; i personaggi creati secondo il Capitolo III non cambiano.

XVI.5.2 **Indice di Pressione di Combattimento (IPC).** Misura la minaccia in combattimento. Per ogni unità si calcolano due termini rispetto al Combattente di riferimento R (Attacco 10, Schivata 10, PA 1, danno 1D6 PEN 0 a 1 AP, PF 10, AP 2).
- **Offesa relativa**: danno netto atteso per round dell'unità contro R, diviso per quello di R contro R.
- **Tenuta relativa**: round che R impiega ad abbattere l'unità, divisi per quelli che impiega ad abbattere un altro R.

L'IPC di un gruppo è il prodotto (somma delle offese) × (somma delle tenute). R vale 1; quattro R valgono 16.

XVI.5.3 **Rapporto e Grado d'Incontro.** ρ = IPC degli avversari / IPC dei PG. Il Grado d'Incontro si legge con le soglie di IX.11 applicate a ρ. La probabilità stimata che il gruppo vinca è 1 / (1 + ρ^3,16).

| Grado | ρ nominale | Vittoria stimata | Lettura |
|---|---|---|---|
| 1-4 | 0,20-0,50 | 99-90% | scontro di routine |
| 5-8 | 0,60-0,90 | 83-58% | impegnativo, PG a terra probabili |
| 9 | 1,00 | 50% | alla pari |
| 10-15 | 1,10-1,60 | 43-18% | pericoloso |
| 16 | ≥ 1,65 | ≤ 16% | proibitivo |

XVI.5.4 **Budget d'incontro.** Budget IPC = ρ nominale del Grado desiderato × IPC del gruppo. Il riferimento Q = 50 e le configurazioni di XII.15.3 sono sostituiti da questo calcolo. Si usa sempre l'IPC reale dei PG presenti. I valori IPC delle 80 tipologie del Bestiario sono nel repository (`data/cap09-12_pwr_bestiario/ipc_bestiary.json`); mediane per classe: Singolo 4, Gruppo 25, Mini Boss 73, Boss 117.

XVI.5.5 **Premi.** PExp = 40 × (B + parte intera di (g − 1)/4), con B di classe invariato (XII.15) e g = Grado d'Incontro IPC.

# XVI.6 Equipaggiamento e fabbricazione

XVI.6.1 **Armi di Gate pari.** Rispetto al Gate dispari precedente hanno +2 IP massimi, oltre alla massa ridotta del 10%.

XVI.6.2 **Armature delle serie 15-18.** Hanno +1 PA integra nella propria classe (leggera 2, media 3, pesante 4). Il limite della metà del danno (VI.6.2) resta invariato.

XVI.6.3 **Armi da pugno professionali.** WM-PUG-11 e WM-PUG-12 infliggono 1D2+1; WM-PUG-12 ha anche +2 IP (XVI.6.1).

XVI.6.4 **Difficoltà di fabbricazione (VIII.9).** Target della prova di fabbricazione − parte intera di ((Gate di fabbricazione − 11)/2), con modificatore minimo 0: Gate 13 −1, Gate 15 −2, Gate 17 −3.

XVI.6.5 **Gate di LAV-TRA.** Le lavorazioni di trasferimento non hanno Gate di fabbricazione («—»).

XVI.6.6 **Arma base nei kit (VIII.5).** I kit degli archetipi che non contenevano armi ricevono un'arma comune, pagata con i Crediti residui:
- Pistola compatta WC-F01-9 con un lotto di 10 cartucce AMM-003 (52 Cr): BO-03, BO-04, BO-05, BO-06, BO-07, BO-12, BO-15, BO-16, BO-19, BO-20, BO-21, BO-23;
- Randello WM-01 (4 Cr): BO-08, BO-09, BO-10, BO-17, BO-18, BO-22, BO-24.

I Crediti residui stampati in III.2.2 si riducono del costo dell'arma; masse e Carico restano entro i limiti. L'arma si usa con le Macro dell'archetipo o, in mancanza, con l'uso generale di XVI.6.7.

XVI.6.8 **Bonus di mischia (VIII.2).** Le armi da mischia (categorie CAT-M01-M10, comuni e professionali) aggiungono al danno lordo: +3 per Gate fino a 16 e +4 per Gate 17-18 se a una mano; +6/+8 e +1 PEN se a due mani. A parità di Gate un'arma da mischia a una mano infligge così circa il 78% del danno per AP di un'arma da fuoco e una a due mani circa lo stesso, contro il 35-45% di LB1. Il bonus non si applica agli attacchi naturali delle creature né a REF-NU.

XVI.6.9 **Target oltre 18.** Ogni punto di bonus al Target concesso da Talenti, Sub-Talenti o Maestrie che porterebbe il Target d'attacco oltre 18 diventa +1 al danno lordo di quell'attacco. Il Target resta 18 (Fumble invariato).

XVI.6.7 **Uso generale delle armi semplici (IV.1.3).** Senza la Macro pertinente, chiunque usa le armi semplici (randello WM-01, coltello WM-02, pistole compatte CAT-F01, balestre leggere CAT-D07) con Target Base 8 invece di 6, entro il CAP. Le altre armi seguono l'uso generale ordinario. Effetto: il personaggio non addestrato colpisce circa una volta su quattro, contro più di due su tre di un combattente addestrato.

# XVI.7 Ranghi di minaccia e scontri epici

XVI.7.1 **Ranghi.** Ogni creatura o PNG del Bestiario si può schierare a quattro ranghi: Base, Veterano, Élite, Leggendario. Ogni rango sopra Base aggiunge:
- +2 al Target d'attacco e alle Difese (Schivata, Parata);
- PF × 1,5, arrotondati per difetto;
- +2 al danno lordo di ogni attacco;
- +1 AP, fino a 15.

Facoltà, PA nativa e PEN restano invariate. Il rango si annota accanto all'ID (es. OST-B03 Élite).

XVI.7.2 **Effetto sull'IPC.** In mediana sul Bestiario ogni rango moltiplica l'IPC per circa 2,9 (Veterano), 6,1 (Élite) e 10,3 (Leggendario). I PF dei ranghi possono superare il tetto di 60: è una regola speciale dei ranghi. Il premio d'incontro usa il Grado IPC effettivo, come in XVI.5.5.

XVI.7.3 **Rango consigliato.** Grado d'incontro della tipologia mediana di ogni classe per il gruppo di riferimento (due combattenti, un tiratore, un lanciatore) costruito con Talenti, Sub-Talenti e incantesimi (`reports/PROGRESSIONE_IPC.md`, che riporta anche i Gradi PG intermedi). Per uno scontro impegnativo si sceglie il rango che porta al Grado d'incontro 5-12.

| Grado PG | Classe | Base | Veterano | Élite | Leggendario |
|---|---|---|---|---|---|
| I | Singolo | 1 | 4 | 12 | 16 |
| I | Gruppo | 4 | 16 | 16 | 16 |
| I | Mini Boss | 14 | 16 | 16 | 16 |
| IX | Singolo | 1 | 1 | 4 | 9 |
| IX | Gruppo | 1 | 8 | 16 | 16 |
| IX | Mini Boss | 5 | 11 | 16 | 16 |
| IX | Boss | 11 | 16 | 16 | 16 |
| XVII | Singolo | 1 | 1 | 2 | 4 |
| XVII | Gruppo | 1 | 4 | 16 | 16 |
| XVII | Mini Boss | 2 | 5 | 9 | 15 |
| XVII | Boss | 5 | 10 | 16 | 16 |
| XXV | Singolo | 1 | 1 | 1 | 2 |
| XXV | Gruppo | 1 | 2 | 11 | 16 |
| XXV | Mini Boss | 1 | 3 | 6 | 10 |
| XXV | Boss | 3 | 6 | 11 | 16 |
| XXXIII | Gruppo | 1 | 1 | 6 | 15 |
| XXXIII | Mini Boss | 1 | 1 | 3 | 5 |
| XXXIII | Boss | 1 | 3 | 6 | 9 |

Ai Gradi PG più alti la sfida si costruisce combinando più tipologie nello stesso incontro: l'IPC dello schieramento è (somma delle offese) × (somma delle tenute), quindi due Boss valgono circa quattro volte uno. A questo si aggiungono gli scontri epici di XVI.7.4.

XVI.7.4 **Scontri epici.** OST-G16, OST-G17, OST-G18, OST-G19, OST-G20, OST-MB09, OST-MB10 e OST-B10 (IPC da 466 a 3.220) sono **scontri epici**, pensati per gruppi di 5-6 PG al vertice o per le condizioni di vittoria alternative di XII.13. La loro scheda resta invariata; la Guida li dichiara epici nella preparazione dell'incontro.

XVI.7.5 **IPC di riferimento dei PG.** Gruppo di riferimento di 4 PG (due combattenti, un tiratore, un lanciatore) con Talenti e incantesimi: Grado I 34; V 54; IX 90; XIII 132; XVII 171; XXI 236; XXV 264; XXIX 318; XXXIII 468. Il valore esatto si calcola dalla scheda (XVI.5.2) o con il motore digitale.

# XVI.8 Matrice VI.15.1 aggiornata

Probabilità di colpo in %, con lo spareggio di XVI.2.1, Critico solo su 3 e nessun Dado Esteso.

| Target Attacco | Nessuna Difesa | Difesa 6 | Difesa 9 | Difesa 12 | Difesa 15 | Difesa 18 |
|---|---|---|---|---|---|---|
| 6 | 9,26 | 8,67 | 6,58 | 3,40 | 1,16 | 0,52 |
| 9 | 37,50 | 36,71 | 28,93 | 16,69 | 5,96 | 1,38 |
| 12 | 74,07 | 73,08 | 67,10 | 42,87 | 20,41 | 6,30 |
| 15 | 95,37 | 94,64 | 91,15 | 78,39 | 45,30 | 20,65 |
| 18 | 99,54 | 99,06 | 98,33 | 93,58 | 79,33 | 45,36 |

# XVI.9 Appendice non normativa: enigmi e minigiochi

XVI.9.1 La sezione «Tecniche della guida» che segue XV.7 è un'appendice non normativa di suggerimenti per la Guida. Le sue meccaniche si leggono così:
- ogni confronto fra giocatori è una prova contrapposta di I.3 (roll-under): prevale chi ottiene la categoria migliore e, a parità, il Margine maggiore;
- l'«Orologio» da 3 successi e 2 fallimenti si chiama **Sequenza di prove** e non ha relazione con l'Orologio del Dossier (XI.5);
- il titolo ripetuto «ENIGMI, MINIGIOCHI E PROVE DI LOGICA» va letto una sola volta.
"""
