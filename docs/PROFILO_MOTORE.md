# Profilo motore ufficiale — 3D6 ABYSSIS

**Versione PM-1.1 (29/11/2026).** Dalla revisione LB2 queste procedure sono anche **regole ufficiali al tavolo** (Capitolo XVI, decisione 2). Si applica a videogiochi e ad altre applicazioni automatiche. Al tavolo il manuale LB1, con l'errata E1, resta invariato e le decisioni restano alla Guida.

Ogni volta che LB1 affida una scelta alla Guida, il motore applica il default indicato qui. Tutti i valori sono campi di `abyssis.profile.EngineProfile` e possono essere sovrascritti dal singolo gioco.

Le voci segnate **(proposta)** introducono numeri che il manuale non contiene. Il motore le usa come default, ma vanno confermate dall'autore e tarate con il playtest.

## 1. Prove e combattimento

| Codice | Decisione della Guida in LB1 | Default del motore | Motivo / fonte |
|---|---|---|---|
| PM-00 | — (spareggio a MdS pari) | Prevale il Target più alto; a Target pari si ha stallo (Difensore in Attacco/Difesa) | Errata E1-01, decisione D1 |
| PM-01 | Parità d'Iniziativa (VI.1.2) | COO più alta, poi COG più alta, poi seme casuale fissato una volta all'inizio dello scontro | VI-02. Ordine stabile e riproducibile |
| PM-02 | «Prova solo se incerta» (VI.3.6-3.11, I.1.1) | Fuori dalla scansione tattica si tira solo se il fallimento comporta un pericolo. In scansione si tira se è attivo un modificatore (terreno, Prono, carico, Stordimento…) o se il fallimento comporta un pericolo | VI-03. `profile.must_roll` |
| PM-03 | Fascia di copertura (VI.8.1) | Raycast su punti campione della sagoma. Quota coperta < 25% → COV-000; 25-49% → COV-003 (−1); 50-74% → COV-001 (−2); 75-99% → COV-004 (−3); 100% → COV-002 (tiro indisponibile) | VI-05. `profile.cover_band` |
| PM-04 | Sorpresa e consapevolezza (VI.1.3-1.4) | Un soggetto è sorpreso se all'avvio della scansione non ha percepito la minaccia: Percezione Passiva sotto la difficoltà del segnale (II.4.3) oppure Reattività M-14 non prevalente su una Furtività M-30 attiva | VI-15 |
| PM-05 | Quota offensiva per Mantenere Presa / Svincolamento (VI.2.4) | Nessuno dei due conta come offensiva | VI-04 |
| PM-06 | Timer in secondi dentro i round (VI.8.6, VI.9.4-9.5) | Ogni 6 s di timer scadono alla fine del turno del soggetto interessato | VI-06. Coerente con Emorragia e Paura |
| PM-07 | Penalità multiple sullo stesso Target | Una sola penalità (la peggiore) e un solo bonus (il maggiore) per prova; fa eccezione la somma espressa distanza + copertura | VI-16, XIV.3.1 |
| PM-08 | Correre (VI.3.6) | Al massimo una fase di Corsa per turno | VI-09: senza limite l'acquisto di metri sarebbe inutile |
| PM-09 | Non vivente a 0 PF (VI.11) | Distrutto o inerte immediatamente, senza Instabilità | VI-11 |
| PM-10 | Più mantenimenti con AP insufficienti (VI.2) | Si pagano nell'ordine Nuoto → Arrampicata → Presa; quelli non pagati cessano | VI-12: prima ciò che evita annegamento e caduta |
| PM-11 | Terreno difficile (VI.3.3) | Tag della cella nei dati di mappa | VI-03 |
| PM-12 | Gravità degli incidenti dei mezzi (VI.14) | Dalla velocità d'impatto: ≤ 10 km/h → I; ≤ 40 km/h → II; > 40 km/h → III **(proposta)** | VI-14 |
| PM-13 | Ancoraggio delle durate in turni (Cap. VII) | Le durate «n round» partono dal turno del lanciatore e scadono all'inizio del suo n-esimo turno successivo | VII-12 |
| PM-14 | MdS con Target frazionario (I.7.6) | MdS = floor(T − R) | C-2, IV-03. Coerente con I.1.6 |

## 2. Progressione e campagna

