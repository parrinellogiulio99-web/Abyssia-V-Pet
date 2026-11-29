# Anomalie verificate: Capitoli III e IV (LB1)

Premessa: tutti i conteggi dichiarati sono rispettati e tutti i valori numerici pubblicati coincidono con quelli ricalcolati. In dettaglio: 16/16/16 fonti, 61 Macro (44+9+8), 251 SC, 49 Root + 4 OR, 33 soglie fino a 20.000, totali delle matrici I–IV e V, 10 U per ogni percorso, tabella IV.5.2 (25 coppie, 106 presenze). Nei 25 archetipi tornano 18 P / 32 M / CAP / max 11, i parametri PF/PS/PM/AP/Iniziativa/Movimento/Carico (175 valori) e i Crediti residui. Il risultato concorda con la revisione precedente (Controllo/extra.json). Le anomalie che seguono sono quindi di coerenza, ambiguità o design.

## Anomalie

**III-01 — INCOERENZA fra parti.** Posizione: III.2.3 TAG-R02 «Bruiser / Demolitore» e BO-01 (orientamento identico). III.2.3: «Le due valenze costituiscono al massimo due Definizioni GDR complessive».
Evidenza: in IX.10.10 Bruiser = «DPS + Tank … Occupa due posizioni», e Demolitore = «Apripista o Sabotatore secondo lo scopo; DPS quando produce un'offensiva». Bruiser / Demolitore arriva quindi a 3 posizioni, a meno di leggere Demolitore come DPS, che però duplicherebbe Bruiser. BO-14 «Bruiser / Ritualista» resta a 2 perché Ritualista è un qualificatore di metodo.
Correzione: rinominare TAG-R02 (es. «Bruiser (DPS+Tank), qualificatore demolizione») oppure dichiarare in III.2.3 che Demolitore qui è un qualificatore.

**III-02 — INCOERENZA (terminologica).** Gli orientamenti «Supporto Tecnico» (BO-05, BO-15, BO-23), «Supporto Tattico» (BO-17) e «Analista dell'Anomalo» (BO-19) non compaiono nel vocabolario IX.10.10, che contiene solo «Supporto magico», «Supporto logistico» e «Analista». Le SC usano «DPS a distanza» (17 voci), mentre TAG-R06 e IX usano «DPS ranged».
Correzione: aggiungere le voci in IX.10.10 o mapparle (es. Supporto Tecnico → Riparatore/Operatore); uniformare «DPS a distanza / ranged».

**IV-01 — LACUNA del catalogo.** M-25 «Manipolazione e Manualità» (IV.3.3) non ha la riga di confine operativo, mentre IV.3 dichiara: «Ogni Macro riporta … confine operativo». Le altre 52 Macro la hanno.
Evidenza: la riga Categoria è seguita direttamente da SC-M025-01 (r.3480). Il checks.py fallisce su questo punto.
Correzione: aggiungere il confine, per esempio «Manualità generale; riparazioni M-32/33/36, scasso M-36, disinnesco M-34», ricavabile dalle note successive.

**III-03 — AMBIGUITÀ che blocca l'implementazione deterministica.** III.3.2: «P | +1 a un Pilastro ammesso dalla fonte»; «M | … entro CAP e vincoli della fonte»; IV.5.1: «ammessa dalla fonte». Nessuna matrice di Classe e nessuna casella di Sottoclasse dichiara quali Pilastri o Macro siano ammessi. Restano quindi indeterminati, per esempio, l'M1 del modulo A «Presenza combattiva» (solo Macro di combattimento?) e quelli del modulo C «Erudizione». Anche «sviluppabile» non è definito oltre il Possesso.
Correzione: aggiungere una regola di default, ad esempio «salvo vincolo espresso, qualsiasi Pilastro / qualsiasi Macro posseduta, Lanci compresi».

**III-04 — NOTA di design (vincolo stretto).** Architettura V, finestre dei Lanci (III.4.4 con le P della matrice V, III.4.3).
Evidenza (checks): con A = B = 11 alla creazione e tutte le 13 P di Classe successive alla creazione su A/B, il margine alle finestre II..VIII è +1, 0, 0, 0, 0, 0, +1. Una sola P su un altro Pilastro fa saltare la finestra corrispondente (III, IV, V, VI o VII). Inoltre Lancio I impone A = B = 11 alla creazione, cioè 8 dei 18 P. Il testo lo riconosce («può ritardare»), ma per un'IA di build o un videogioco la V non ha alcuna libertà sui Pilastri.
Proposta: scegliere fra le opzioni indicate in D-3.

