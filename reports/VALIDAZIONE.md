# Rapporto di validazione — 3D6 ABYSSIS (LB1, 16/10/2026)

Obiettivo: verificare che il sistema sia matematicamente corretto e utilizzabile come **motore di gioco** (GdR al tavolo, videogiochi, altre applicazioni).
Fonte canonica: pacchetto LB1. Le altre fonti (manuali PDF beta, Merged 01-12, patch P6) sono in `docs/storico/` e servono solo da confronto: LB1 le supera e in diversi punti le cambia, per esempio nella formula del Movimento.

## 1. Esito in breve

| Aspetto | Esito |
|---|---|
| Aritmetica del manuale (tabelle, formule, esempi, conteggi) | **Corretta.** 40.032 asserzioni superate. Le 16 fallite sono incoerenze di testo o di riferimento, non errori di calcolo. |
| Motore centrale (Cap. I-II) reimplementato da zero | **Tutte le tabelle pubblicate riprodotte esattamente**: probabilità 3D6, Dadi Estesi, Critici, scale PF/PS/PM/AP, griglie Movimento/Vs/SPELL, recuperi. |
| Combattimento (Cap. VI) reimplementato da zero | **Matrici VI.15.1-4 riprodotte esattamente** (colpo, Dadi Estesi, danno netto, cicli offensivi), insieme alla griglia danno VI.6.2 e alle cadute. |
| Cataloghi estratti in JSON | Tutti i conteggi dichiarati coincidono: 265 Gradi di Talento, 2.008 Sub-Talenti, 251 Sub-Competenze, 260 + 832 incantesimi, 98 capacità di Scuola, 260 armi, 442 ricette, 54 kit, 156 corpi, 80 tipologie e altro. |
| Determinismo per un videogioco | **Buono nel nucleo** (prove, AP, danno, risorse, condizioni), **incompleto ai margini**: varie decisioni affidate alla Guida richiedono una «politica del motore» (§5). |
| Bilanciamento (PWR come stima di difficoltà) | **Affidabile entro la stessa classe** di avversari (Spearman ρ ≈ 0,96 per i Singoli), **non confrontabile fra classi** (§4). |

Nessun playtest umano è stato svolto. Le simulazioni misurano l'economia AP/danno, non l'esperienza di gioco.

## 2. Metodo

1. **Estrazione**: LB1 è stato convertito in testo (`analisi/fonti/txtA`) e in Markdown leggibile (`docs/regole`). Parser riproducibili (`analisi/<area>/*.py`) generano i JSON in `data/<area>/`; ogni record conserva la riga d'origine.
2. **Verifica indipendente**: ogni area ha un `checks.py` che ricalcola formule e tabelle, controlla monotonia, domini, conteggi, riferimenti incrociati ed esempi del testo, e confronta con le evidenze della revisione precedente (`analisi/fonti/controllo_LB1`).
3. **Reimplementazione eseguibile** (`abyssis/`): il motore non usa i JSON delle tabelle pubbliche per calcolare. Le ricava dalle regole e i test (`tests/`) le confrontano con quelle stampate.
4. **Controllo incrociato**: i 375 parametri derivati dei 25 archetipi calcolati dal motore coincidono con quelli calcolati dall'analisi del Cap. III (che a sua volta coincide con i 175 valori stampati).
5. **Simulazione Monte Carlo** (`tools/simula_bestiario.py`): gruppi di PG prefabbricati contro le 80 tipologie del Bestiario.

Per rieseguire tutto: `python3 tools/verifica_tutto.py`. Lo stesso comando gira in CI ad ogni push (`.github/workflows/verifica.yml`).

## 3. Risultati per area

| Area | Asserzioni | Fallite | Dove |
|---|---|---|---|
| Motore: prove, risorse, combattimento, PWR/IPC, profilo (pytest) | 75 test | 0 | `tests/` |
| Cap. III-IV Creazione, progressione, Macro | 3.963 | 1 | `analisi/cap03-04_creazione_macro` |
| Cap. V Talenti e Sub-Talenti | 19.068 | 0 | `analisi/cap05_talenti` |
| Cap. VI Combattimento | 583 | 0 | `analisi/cap06_combattimento` |
| Cap. VII Magia | 5.527 | 0 | `analisi/cap07_magia` |
| Cap. VIII Equipaggiamento ed economia | 4.602 | 1 | `analisi/cap08_equipaggiamento` |
| Cap. IX e XII PWR e Bestiario | 5.105 | 7 | `analisi/cap09-12_pwr_bestiario` |
| Cap. X, XI, XIII-XV, Schermo, Appendici | 1.184 | 7 | `analisi/cap10-15_sopravvivenza_campagna_condizioni` |

Le 16 asserzioni fallite sono tutte anomalie del testo:
- 1 riga di confine mancante (M-25);
- 1 Gate scritto in due modi (LAV-TRA);
- 1 ID sbagliato (IX.6.2 cita PNG-N01 invece di PNG-N02);
- 5 non-monotonie e 1 inadeguatezza nelle configurazioni di riferimento del Bestiario;
- 1 rinvio a un'appendice inesistente (APP-K-024);
- refusi e la sezione «Tecniche della guida», incompatibile con il roll-under.

L'elenco completo, con posizione, evidenza e correzione proposta, è nei file `analisi/<area>/anomalie.md`.

## 4. Simulazioni: il PWR come metrica di difficoltà

Il calcolo del PWR del Bestiario è **aritmeticamente esatto**: tutti i 156 corpi e le 80 tipologie sono stati ricalcolati da zero. Il problema è il suo significato. Simulando gruppi di 4 PG appena creati contro ogni tipologia (`reports/simulazioni_bestiario.md`):

