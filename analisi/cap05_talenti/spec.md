# Capitolo V – Talenti e Sub-Talenti: specifica per l'implementazione (LB1)

Fonte: `txtA/3D6_ABYSSIS_Sezione_02_Capitoli_V_VI.txt`, righe 9–10588. Ogni record JSON ha `src_line`, cioè la riga del testo da cui proviene.
I dati si rigenerano con `python3 -I parse.py`; i controlli si lanciano con `python3 -I checks.py`.

## 0. Cataloghi e conteggi (V.6.6, V.7)

| Catalogo | Voci | File / chiave |
|---|---|---|
| Talenti principali (53 linee × I–V) | 265 = 99 abilità + 166 potenziamenti | `talents.json` |
| Passivi ordinari singoli / ramificati | 21 / 18 | `passive_talents.json` |
| Accessi ai Lanci (7 Scuole × I–VIII) | 56 | `magic_access_talents.json:lancio_access` |
| Ibridazioni fra Scuole / fra affinità Elementari | 42 / 12 | `hybridizations`, `elemental_hybridizations` |
| Sottoelementi / passivi specialistici / fonti di H | 12 / 5 / 3 | `subelements`, `specialist_passives`, `mastery_sources` |
| **Totale voci principali** | **434** | |
| Successori L02–L05 della seconda affinità | 48 | `elemental_successors` |
| **Totale con successori** | **482** | |
| Sub-Talenti (251 linee × I–VIII) | 2008 | `sub_talents.json` |

Tutti i conteggi estratti coincidono con quelli dichiarati. Le 251 linee corrispondono una a una alle 251 SC del Cap. IV, e il numero di linee per Macro coincide con il campo "Sub-Competenze: N" di IV.3.
Gli accessi secondari II–V verso una Scuola diversa **riusano** gli ID TAL-LAN e non ne aggiungono di nuovi (V.6.6).

## 1. Valuta di acquisto e verifica (V.1.2–V.1.4)

- La valuta è la **concessione T**: ogni voce, Grado, elemento di ramo o accesso costa **1 T**. Nel Capitolo V non compaiono PExp né marker; come si maturano le T lo stabilisce il Cap. III.
- Le T magiche conservano la destinazione magica. Una T generica finanzia solo un acquisto legale. Le T non assegnate restano registrate (fonte, quantità, vincoli), non si convertono e non si spendono durante una prova.
- **Ordine dei controlli prima di consumare la T**:
  1. disponibilità della concessione e vincoli della fonte;
  2. Possesso e accessi;
  3. parametro e soglia;
  4. predecessori;
  5. condizioni ulteriori.
- Parametri (V.1.3):
  - Talento principale: `operativo = min(permanente, CAP_attuale)`, con CAP = (A+B)/2 **senza arrotondamento**. Esempio: CAP 12,5 soddisfa la soglia 12 ma non la 13.
  - Passivo con un Pilastro: valore biologico attuale.
  - Passivo con più Pilastri: media esatta.
  - Accesso a un Lancio: CAP del profilo di Scuola, Grado del personaggio e predecessore.
  - "Macro ≥ N" significa Possesso e operativo ≥ N. "CAP M-xx ≥ N" verifica invece il CAP.
  - Non soddisfano i requisiti: bonus al Target, Maestrie, modifiche dirette alle risorse e l'aumento biologico prodotto dal Talento stesso.
- Sospensione (V.1.4):
  - Se un requisito d'uso viene meno, il beneficio è sospeso; l'acquisto resta registrato.
  - Un successore non sblocca un predecessore sospeso.
  - Il ripristino riattiva gli usi senza rimborso. Usi consumati, scadenze e risorse non si rinnovano (V.6.7).
  - Se torna un bonus al Massimo, i punti Correnti non tornano.

```
can_buy(pc, item):
  assert pc.T_available(item.source_constraints) >= 1
  assert item.access_ok(pc)                       # Possesso Macro / accesso Sub / profilo
  assert item.param(pc) >= item.threshold          # vedi V.1.3; medie esatte
  assert all(p in pc.purchases for p in item.predecessors)
  assert item.extra_conditions(pc)
  pc.spend_T(1); pc.register(item, source)
```

