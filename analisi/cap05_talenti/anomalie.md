# Capitolo V – Anomalie verificate (LB1)

Le evidenze si riproducono con `python3 -I checks.py`: 19068 asserzioni superate, 0 fallite, 24 avvisi.
Tutti i conteggi dichiarati sono confermati: 265 = 99 + 166, 21 + 18, 56, 42, 12, 12, 5, 3, totale 434, 48, totale 482, 251 linee, 2008 Sub-Talenti.
Sono confermati anche:
- l'unicità degli ID (2490);
- i riferimenti padre e predecessore;
- la monotonia dei requisiti;
- le catene PM e Target (270 catene di costo + 328 di bonus, 0 errori);
- le formule CAP II.1.4, equivalenti alle soglie 34 e 48 di V.5.3.

Non è emerso alcun ERRORE matematico.

## V-01 — Cumulo fra passivi con effetto equivalente non regolato
- **Gravità**: AMBIGUITÀ che blocca l'implementazione deterministica.
- **Posizione**: V.4.2–V.4.5, I.1.5 (Anti-Stacking).
- **Evidenza**: le coppie singolo/ramificato seguenti hanno la stessa funzione e lo stesso valore o la stessa unità:

  | Coppia | Effetto comune |
  |---|---|
  | STR-01 / COR-11 | +10 kg Carico |
  | VIT-01 / COR-31 | +1 PF a ogni recupero ordinario di 4 h |
  | FAT-02 / RIT-31 | +1 PM per recupero orario |
  | EGO-02 / RIT-11 | +1 PS per recupero orario |
  | COG-01 / OSS-21 | +1 Iniziativa |
  | COG-02 / OSS-11 | +1 m Visione utile |
  | TAG-01 (+3) / COR-00 (+1) | Massimo PF |
  | EGO-01 (+2) / RIT-00 (+1) | Massimo PS |

  Solo STR-02 dichiara di sostituire STR-01. I.1.5 dice: "per la stessa funzione si conserva il bonus maggiore". Se lo si applica alla lettera, il secondo acquisto di ogni coppia non dà nulla pur costando 1 T. II.2.6 parla di "somma dei modificatori diretti validi" ma rinvia a sua volta a I.1.5.
- **Correzione**: dichiarare in V.4.1 se passivi di fonte diversa sullo stesso parametro si sommano. In alternativa, rendere esplicite le sostituzioni (come per STR-02) o i prerequisiti esclusivi.

## V-02 — TAL-P-INT-02 con soglia INT 11
- **Gravità**: NOTA.
- **Posizione**: V.4.2: "TAL-P-INT-02 — Lettura tecnica | INT 11".
- **Evidenza**: è l'unico "-02" su 9 con soglia 11; gli altri hanno 13. La soglia è identica nelle versioni precedenti (txtB CAT_01, Merged_01-05), quindi è probabilmente voluta per gli Archetipi, dato che alla creazione i Pilastri sono ≤ 11.
- **Correzione**: confermare la scelta, oppure rinumerarlo per non suggerire lo schema "-02 = 13".

## V-03 — Sovrapposizione delle Percezione Passiva
- **Gravità**: AMBIGUITÀ.
- **Posizione**: V.4.2.
- **Evidenza**: INT-02 ("danni o difformità fisiche visibili su un meccanismo") è un sottoinsieme di OSS-00 ("un dettaglio fisico visibile nel campo di vista"). Entrambi danno +1 Percezione Passiva, e non è definito se nel caso comune si ottenga +1 o +2.
- **Correzione**: regola esplicita di cumulo, oppure ambiti disgiunti.

## V-04 — Nomi delle Sub diversi fra V.7 e IV.3
- **Gravità**: INCOERENZA fra parti (di forma).
- **Posizione**: intestazioni SC di V.7 rispetto a IV.3.
- **Evidenza**: 9 casi.
  - SC-M005-01 Streetfight / Street fight
  - SC-M007-04 Mazze a una mano / Mazze
  - SC-M022-05 Coordinamento di unità / delle unità
  - SC-M024-01 Previsione del comportamento / comportamentale
  - SC-M031-03 Schivata da pericoli ambientali / ambientale
  - SC-M033-02 Intervento elettrotecnico / elettrico
  - SC-M035-04 Mezzi terrestri pesanti / Autoveicoli pesanti
  - SC-M037-03 Trasmissione di / delle informazioni
  - SC-M039-03 Tenuta contro influenze mentali / le influenze

  Inoltre V.2.5 chiama SC-M006-01 "Parata con armi", mentre IV.3 e V.7 la chiamano "Parata con arma o appendice". La linea M-51 è "Caratterizzazione dell'anomalia" in V.3 e V.7 ma "delle anomalie" nel Raccordo di IV.3.
- **Correzione**: uniformare al nome di IV.3. Gli ID coincidono, quindi un motore che usa gli ID non ne è toccato.

## V-05 — Limite delle preparazioni attive diverso fra gruppi di famiglie
- **Gravità**: INCOERENZA fra parti, rilevante per il codice.
- **Posizione**: regole comuni dei gruppi in V.7.
- **Evidenza**:

  | Gruppi | Limite |
  |---|---|
  | M-11–15, M-16–20, M-41–50 | un B **e** un C per personaggio e linea |
  | M-21–25, M-26–30, M-31–35 | un solo B/C per persona e linea |
  | M-36–40 | una preparazione numerica per **utilizzatore** e linea |
  | M-51–53 | un solo C per linea |