- **Entro una classe il PWR ordina bene la difficoltà**: ρ = 0,96-0,97 per i Singoli, 0,91 per i Gruppi.
- **Fra classi non è confrontabile**:
  - un Gruppo vale molto meno della somma dei suoi PWR, perché i membri deboli cadono uno a uno. OST-G04 (PWR 477) viene battuto nel 100% dei casi, mentre i Singoli di PWR ≥ 477 solo nel 2%;
  - Mini Boss e Boss a PWR ~470-650 sono invece imbattibili, come i Singoli di pari PWR.
- **Precipizio di difficoltà**: con PG di creazione, i Singoli fino a PWR ~240 sono quasi sempre battuti; sopra ~450 quasi mai. Il danno delle creature (2D6, 3D6, 2D6+2) contro PF 7-12 elimina un PG con un colpo, mentre i PG infliggono 1-3 danni.
- **19 archetipi su 25 iniziano senza arma** e combattono a mani nude (2 danni a Target 6). Per i lanciatori l'offesa è magica: non è modellata qui, ma va tenuta presente per il bilanciamento.
- Il riferimento Q = 50 del Cap. XII è irraggiungibile: ogni PG appena creato vale già almeno 359. Da qui deriva il dato noto, già dichiarato nell'attestazione LB1: 69 delle 80 configurazioni finiscono al Grado 16.

Per un videogioco conviene usare il PWR **solo all'interno della stessa classe** e affiancargli un indice di pressione di combattimento: danno atteso per round × PF effettivi, che si calcola esattamente con `abyssis.combat`.

## 5. Uso come motore per videogiochi

**Pronto e deterministico**: risoluzione delle prove con RNG iniettabile (replay e netcode), probabilità esatte per l'IA, risorse e parametri derivati, economia AP con primo budget e quota offensiva, Attacco/Difesa, danno con PA/PEN, zero PF, Instabilità e morte, cadute, Corruzione, contatori di sopravvivenza, Orologio del Dossier, macchina a stati delle 34 Condizioni (dati in `data/cap10-15_.../conditions.json`).

**Richiede una politica del motore**: il manuale delega alla Guida.
- Combattimento: sorpresa, parità d'Iniziativa, «prova solo se incerta», fasce di copertura, terreno difficile, gravità degli incidenti.
- Mondo di gioco: rilevanza dei trigger del Dossier, Reputazione, scorte di ricerca, negoziazione, conoscenze sui nemici.
- Talenti: circa il 50% delle capacità dei Sub-Talenti usa predicati sul mondo («realmente», «pertinente», «effettivo»), quindi richiede un modello dei fatti di gioco.

**Exploit da chiudere** prima di un'economia automatica:
- ciclo fabbrica-rivendi: in 424 ricette su 441 i materiali costano meno della rivendita;
- blocco del Dossier gratuito e illimitato;
- premio di 15 PExp per Critico «in prova significativa», senza un criterio automatico.

## 6. Decisioni prese il 29/11/2026

| Tema | Decisione | Documento |
|---|---|---|
| Spareggio a MdS pari | Prevale il Target più alto (D1) | `reports/ERRATA.md` E1-01/E1-02; default del motore |
| PWR e difficoltà | Revisione PWR-2 con nuovo IPC; Definizioni GDR mantenute | `reports/PWR_REVISIONE.md`. L'IPC predice l'esito nel 96,5% dei casi contro il 51,7% del PWR |
| Decisioni della Guida nel motore | Profilo motore ufficiale | `docs/PROFILO_MOTORE.md`, `abyssis/profile.py` |
| Correzioni al testo | Errata separata; LB1 in repo identico all'originale | `reports/ERRATA.md` |

## 7. Edizione LB2 (29/11/2026)

Tutte le decisioni aperte sono state poste all'autore e prese: 37 in totale, elencate in `reports/DECISIONI_PRESE.md`. Le ha applicate `tools/edizione/revisione_lb2.py` in 50 operazioni verificate, per 305 modifiche al testo: refusi, errata, record di incantesimi, armi e armature, più il nuovo Capitolo XVI. Il risultato è `docs/3D6_ABYSSIS_LB2_Gioco_completo.pdf`.

Bilanciamento misurato (`reports/BILANCIAMENTO_LB2.md`):
- **Magia offensiva**: 78% / 50% / 59% / 53% del danno marziale per scontro, dalla creazione al vertice. In LB1 era il 31% alla creazione e il 20-21% nel resto della carriera.
- **Ranghi di minaccia**: ogni tipologia resta una sfida dalla creazione al vertice (IPC ×2,9 / ×6,1 / ×10,3).
- **Armi base e Target 8 per le armi semplici**: gruppi casuali di 4 archetipi battono il 55% dei Singoli, contro il 48% di LB1.

## 8. Decisioni ancora aperte (storico)

L'elenco completo è in `reports/DECISIONI.md`, raccolto dalle sezioni «Decisioni per l'autore» di ogni `anomalie.md`. Le più rilevanti per il motore (le prime tre sono state decise, vedi §6):
1. **Spareggio a MdS pari** (I.3.3, VI-01): «R più basso» equivale a «Target più basso». Favorisce il contendente meno abile e rende inutile un +1 alla Difesa quando i Target sono pari (91 casi su 91).
2. **Riferimento Q e scala PWR** fra classi (IX-05, IX-08, IX-10).
3. **Politiche del motore** al posto delle decisioni della Guida: Iniziativa, copertura, prove «se incerte», timer in secondi dentro i round.
4. **Economia**: rivendita dei beni autoprodotti, tabella di negoziazione, mercati per categoria.
5. **Magia**: Occulto Innato con FAT basso senza PM sufficienti (VII-08); opzioni dominate (Impulso > Dardo, Schermo > Manto, Artigli I < pugno).
