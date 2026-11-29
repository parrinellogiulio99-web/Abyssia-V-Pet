# Decisioni per l'autore

> **Già decise il 29/11/2026**:
> - C-1/VI-01/D1: a MdS pari prevale il Target più alto (errata E1-01).
> - PWR: revisione PWR-2 con IPC (`reports/PWR_REVISIONE.md`).
> - Decisioni della Guida: profilo motore (`docs/PROFILO_MOTORE.md`), che dà un default anche alla maggior parte delle voci qui sotto.
> - Correzioni: errata separata (`reports/ERRATA.md`).
>
> Le altre voci restano aperte per il manuale da tavolo: il motore usa il default del profilo finché l'autore non decide.

Raccolte dalle sezioni «Decisioni per l'autore» di `analisi/<area>/anomalie.md`. Ogni voce rinvia all'anomalia che la motiva. Finché una decisione è aperta, il motore applica la lettura letterale del testo; dove il testo non decide, applica la politica indicata nel codice.

## Motore centrale (Cap. I-II)

- **C-1 (I.3.3)** A parità di MdS vince l'R più basso. Poiché R = T − MdS, questo equivale a far vincere il Target più basso: nelle contrapposte con Target diversi di 1, il 9% dei confronti viene deciso a favore del meno abile. Nel Cap. VI rende inutile un +1 alla Difesa quando i Target sono pari (VI-01). Opzioni: (a) mantenere; (b) a MdS pari prevale il Target più alto; (c) stallo (in Attacco/Difesa: vince il Difensore).
- **C-2 (I.7.6)** Con un Target frazionario il MdS è frazionario: va troncato (floor) o conservato?

## Cap. III-IV Creazione e Macro

- **D-1 (III-01).** Che cosa fare di «Bruiser / Demolitore»?
  - (a) Rinominare TAG-R02 in una coppia da 2 posizioni.
  - (b) Rendere «Demolitore» un qualificatore (0 posizioni).
  - (c) Introdurre un'eccezione esplicita al limite di 2.
- **D-2 (III-02).** Le etichette «Supporto Tecnico», «Supporto Tattico» e «Analista dell'Anomalo» vanno:
  - (a) aggiunte a IX.10.10;
  - (b) sostituite negli archetipi con voci esistenti.
- **D-3 (III-04).** Il margine zero delle finestre della V va:
  - (a) lasciato così (scelta di design forte);
  - (b) ampliato, per esempio anticipando una P di Classe o spostando le finestre di un Grado;
  - (c) gestito permettendo che P3 o Sc contribuiscano al nodo A/B.
- **D-4 (III-05).** I G vincolati eccedenti la Conoscenza possono:
  - (a) convertirsi in G generici dopo XXXIII o quando la Conoscenza è piena;
  - (b) restare inutilizzati (comportamento attuale);
  - (c) essere ridotti a 21;
  - (d) essere compensati con +1 Conoscenza per ogni tracciato Incantesimi.
- **D-5 (III-06).** Le H concesse ai III/IV non magici:
  - (a) restano in attesa (attuale);
  - (b) possono valere come S;
  - (c) vanno sostituite nelle matrici.
- **D-6 (III-03).** Destinazioni ammesse per P e M di Classe e Sottoclasse:
  - (a) qualsiasi destinazione, salvo vincolo espresso;
  - (b) vincoli per modulo o percorso, che andrebbero elencati.
- **D-7 (III-08).** Si vuole un «profilo motore» ufficiale che renda deterministici Scena, prova significativa, premi del Dossier e ricarica dell'Erudizione?
- **D-8 (IV-03).** Il MdS con Target frazionario va:
  - (a) arrotondato per difetto;
  - (b) lasciato frazionario.

## Cap. V Talenti

1. **Cumulo fra passivi equivalenti (V-01).**
   - a) Sempre in somma (fonti diverse = funzioni diverse).
   - b) Anti-Stacking, cioè resta solo il maggiore, e quindi una delle due voci va rimossa o resa alternativa.
   - c) Sostituzione esplicita voce per voce.
2. **Limite delle preparazioni (V-05).**
   - a) Regola unica: un B e un C per personaggio e linea.
   - b) Regola unica: un B/C.
   - c) Lasciare la variazione per gruppo e dichiararla in una tabella.