## 2. Talenti principali (V.2, V.3)

**Progressione (V.2.1).** Al Grado g (1..5) servono: operativo della Macro ≥ 10+g, tutti i Gradi precedenti della linea, 1 T. Le T cumulative sono 1..5. Un operativo alto non salta i Gradi intermedi.

**Struttura (V.2.2).** Il Grado I introduce sempre A. Composizioni verificate:
- 8 linee con la sola A (M-12, 13, 16, 17, 21, 23, 47, 50: sono le linee "esame" di V.2.9);
- 44 linee con A+B;
- 1 linea con A+B+C (M-15).

Le sequenze di tipo osservate sono A,PA,B,PB,PB (32), A,PA,B,PB,PA (10), A,PA,PA,PA,PA (8), A,PA,B,PB,PA/B (2) e A,PA,B,PB,C (1).
Ogni abilità ha un costo PM positivo. Un potenziamento **sostituisce** solo i campi che nomina: un bonus da +1 a +2 diventa +2 in totale, non +3.

**Scheda comune (V.2.8)**:
- PF/PS di attivazione: 0.
- Pagamento: dopo il controllo di legalità, prima dei dadi o dell'effetto.
- Bersaglio e geometria: quelli della procedura.
- Durata: una risoluzione.
- PWR: 5 per Grado.

`A standard` = 1 PM, AP della procedura, +1 Target a una sola prova, durata fino alla risoluzione; fuori dal combattimento usa il tempo ordinario del metodo.

**Uso (V.2.3–V.2.6)**:
- Per ogni esecuzione si dichiara **un solo** Talento o Sub-Talento, salvo autorizzazione espressa.
- Il Talento posseduto come prerequisito non applica i propri effetti.
- Sequenza: dichiarare (capacità, Macro, metodo, Sub, bersagli, variante) → verificare → pagare AP/PM/consumabili → costruire il Target (Anti-Stacking I.1.5) → risolvere → aggiornare il registro.
- "AP della procedura" = si paga il metodo eseguito. "AP complessivi" = sostituisce il costo dei soli passaggi inclusi. "AP aggiuntivi" = si sommano.
- Non c'è debito di AP fra turni (V.6.7). Nessun rimborso per Fallimento, Fumble o interruzione.
- Un ritiro autorizzato non è una nuova attivazione. L'Erudizione non ritira un Fumble.
- **Frequenza**: ogni abilità si usa 1 volta per round; nelle attività estese 1 volta per fase distinta. Contano anche i tentativi falliti. Un limite "A/B" è condiviso. Cambiare scena non azzera i contatori.
- Una preparazione termina se viene consumata, se scade, se perde una condizione o se viene sostituita da una nuova preparazione della stessa abilità.
- Massimo 3 atti offensivi per ciclo AP (Cap. VI).
- Riduzioni di tempo equivalenti: si applica la maggiore. Arrotondamento al minuto per eccesso sul tempo finale della sola fase.
- Verifiche informative (V.2.7): Successo ed Equal danno l'esito. Il Critico non crea dati che non esistono.

**Sblocchi di accesso espressi (V.2.5)**, in `talents.json:unlocks_V_2_5`:
- M001-01: una scelta fra Arrampicarsi, Correre, Saltare, Nuotare;
- M001-03: Arrampicarsi;
- M006-01: una scelta fra SC-M006-01 e -02;
- M015-01: Formulazione di ipotesi.

Un accesso già posseduto non genera una scelta sostitutiva.

**Potenziamenti comuni degli esami (V.2.9)**, solo per le 8 linee elencate (verificato):
- Metodo consolidato: il bonus passa a +2.
- Esame continuato: variante da 2 PM complessivi per 2 prove consecutive della stessa fase, entro 1 ora.
- Esame efficiente: una fase coperta, lunga almeno 10 min, dura l'80% del tempo, arrotondato al minuto per eccesso.
- Metodo completo: il bonus passa a +3; con Esame continuato resta 2 PM e il bonus aggiornato vale su ciascuna delle due prove.