- **Correzione**: se la differenza è voluta, dichiararla come parametro del gruppo; altrimenti scegliere una regola unica. Nei dati: `groups[*].notes`.

## V-06 — "Fase (realmente) distinta" non definita
- **Gravità**: LACUNA per videogioco.
- **Posizione**: V.2.6, V.7 e le regole di tutti i gruppi.
- **Evidenza**: la frequenza delle abilità fuori dal combattimento è "una volta per fase distinta". Il termine ricorre in tutte le regole comuni e nei record, ma nel capitolo non ne esiste una definizione operativa: la ricerca di definizioni restituisce 0 risultati.
- **Correzione**: definire la fase, per esempio "intervallo di procedura con propria prova o con proprio tempo nativo", oppure un cooldown in minuti.

## V-07 — Nessuna conversione AP↔tempo
- **Gravità**: LACUNA per videogioco.
- **Posizione**: V.2.4: "Non esiste una conversione universale da AP a secondi"; ripetuto in M-11–15.
- **Evidenza**: le abilità con il solo costo in AP non hanno una durata fuori dal combattimento. Alcune (per esempio in M-27) danno "6 secondi"; molte altre no.
- **Correzione**: un valore di default (per esempio 1 AP = 3 s fuori combattimento) oppure il tempo in ogni record.

## V-08 — Eccezioni allo schema I=A … VIII=C in M-1
- **Gravità**: NOTA.
- **Posizione**: V.7.1.
- **Evidenza**:
  - STAL-M001-02-08 potenzia B e C;
  - STAL-M001-06-05 potenzia B al V (lo schema prevede A);
  - STAL-M001-06-08 potenzia A all'VIII (lo schema prevede C).

  Lo schema è dichiarato per M-11–M-25 e M-36–M-40, non per M-1, quindi non è un errore. Un motore però non può assumere lo schema in generale.
- **Correzione**: nessuna. Il JSON registra `capability` per ogni record.

## V-09 — Predicati di finzione pervasivi
- **Gravità**: LACUNA per videogioco.
- **Posizione**: catalogo V.3 e V.7.
- **Evidenza**: "realmente / effettivo / pertinente / reale / compatibile / praticabile / osservabile / idoneo" compaiono in 462 dei 2008 Sub-Talenti. Ricadute:
  - solo il 39% delle 753 introduzioni di capacità è puramente numerico;
  - 84 introduzioni (e 11 delle 99 abilità principali) hanno come esito un'informazione: "identifica, individua, ricostruisce";
  - le famiglie M-13, M-44, M-45, M-46, M-48 e M-50 non hanno alcuna introduzione puramente deterministica.

  Gli espliciti rinvii alla "Guida" sono quasi nulli: lo stile è deterministico nella forma, ma presuppone un modello del mondo (oggetti, informazioni, testimoni) che il regolamento non definisce.
- **Correzione**: per il motore, definire per ogni famiglia uno schema dati delle "informazioni ottenibili" (fatti con etichette di accessibilità) e dei predicati (`is_accessible`, `is_observable`).

## V-10 — Passi di Grado personaggio non uniformi nella matrice dei Lanci
- **Gravità**: NOTA.
- **Posizione**: V.5.3.
- **Evidenza**: I, V, IX, XIII, XVII, XXI, poi XXVI e XXXI: i passi sono 4,4,4,4,4,5,5.
- **Correzione**: confermare la scelta (va controllata contro il Cap. III).

## V-11 — Regola senza oggetto sull'aumento biologico
- **Gravità**: NOTA.
- **Posizione**: V.1.3: "Un Talento non può utilizzare il proprio aumento biologico…".
- **Evidenza**: nessuna voce del Capitolo V dà un bonus a un Pilastro (0 occorrenze di "+N Pilastro"). La regola serve forse per altri capitoli o per contenuti futuri.
- **Correzione**: mantenerla come regola generale e indicare a quali fonti si applica.

## V-12 — Limite derivato di 3 linee locali per Macro non dichiarato
- **Gravità**: NOTA (vincolo implicito).
- **Posizione**: V.6.1 (serve almeno 1 S nella Sub) insieme a IV (massimo 3 Sub con S per Macro).
- **Evidenza**: si possono avere Sub-Talenti in al massimo 3 linee per Macro. Per esempio M-23 ha 13 linee, di cui ne restano utilizzabili 3. Il limite non è scritto in V.
- **Correzione**: dichiararlo in V.6.1 per chiarezza, e controllarlo nel motore di acquisto.

## V-13 — "Concede Parata" contro "una scelta registrata"
- **Gravità**: AMBIGUITÀ minore.
- **Posizione**: V.3 TAL-A-M006-01 ("Concede Parata") e V.2.5 ("una scelta registrata fra SC-M006-01 … e SC-M006-02 …").
- **Evidenza**: il record del catalogo nomina una "Parata" generica.
- **Correzione**: scrivere nel record V.3 la scelta fra 01 e 02, come in V.2.5.

## Decisioni per l'autore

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