| Codice | Decisione della Guida | Default del motore | Motivo |
|---|---|---|---|
| PM-20 | «Prova lecita e significativa» per i 15 PExp del Critico naturale (III.3.6) | Prova richiesta da una procedura il cui esito modifica lo stato di gioco; al massimo 1 premio per Sub-Competenza per Scena (Scena = ID di scena del motore) | III-08: chiude il farming |
| PM-21 | Ricarica dell'Erudizione «ogni 24 ore» (IV.6.4) | 24 ore di gioco dall'ultimo uso | III-08 |
| PM-22 | Addestramento di 8 h «materialmente praticabile» (III.3.4) | Richiede un luogo o un istruttore con il tag della Macro nei dati di livello | III-08 |
| PM-23 | Blocco del Dossier (XI.3.2, XI.12.13) | Al massimo 2 blocchi per istanza; ogni ripresa aggiunge +1 al contatore C dell'Orologio **(proposta)** | G-02: senza limite lo stallo si annulla |
| PM-24 | Rilevanza di eventi e attività per l'Orologio (XI.6.2-6.8) | Gli eventi rilevanti sono taggati nei dati di scenario; un'attività senza tag obiettivo conta come stallo | G-01 |
| PM-25 | Dossier «ritirato» (XI.3.1) | Nuovo stato terminale «Ritirato», senza +2 D | XI-03 |
| PM-26 | Arretramento magico senza Faglia (XI.5.12) | Ammesso solo se il Dossier ha un ancoraggio registrato | XI-02 |
| PM-27 | Partecipazione effettiva al premio (XI.10.2) | PG presente in almeno metà delle scene del Dossier o nella scena di completamento | G-01 |
| PM-28 | Variazioni di Reputazione (XI.13.2) | Eventi taggati nello scenario con la variazione esplicita; nessuna variazione implicita | G-01 |

## 3. Sopravvivenza

| Codice | Decisione della Guida | Default del motore | Motivo |
|---|---|---|---|
| PM-30 | Intensità di sforzo E0/E1/E2 (X.3.2) | Dal tag dell'attività: riposo, veglia e marcia lenta E0; marcia e lavoro E1; corsa, nuoto, arrampicata, combattimento e trasporto pesante E2; default E1 | G-01. `profile.effort_intensity` |
| PM-31 | Intensità climatica 0-3 (X.5) | Temperatura percepita: 10-25 °C → 0; 0-10 o 25-32 °C → 1; −10-0 o 32-40 °C → 2; oltre → 3 **(proposta)** | G-01. `profile.climate_intensity` |
| PM-32 | Corpi senza fabbisogno idrico (Q = 0, X.2) | Nessun contatore S | X-02 |
| PM-33 | Granularità di cibo e acqua | 0,5 porzioni e 0,05 L | G-05: evita il salto delle formule F e S |
| PM-34 | Sonno volontario (COND-026) | Durata dichiarata, default 8 h; risveglio alla scadenza o per danno | G-03 |
| PM-35 | Stabilizzazione insieme ad ACT-XIV-02 | Nessun secondo costo, come per l'Emorragia | XIV-05 |
| PM-36 | Percezione: «canale libero», «senza percezione» | Linea di vista su griglia (raycast); udito entro 10 m senza barriere solide | G-04 |

## 4. Economia

| Codice | Decisione della Guida | Default del motore | Motivo |
|---|---|---|---|
| PM-40 | Rivendita (VIII.8.2) | floor(P/2); per i beni autoprodotti al massimo materiali + lavoro | VIII-05: chiude il ciclo fabbrica-rivendi. `profile.resale_price` |
| PM-41 | Esito della negoziazione sul prezzo (VIII.8.6) | Critico −20%; Successo −10%; Equal −5%; Fallimento invariato; Fumble: rifiuto per 24 h **(proposta)** | VIII-07. `profile.negotiated_price` |
| PM-42 | Mercati (VIII.8.4) | Cumulativi (un mercato include i livelli inferiori); categorie non assegnate dichiarate nei dati di livello | VIII-06 |
| PM-43 | Scorte di ricerca e recupero (VIII.10.2) | Tabelle di zona nei dati di livello | VIII-08 |

## 5. Talenti e magia

| Codice | Decisione della Guida | Default del motore | Motivo |
|---|---|---|---|
| PM-50 | Cumulo di passivi equivalenti (V.4) | Si sommano: fonti diverse sono funzioni diverse (decisione 20, LB2 XVI.3.6) | V-01 |
| PM-51 | «Fase distinta» (V.2.6) | Evento procedurale con un proprio ID; tra due usi passano almeno 10 minuti di gioco | V-06 |
| PM-52 | Durata fuori combattimento di un costo in AP (V.2.4) | 6 s per ogni ciclo di budget AP necessario a pagarlo | V-07. `profile.out_of_combat_seconds` |
| PM-53 | Predicati di finzione («realmente», «pertinente», «effettivo») | Sono veri se l'entità di gioco porta il tag richiesto dal record | V-09, VII-15 |

## 6. PWR e incontri

| Codice | Decisione della Guida | Default del motore | Motivo |
|---|---|---|---|
| PM-60 | Potenza «pertinente allo scenario» (IX.11.10) | PWR operativo completo, come nel catalogo | IX-14 |
| PM-61 | Scelta delle due Definizioni GDR (IX.10.2) | Le due definizioni sostenute dal PWR più alto delle fonti; a parità, ordine del catalogo IX.10.10 | IX-15 |
| PM-62 | Difficoltà degli incontri | Indice di pressione di combattimento (IPC) e regole di `reports/PWR_REVISIONE.md` | IX-05, IX-08, IX-10 |