Ogni record di `talents.json` contiene: `id`, `macro`, `grade`, `role` (ability|enhancement), `capabilities`, `name`, `requirements` (macro_operative_min, predecessors), `cost_t`, `effect_text` integrale, `numbers` (grandezze estratte: pm, ap, target, pen, pf, ps, ip, percent, minutes, hours, seconds, meters, kg, compensation_points, new_pm_cost, damage_gross, dice, word_counts, a_standard) e `determinism`.
Per ogni linea sono riportati anche `gdr`, `scope` (ambiti) e `limits` (la riga "Limiti:", vincolante per tutta la linea).

## 3. Passivi ordinari (V.4)

- Costo 1 T, acquistabile una sola volta. Attivazione 0 AP/PM/PF/PS, nessuna prova propria. Il beneficio è attivo finché vale il requisito biologico.
- I bonus ai Massimi seguono II.2.6: `Massimo = min(tetto, max(0, Base + Σ modificatori validi))`. Il Corrente si conserva e non viene ricaricato.
- **PWR**: si conta il contributo dell'effetto secondo il Cap. IX; non c'è la quota fissa di 5.
- **21 singoli**: 9 Pilastri × 2, più COR-00, OSS-00, RIT-00 (non sono radici dei rami). Soglie: 11 per "-01", 13 per "-02", con l'eccezione di INT-02 a 11 (issue V-02). STR-02 sostituisce STR-01.
- **Ramificati**: 3 gruppi × 3 rami × 2 elementi.
  - COR: media (STR+VIT)/2. OSS: media (INT+COG)/2. RIT: media (EGO+CAR+FAT)/3.
  - Soglie: 13 per il primo elemento del ramo, 16 per il secondo, che richiede il primo dello stesso ramo.
  - Gli altri rami non sono predecessori. Il secondo elemento sostituisce il primo.
- **Marcia** (COR-21/22): nella sola equivalenza E1, 1 h di attività = 45 min (oppure 30 min) di Fatica equivalente. Conserva le frazioni.

```
passive_active(pc, p) = (p.kind=='pillar' and pc.bio[p.pillar] >= p.min) or
                        (p.kind=='pillar_mean' and sum(pc.bio[x] for x in p.pillars)/len(p.pillars) >= p.min)
```

## 4. Accessi magici (V.5)

**Nodi delle Scuole (V.5.2):**

| Scuola | A | B | C |
|---|---|---|---|
| SCU-01 | FAT | INT | EGO |
| SCU-02 | EGO | FAT | INT |
| SCU-03 | INT | FAT | VIT |
| SCU-04 | CAR | EGO | FAT |
| SCU-05 | COG | FAT | INT |
| SCU-06 | FAT | CAR | VIT |
| SCU-07 | FAT | COG | COO |

Formule del CAP (II.1.4): `CAP_I..VII = floor((A+B)/2)` e `CAP_VIII = min(18, floor((A+B+C)/3)+2)`.

**Matrice dei Lanci (V.5.3)**, Lancio n = 1..8:

| Lancio n | CAP min | Grado personaggio min | Macro sbloccata |
|---|---|---|---|
| 1 | 11 | I | M-MGK1 |
| 2 | 12 | V | M-MGK2 |
| 3 | 13 | IX | M-MGK3 |
| 4 | 14 | XIII | M-MGK4 |
| 5 | 15 | XVII | M-MGK5 |
| 6 | 16 | XXI | M-MGK6 |
| 7 | 17 | XXVI | M-MGK7 |
| 8 | 18 | XXXI | M-MGK8 |

- Ogni Lancio richiede tutti i precedenti della stessa Scuola.
- Le Architetture I–IV arrivano fino al Lancio V; l'Architettura V fino al Lancio VIII.
- Il Lancio VIII richiede anche di non aver fatto un'ibridazione.
- Equivalenze verificate per forza bruta: VII ⇔ A+B ≥ 34; VIII ⇔ A+B+C ≥ 48.
- La Macro M-MGKn viene sbloccata a permanente 7 **solo se nuova**.