3. **Definizione di "fase distinta" (V-06).**
   - a) Un'unità di procedura con il proprio tempo nativo.
   - b) Un cooldown fisso (per esempio 10 minuti).
   - c) Un confine dichiarato da ogni procedura di VIII/IV.
4. **Conversione AP→tempo fuori dal combattimento (V-07).**
   - a) Default globale.
   - b) Tempo esplicito obbligatorio in ogni record.
   - c) Lasciare il tempo "ordinario del metodo", che richiede una tabella dei tempi nativi.
5. **INT-02 a soglia 11 (V-02)**: confermare l'eccezione?
6. **Nomi delle Sub (V-04)**: quale fonte è canonica, IV.3 oppure V.7?

## Cap. VI Combattimento

- **D1 (VI-01)** Spareggio Attacco/Difesa a margini pari: (a) lasciare "R più basso" (attuale; +1 alla Difesa inefficace a Td = Ta); (b) a margini pari vince il Target maggiore; (c) in Attacco/Difesa i margini pari sono sempre parità ⇒ Difensore (rimuove il piatto, abbassa le probabilità di colpo).
- **D2 (VI-02)** Parità d'Iniziativa: (a) COO, poi COG, poi seme; (b) PG prima dei PNG; (c) tiro 1D6 registrato.
- **D3 (VI-03)** "Prova solo se incerta" nel motore: (a) in scansione tattica si tira sempre; (b) si tira solo con un modificatore o condizione attiva (terreno, Prono, carico, Stordimento, pericolo); (c) soglia: si tira se P(successo) < 100% con T operativo.
- **D4 (VI-05)** Copertura: (a) raycast su punti della sagoma con soglie 25/50/75; (b) celle-ostacolo tipizzate (mezzo muro = COV-001, ecc.); (c) mantenere scelta manuale del game master.
- **D5 (VI-04)** Quota offensiva: Mantenere Presa e Svincolamento contano? (a) nessuno dei due; (b) solo Svincolamento; (c) entrambi.
- **D6 (VI-06)** Timer in secondi nella scansione: (a) timestamp (round, slot d'Iniziativa); (b) tutti i timer scadono a fine round; (c) a fine turno del soggetto.
- **D7 (VI-16)** Confermare che tutte le penalità a uno stesso Target sono equivalenti (una sola penalità + un solo bonus per prova) e citarlo in VI.4.1? (a) sì; (b) no, definire famiglie di funzione (postura, distanza/copertura, stato mentale, stabilità).
- **D8 (VI-09)** Correre: (a) invariato; (b) una sola fase di Corsa per turno; (c) Correre aggiunge 4 m ma conta come metri acquistati (P) e non cumula oltre 2 fasi.
- **D9 (VI-11)** Non viventi a 0 PF: (a) distrutti/inerti immediatamente; (b) record di categoria in XII/XIV; (c) applicare VI.11 tranne Instabilità.

## Cap. VII Magia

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

## Cap. VIII Equipaggiamento

- **D-1 (VIII-05) Fabbrica-rivendi**: (a) i beni autoprodotti non si rivendono; (b) rivendita limitata a materiali + servizio di lavoro (formula in µ/min); (c) budget giornaliero del mercante più accettazione con tiro; (d) prezzo d'acquisto dei componenti molto più alto, per esempio ×10.
- **D-2 (VIII-03) Gate pari**: (a) mantenere (massa −10%); (b) dare un vantaggio funzionale (PEN +1, portata, IP 7); (c) ridurre a 4 gradini di Gate.
- **D-3 (VIII-04) Serie d'armatura**: (a) mantenere; (b) PA +1 a partire da una serie (per esempio 15); (c) introdurre un malus di massa per le pesanti, così che le serie leggere servano.
- **D-4 (VIII-02) WM-PUG-11/12**: rivedere danno, massa o prezzo, oppure dichiararli intenzionalmente dominati.
- **D-5 (VIII-06) Mercati**: tabella esplicita categoria/ID → MKT. MKT-04/05 cumulativi sì o no? Dove si vendono serie 11–13, VCL, CAV, FIN, BAR, DEV e servizi?
- **D-6 (VIII-07) Negoziazione**: tabella degli esiti (per esempio Successo −10%, Critico −20%, Fumble rifiuto o −1 Reputazione) oppure nessun effetto sul prezzo.
- **D-7 Difficoltà di fabbricazione**: il Target è solo il valore operativo della Macro, uguale per Gate 9 e Gate 17 una volta soddisfatto il Gate. Va bene così o serve un modificatore per Gate_fab o qualità?
- **D-8 (VIII-01)** Gate di LAV-TRA: «0» oppure «—».
- **D-9 (VIII-13)** Per il videogioco: modello di vento e fondo (tabelle casuali o dati di mappa)?

## Cap. IX/XII PWR e Bestiario

1. **Q di riferimento** (IX-05/06/11): (a) sostituire Q = 50 con Q dei PG appena creati (≈ 359) e rigenerare le 80 configurazioni; (b) più tabelle per traguardi di Grado PG (I, X, XX, XXXIII); (c) lasciare Q = 50 come puro esempio aritmetico e togliere le etichette di Grado nominale.
2. **Soglia 7** (IX-07): (a) mantenere il cliff; (b) contributo continuo 3·v per tutti i valori; (c) soglia diversa per creature (es. 3).
3. **PWR come difficoltà** (IX-08): (a) il PWR resta solo «potenza contabile» e il videogioco usa un indice di difficoltà separato (EHP×DPR, Lanchester); (b) introdurre nel PWR termini per AP/colpi, Target d'attacco e PF effettivi; (c) aggiungere un moltiplicatore per numero di attori (es. √N o N^0,5 sul gruppo).
4. **Unità comune armi/armature vs attacchi naturali** (IX-09): (a) Gate per tutti; (b) formula d'offesa/PA per tutti; (c) tabella di conversione.
5. **Premi e classi** (IX-10/13): (a) B legato alla classe (attuale); (b) B legato al PWR; (c) vincolo costruttivo di PWR crescente per classe; e se introdurre un tetto o una scala oltre ρ 1,65.
6. **Pertinenza allo scenario** (IX-14): (a) PWR operativo completo; (b) mappa ambito→Pilastri/Macro; (c) lasciare alla Guida (non deterministico).
7. **Scelta delle due Definizioni GDR** (IX-15): criterio di ordinamento deterministico (PWR delle fonti che la sostengono? frequenza d'uso?).

## Cap. X, XI, XIII-XV

1. **Blocco del Dossier (G-02)**: deve avere un costo? Opzioni: (a) nessun costo (come ora); (b) massimo un blocco per istanza; (c) +1 C a ogni ripresa; (d) il blocco richiede una condizione narrativa dichiarata nel record del Dossier.
2. **Arretramento magico senza Faglia (XI-02)**: (a) vietato; (b) ancoraggio obbligatorio per ogni Dossier; (c) senza Faglia l'ancoraggio è un luogo-chiave dichiarato nella preparazione.
3. **Proposto ritirato (XI-03)**: (a) nuovo stato terminale "Ritirato" senza debito; (b) cancellazione del record; (c) torna "non accessibile".
4. **Stabilizzazione combinata con ACT-XIV-02 (XIV-05)**: (a) senza secondo costo, come per l'Emorragia; (b) richiede un secondo OGG-030.
5. **Corpi senza fabbisogno idrico (X-02)**: (a) nessun contatore S; (b) Q = 0 ⇒ finestra completa.
6. **Granularità di porzioni e acqua (G-05)**: unità minima? (a) libera, come ora; (b) 0,5 porzione e 0,05 L; (c) arrotondare per difetto al grano.
7. **Sezione "Tecniche della guida" (XV-01)**: (a) eliminarla dal regolamento; (b) tenerla come appendice non normativa con le meccaniche riscritte sul roll-under.
8. **Per il videogioco (G-01)**: le scelte della Guida diventano (a) dati di livello o scenario (intensità, Zona F, rilevanza, condizioni terminali), oppure (b) regole di default del motore (per es. "attività senza tag obiettivo = stallo")? Serve una lista ufficiale di default.