**III-05 — LACUNA per videogioco (risorse inutilizzabili).** La matrice V concede 24 G vincolati, utili solo per elementi che occupano Conoscenza massima (III.4.3, II.5.4). Il G vincolato non può essere convertito.
Evidenza: a XXXIII, con tutte le P su A/B/C e i bonus massimi individuati (+2 dalle capacità «Repertorio» della Scuola, +1 da TAL-P-INT-01), si ottiene Conoscenza 20–21 per SCU-04 (BO-10, BO-20, BO-24) e 23 per SCU-05 (BO-19). Restano quindi da 1 a 4 G vincolati inutilizzabili in modo permanente. Il nodo CAR di SCU-04 non entra nella somma FAT+INT+EGO+COG.
Correzione: scegliere fra le opzioni di D-4.

**III-06 — NOTA di design.** Le matrici III (H3) e IV (H2) concedono H, che specializza solo Sub-Qualità magiche già sbloccate (III.3.2). Un personaggio III o IV senza Lancio le conserva in attesa per sempre (III.5.4, IV.6.3: nessuna conversione). Lo stesso vale per il G (III: 4, IV: 4), che però ha l'alternativa +1 Macro.
Correzione: chiarire se questo è voluto oppure prevedere un'alternativa per l'H (vedi D-5).

**III-07 — NOTA.** III.1.6 cita solo OR-04, BG-01 e BG-06 per le Macro di pool con prerequisito. Esiste anche **RD-12** (fissa M-15, pool M-17), dove M-17 richiede M-13 o M-16 da una fonte precedente: M-16 è nello stesso pool ma se ne può scegliere una sola.
Correzione: aggiungere RD-12 → M-17 agli esempi.

**III-08 — LACUNA per videogioco.**
- Premio del Critico naturale (III.3.6): «prova lecita e significativa» e la delimitazione della Scena sono a giudizio della Guida. In un motore il premio di 15 PExp × 251 SC × Scene diventa farmabile senza un criterio automatico.
- Dossier (III.3.5): lunghezza, difficoltà, bonus ≤ 40 e premi improvvisati sono dichiarati dalla Guida.
- Addestramento di 8 h (III.3.4): «metodo materialmente praticabile».
- Erudizione (IV.6.4): «ogni 24 ore» non ha un punto di ancoraggio (dall'ultimo uso? da un ciclo fisso?).
Correzione: in un profilo «motore», definire ad esempio: prova significativa = prova richiesta da una procedura con esito che altera lo stato; Scena = ID di scena del motore; ricarica dell'Erudizione all'alba di gioco o dopo un riposo prolungato.

**III-09 — NOTA.** Gli incrementi dei costi per Grado sono irregolari: 320 / 400 / 480 / 560 / 640 / 720 / **880** / 1000, con salti +80 ×5, poi +160 e +120. Con un passo costante di +80 il totale sarebbe 19.200. L'irregolarità serve evidentemente a raggiungere 20.000. Nessun errore aritmetico (somme, cumulativi e fasce sono corretti).

**III-10 — NOTA.** BO-09 ha orientamento «Healer / Ritualista», ma la nota dice «La vocazione Nuker richiede capacità offensive…». Probabile residuo di TAG-R12 «Nuker / Ritualista».
Correzione: riformulare la nota o l'orientamento.

**IV-02 — NOTA (implementazione).** Collisione di nomi: «TAG» indica sia il Pilastro sia gli ID dei Tag di ruolo (TAG-R01..14). Conviene distinguerli nel modello dati (es. `pillar.TAG` vs `role_tag`).

**IV-03 — NOTA (implementazione).** Valore operativo frazionario. Con un CAP ordinario x,5 sotto il permanente (perdita biologica), `operativo = min(perm, CAP)` vale x,5. Anche «min(6, CAP)» senza Possesso può valere 5,5. Il caso è coerente con I (r.429: Target frazionario letto con floor), ma il MdS = T − R diventa frazionario: serve fissare se il MdS va arrotondato. Va coordinato con il Cap. I.

## Decisioni per l'autore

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