**Ibridazione (V.5.5).** Requisiti:
- Architettura V e Grado ≥ XXI;
- Lancio VI primario legale;
- CAP primario A/B ≥ 16 e CAP secondario A/B ≥ 11;
- nessuna ibridazione precedente e nessun Lancio VIII.

Il predecessore è l'accesso VI primario. Concede il Lancio I secondario (che conta come suo primo predecessore). È una **rinuncia permanente** al Lancio VIII primario: la primaria arriva al massimo a VII, la secondaria a V.
- Accessi secondari II–V: CAP secondario 12–15, Grado XXI, predecessore secondario, 1 T, riusano gli ID TAL-LAN.
- Le 42 ibridazioni coprono tutte le coppie ordinate (primaria ≠ secondaria). Un'ibridazione verso l'Elementare registra una sola affinità.
- Le 12 ibridazioni fra affinità Elementari usano il nodo Elementare.
- I loro successori L02–L05 (M-MGK2..5) richiedono CAP 12–15 e Grado XXI; non esistono successori VI–VIII.

**Sottoelementi (V.5.9).** Requisiti: affinità posseduta, CAP Elementare A/B ≥ 13, Lancio III del profilo. Il predecessore è TAL-LAN-SCU03-03 per la primaria, L03 per la seconda affinità, III secondario per la Scuola secondaria. Danno solo un'autorizzazione: nessun incantesimo gratuito.

**Specialistici (V.5.10):**

| ID | Media biologica | Altri requisiti |
|---|---|---|
| INC | (INT+FAT)/2 ≥ 13 | M-49 CAP ≥ 13, Lancio III |
| SIG | (INT+FAT)/2 ≥ 14 | predecessore INC, CAP M-49 ≥ 14 |
| CUS | (INT+FAT+COG)/3 ≥ 13 | — |
| FAM | (FAT+CAR+VIT)/3 ≥ 13 | Lancio III Animalista e Patto I |
| ALI | (FAT+COG)/2 ≥ 13 | Lancio III Aliena |

**Fonti di H (V.5.11):**

| ID | FAT min | Lancio min | H concesse |
|---|---|---|---|
| FAT-03 | 11 | I | 1 |
| FAT-04 | 14 | III | 2 |
| FAT-05 | 17 | VII | 3 |

Sono cumulative (6 H in totale). Le H senza destinazione restano in attesa. Se il requisito viene meno, le H di quella fonte sono sospese.

## 5. Sub-Talenti (V.6.1, V.7)

**Requisiti per il Grado locale g (1..8)** (`requirements` di ogni record):
- operativo della Macro madre ≥ 10+g;
- S nella **stessa** Sub ≥ 1 per g ≤ 5, ≥ 2 per g ≥ 6;
- Talenti principali I..min(g,5) della madre;
- tutti i Gradi locali precedenti, accesso alla Sub, 1 T, PWR 5.

Una linea completa costa 8 T, cioè 13 T con i 5 principali (PWR 40 / 65). Le sei aperture iniziali non concedono Sub-Talenti.

**Vincolo derivato** (IV + V.6.1): ogni linea richiede almeno 1 S nella sua Sub, e una Macro ammette al massimo 3 Sub con S. Quindi un personaggio può usare **al massimo 3 linee locali per Macro** (issue V-12).

**Schema delle capacità:** I=A, II=A+, III=B, IV=B+, V=A+, VI=C, VII=C+, VIII=C+. È dichiarato per i gruppi M-11–M-25 e M-36–M-40 ed è rispettato in 2005 record su 2008. Le eccezioni sono in M-1 (V-08). La lettera è esplicita in 1587 record; negli altri 421 è dedotta (`capability_source`).
- `capability_def_text` contiene la definizione della capacità: riga "X — …" o "Profilo X — …" della linea, comune della famiglia o del gruppo (`capability_def_scope`).
- Il gruppo che si applica è in `sub_talents.json:groups`: G-M1-M5, M6-M10, M11-M15, M16-M20, M21-M25, M26-M30, M31-M35, M36-M40, M41-M50, M51-M53.

**A comune dei gruppi** (M-11–M-30, M-36–M-50): 1 PM aggiuntivo, AP e tempo della procedura nativa, +1 Target al Grado I, +2 al II, +3 al V (i valori si sostituiscono), una sola prova propria nella Sub.

**Regole comuni di esecuzione (V.7):**
- una capacità per esecuzione; A, B e C sono alternative;
- 1 attivazione per round o per fase;
- un tentativo fallito consuma l'uso;
- un potenziamento sostituisce il valore;
- il Critico applica solo ciò che è scritto;
- nessun rimborso;
- l'Erudizione ritira una propria prova fallita, una volta, accettando anche un esito peggiore, senza ripagare i costi.

**Raccordo con il principale:**
- Il Grado locale I autorizza a usare S, CR ed Erudizione della Sub quando si sceglie il Talento principale (A/B secondo la matrice del gruppo).
- Non permette di sommare il principale e una capacità locale.

**Preparazioni (benefici differiti):**
- Si consumano sulla prima prova idonea, anche se fallisce.
- Il contatore è condiviso fra gli utilizzatori.
- La scadenza decorre dal completamento.
- Il **limite di preparazioni attive cambia da gruppo a gruppo** (V-05); va implementato come parametro del gruppo.

**Catene di costo verificate:** ogni "costa/costo/scende a N PM [anziché M]" fa decrescere il costo e resta > 0, e "anziché M" coincide con il costo precedente (270 catene di costo e 328 di bonus Target, 0 errori). Le catene del bonus Target sono crescenti; il minimo PM per capacità è ≥ 1.

## 6. Registro (V.6.5)

Per ogni acquisto il registro contiene:

| Campo | Contenuto |
|---|---|
| Identità | ID, nome, famiglia, posizione |
| Fonte | T consumata, origine, vincoli |
| Requisiti | — |
| Accessi concessi | — |
| Profilo aggiornato | — |
| Impiego | costi, frequenza, durata, preparazioni, usi consumati |
| Compatibilità | — |
| Stato | disponibile, sospeso o preparato; causa e scadenza |
| Magia | Scuola, affinità, profilo, H, rinunce permanenti |
| Valutazione | PWR, GDR (massimo 2 per record) |

Concessioni, acquisti e benefici operativi restano registrazioni distinte.

## 7. Cosa è deterministico e cosa lasciato alla Guida

- **Deterministico per costruzione**: costi (T, PM, AP), soglie, predecessori, sospensione e ripristino, frequenze, sostituzione dei potenziamenti, matrici magiche, totali, PWR dei Gradi.
- **Rinvii espliciti alla Guida**: quasi assenti (il testo li evita; per esempio "dal record della serratura o dalla Guida").
- **Problema principale per un motore**: i predicati di finzione, cioè "realmente", "effettivo", "pertinente", "reale/i", "compatibile", "praticabile", "osservabile", "idoneo". Compaiono in 462 dei 2008 record di Sub-Talento. Inoltre la "fase realmente distinta" non è definita, e non esiste una conversione AP↔secondi.

## 8. Stima di determinismo (euristica in `parse.py:classify`)

Classi:
- **deterministic**: solo grandezze;
- **conditional**: grandezze più predicati di finzione;
- **informational**: l'esito è un'informazione (identifica, individua, ricostruisce…) e serve un modello dati del mondo;
- **non_quantified**: estensione di ambito senza numeri.

| Insieme | deterministic | conditional | informational | non_quantified |
|---|---|---|---|---|
| Talenti principali (265) | 230 | 21 | 12 | 2 |
| Solo le 99 abilità | 72 | 16 | 11 | — |
| Passivi (39) | 36 | — | 3 | — |
| Sub-Talenti (2008) | 1508 | 400 | 98 | 2 |
| Solo le 753 introduzioni di capacità | 296 (39%) | 373 (50%) | 84 (11%) | — |

I potenziamenti (1255) sono delta quasi tutti numerici (1212 deterministici).
Famiglie con 0 introduzioni pienamente deterministiche: M-13, 44, 45, 46, 48, 50. Le più deterministiche sono M-28, M-8, M-6 (≥ 0,86).
È una stima per regex: il campo `fiction_keywords` di ogni record permette di rifinirla.
