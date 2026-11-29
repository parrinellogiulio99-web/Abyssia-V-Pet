# Simulazioni Monte Carlo: PG prefabbricati contro il Bestiario

Generato da `tools/simula_bestiario.py`. Modello e limiti nel docstring dello script: niente incantesimi, Talenti attivi, facoltà NAT, seconde fasi, movimento e copertura. Misura la sola economia AP/danno del Cap. VI.

Archetipi con un'arma nel kit iniziale: 6/25 (BO-01, BO-02, BO-11, BO-13, BO-14, BO-25); gli altri combattono a mani nude (REF-NU, 2 danni) perché la loro offesa è magica o assente.

## Scenario: gruppo casuale

400 scontri per tipologia, seed 2026; gruppi di 4 PG estratti a caso fra i 25 BO, al momento della creazione.

### Sintesi

- Correlazione di rango (Spearman) fra PWR pubblicato e difficoltà osservata (1 − P(vittoria PG) + PG a terra/4): **ρ = 0.79** su 80 tipologie.

| Classe | Tipologie | PWR mediano | P(vittoria PG) mediana | PG a terra (media) | Round medi |
|---|---|---|---|---|---|
| Singolo | 40 | 394 | 31% | 2.30 | 3.5 |
| Gruppo | 20 | 1473 | 2% | 3.14 | 4.3 |
| Mini Boss | 10 | 590 | 0% | 3.99 | 2.3 |
| Boss | 10 | 709 | 0% | 4.00 | 2.0 |

- ρ entro la classe Singolo: 0.96

- ρ entro la classe Gruppo: 0.95

- ρ entro la classe Mini Boss: 0.67

- ρ entro la classe Boss: nan

- Coppie con PWR almeno doppio ma vittoria PG più probabile di ≥50 punti: **0**.


### Dettaglio per tipologia

| ID | Nome | Classe | Membri | PWR | P(vittoria PG) | PG a terra | PG morti | Round |
|---|---|---|---|---|---|---|---|---|
| OST-B01 | Re del contenitore vuoto | Boss | 1 | 568 | 0% | 4.00 | 0.01 | 2.2 |
| OST-B03 | Occhio del percorso chiuso | Boss | 1 | 633.5 | 0% | 4.00 | 0.00 | 2.1 |
| OST-B04 | Matrice delle cicatrici | Boss | 1 | 650 | 0% | 4.00 | 0.01 | 2.3 |
| OST-B02 | Archivista delle bocche | Boss | 1 | 658 | 0% | 4.00 | 0.06 | 2.5 |
| OST-B05 | Porta che cammina | Boss | 1 | 695 | 0% | 4.00 | 0.00 | 2.0 |
| OST-B06 | Giudice delle voci ricopiate | Boss | 1 | 722.5 | 0% | 4.00 | 0.00 | 2.1 |
| OST-B07 | Cacciatore del passo finale | Boss | 1 | 733 | 0% | 4.00 | 0.00 | 2.0 |
| OST-B08 | Direttore delle giunture | Boss | 1 | 754.5 | 0% | 4.00 | 0.00 | 2.0 |
| OST-B09 | Custode del nono eco | Boss | 1 | 973 | 0% | 4.00 | 0.00 | 2.0 |
| OST-B10 | Concordato dei tre corpi | Boss | 3 | 1883.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G01 | Staffetta dei bisbigli | Gruppo | 2 | 53.5 | 100% | 0.00 | 0.00 | 3.9 |
| OST-G02 | Branco del calpestio | Gruppo | 3 | 198 | 100% | 0.15 | 0.12 | 6.7 |
| OST-G03 | Corte dei volti cancellati | Gruppo | 3 | 378 | 96% | 0.63 | 0.52 | 7.5 |
| OST-G04 | Trituratori di strada | Gruppo | 4 | 477.5 | 70% | 1.98 | 1.35 | 9.2 |
| OST-G05 | Pattuglia degli aghi bianchi | Gruppo | 3 | 678 | 61% | 2.26 | 1.61 | 11.2 |
| OST-G06 | Processione dei registri | Gruppo | 4 | 833.5 | 55% | 2.58 | 1.81 | 10.5 |
| OST-G07 | Maglia delle cerniere | Gruppo | 4 | 1177.5 | 19% | 3.61 | 1.69 | 6.4 |
| OST-G09 | Cerchio dei custodi muti | Gruppo | 4 | 1335.5 | 4% | 3.93 | 1.01 | 4.4 |
| OST-G10 | Tessitori dell’eco | Gruppo | 4 | 1348.5 | 9% | 3.81 | 1.32 | 5.1 |
| OST-G08 | Cantiere delle ossa | Gruppo | 5 | 1471 | 4% | 3.94 | 1.03 | 4.3 |
| OST-G12 | Nido delle cicatrici | Gruppo | 4 | 1474.5 | 2% | 3.98 | 0.75 | 3.9 |
| OST-G11 | Squadra delle scaglie | Gruppo | 5 | 1824.5 | 0% | 4.00 | 0.12 | 2.6 |
| OST-G13 | Fronte dei sigilli mobili | Gruppo | 5 | 2019.5 | 0% | 4.00 | 0.00 | 1.9 |
| OST-G14 | Collettivo degli interlocutori | Gruppo | 5 | 2041.5 | 0% | 4.00 | 0.00 | 1.8 |
| OST-G16 | Guardia del piano muto | Gruppo | 5 | 2364.5 | 0% | 4.00 | 0.00 | 1.1 |
| OST-G18 | Conclave della falsa quiete | Gruppo | 5 | 2579.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G15 | Marea delle giunture | Gruppo | 6 | 2611.5 | 0% | 4.00 | 0.00 | 1.2 |
| OST-G17 | Costellazione di mirini | Gruppo | 6 | 2815.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G19 | Officina della carne chiusa | Gruppo | 6 | 3315.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G20 | Presidio delle sei soglie | Gruppo | 6 | 3668.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-MB01 | Custode del reliquiario | Mini Boss | 1 | 469 | 3% | 3.95 | 0.48 | 3.8 |
| OST-MB02 | Tiratore delle coordinate | Mini Boss | 1 | 493 | 0% | 4.00 | 0.01 | 2.3 |
| OST-MB03 | Chirurgo delle giunture | Mini Boss | 1 | 526 | 0% | 3.99 | 0.16 | 2.8 |
| OST-MB04 | Interprete del divieto | Mini Boss | 1 | 537.5 | 0% | 3.99 | 0.42 | 3.3 |
| OST-MB05 | Demolitore della volta | Mini Boss | 1 | 583 | 0% | 4.00 | 0.00 | 2.0 |
| OST-MB06 | Nodo delle interferenze | Mini Boss | 1 | 597.5 | 0% | 4.00 | 0.01 | 2.3 |
| OST-MB07 | Inseguitore del falso volto | Mini Boss | 1 | 655 | 0% | 4.00 | 0.00 | 2.0 |
| OST-MB08 | Araldo del silenzio | Mini Boss | 1 | 677.5 | 0% | 4.00 | 0.00 | 2.0 |
| OST-MB09 | Triade del contrassegno | Mini Boss | 3 | 1703.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-MB10 | Nido dei quattro custodi | Mini Boss | 4 | 2455.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-S02 | Raschiatore di soglia | Singolo | 1 | 4 | 100% | 0.00 | 0.00 | 2.3 |
| OST-S01 | Sussurratore di polvere | Singolo | 1 | 6 | 100% | 0.00 | 0.00 | 1.7 |
| OST-S04 | Filo di carne | Singolo | 1 | 27 | 100% | 0.00 | 0.00 | 1.8 |
| OST-S03 | Occhio nella cenere | Singolo | 1 | 33.5 | 100% | 0.00 | 0.00 | 1.7 |
| OST-S05 | Portatore del nome | Singolo | 1 | 46.5 | 100% | 0.00 | 0.00 | 1.7 |
| OST-S07 | Falena del vetro | Singolo | 1 | 97.5 | 100% | 0.06 | 0.03 | 2.5 |
| OST-S06 | Segugio di gesso | Singolo | 1 | 98.5 | 100% | 0.02 | 0.01 | 2.7 |
| OST-S08 | Custode cieco | Singolo | 1 | 104.5 | 100% | 0.10 | 0.07 | 5.7 |
| OST-S10 | Nodulo pulsante | Singolo | 1 | 131 | 100% | 0.00 | 0.00 | 2.4 |
| OST-S09 | Pelle rubata | Singolo | 1 | 144.5 | 100% | 0.00 | 0.00 | 1.8 |
| OST-S12 | Sartore muto | Singolo | 1 | 229.5 | 100% | 0.03 | 0.01 | 3.0 |
| OST-S15 | Maschera della sosta | Singolo | 1 | 240 | 100% | 0.04 | 0.01 | 3.1 |
| OST-S13 | Sentinella cava | Singolo | 1 | 283 | 80% | 1.36 | 0.71 | 5.7 |
| OST-S14 | Giuntura errante | Singolo | 1 | 291.5 | 100% | 0.12 | 0.06 | 3.5 |
| OST-S11 | Artiglio di ruggine | Singolo | 1 | 299 | 69% | 1.95 | 1.14 | 7.6 |
| OST-S18 | Ventre di nebbia | Singolo | 1 | 351.5 | 94% | 0.74 | 0.38 | 5.0 |
| OST-S20 | Campanaro spento | Singolo | 1 | 357.5 | 69% | 1.95 | 1.08 | 7.1 |
| OST-S16 | Mastino delle pareti | Singolo | 1 | 362 | 52% | 2.63 | 1.56 | 8.1 |
| OST-S17 | Lancia di sale | Singolo | 1 | 363 | 30% | 3.21 | 0.96 | 4.7 |
| OST-S19 | Gemello incompleto | Singolo | 1 | 364 | 66% | 2.17 | 0.85 | 5.1 |
| OST-S23 | Sutura ambulante | Singolo | 1 | 423 | 32% | 3.27 | 1.43 | 5.6 |
| OST-S22 | Spargitore di schegge | Singolo | 1 | 427 | 13% | 3.77 | 0.83 | 3.9 |
| OST-S25 | Camminatore di interstizi | Singolo | 1 | 439 | 10% | 3.82 | 0.69 | 3.7 |
| OST-S21 | Portatore di lastre | Singolo | 1 | 451 | 24% | 3.41 | 1.82 | 7.3 |
| OST-S24 | Custode delle chiavi | Singolo | 1 | 452 | 26% | 3.41 | 1.44 | 5.5 |
| OST-S27 | Araldo minerale | Singolo | 1 | 500.5 | 0% | 4.00 | 0.02 | 2.6 |
| OST-S29 | Cartilagine di confine | Singolo | 1 | 508 | 0% | 4.00 | 0.04 | 2.6 |
| OST-S28 | Veicolatore di voci | Singolo | 1 | 525.5 | 4% | 3.95 | 0.38 | 3.3 |
| OST-S26 | Frantumatore di nicchie | Singolo | 1 | 528 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S30 | Indice incarnato | Singolo | 1 | 530 | 4% | 3.94 | 0.45 | 3.3 |
| OST-S33 | Lettore del battito | Singolo | 1 | 585.5 | 0% | 4.00 | 0.08 | 2.8 |
| OST-S32 | Cacciatore di riflessi | Singolo | 1 | 591 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S35 | Madre delle cicatrici | Singolo | 1 | 593 | 0% | 4.00 | 0.01 | 2.3 |
| OST-S34 | Sparatore di osso | Singolo | 1 | 594 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S31 | Custode della pressione | Singolo | 1 | 610 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S37 | Lanciatore del crepuscolo | Singolo | 1 | 655.5 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S39 | Colonna vivente | Singolo | 1 | 665 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S40 | Messaggero della carne | Singolo | 1 | 668 | 0% | 4.00 | 0.00 | 2.1 |
| OST-S36 | Mastodonte del varco | Singolo | 1 | 677 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S38 | Testimone senza volto | Singolo | 1 | 682 | 0% | 4.00 | 0.00 | 2.1 |

## Scenario: gruppo di combattenti

400 scontri per tipologia, seed 2026; gruppi di 4 PG estratti a caso fra i 6 BO armati, al momento della creazione.

### Sintesi

- Correlazione di rango (Spearman) fra PWR pubblicato e difficoltà osservata (1 − P(vittoria PG) + PG a terra/4): **ρ = 0.79** su 80 tipologie.

| Classe | Tipologie | PWR mediano | P(vittoria PG) mediana | PG a terra (media) | Round medi |
|---|---|---|---|---|---|
| Singolo | 40 | 394 | 91% | 1.81 | 2.2 |
| Gruppo | 20 | 1473 | 14% | 2.61 | 3.2 |
| Mini Boss | 10 | 590 | 0% | 3.96 | 2.6 |
| Boss | 10 | 709 | 0% | 4.00 | 2.3 |

- ρ entro la classe Singolo: 0.97

- ρ entro la classe Gruppo: 0.96

- ρ entro la classe Mini Boss: 0.66

- ρ entro la classe Boss: nan

- Coppie con PWR almeno doppio ma vittoria PG più probabile di ≥50 punti: **12**.

  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-MB01 (Mini Boss, PWR 469, vittoria PG 12%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-MB02 (Mini Boss, PWR 493, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-S27 (Singolo, PWR 500.5, vittoria PG 1%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-S29 (Singolo, PWR 508, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-S28 (Singolo, PWR 525.5, vittoria PG 15%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-MB03 (Mini Boss, PWR 526, vittoria PG 1%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-S26 (Singolo, PWR 528, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-S30 (Singolo, PWR 530, vittoria PG 15%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-MB04 (Mini Boss, PWR 537.5, vittoria PG 2%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-B01 (Boss, PWR 568, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-MB05 (Mini Boss, PWR 583, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 78%) è più facile di OST-S33 (Singolo, PWR 585.5, vittoria PG 0%)

### Dettaglio per tipologia

| ID | Nome | Classe | Membri | PWR | P(vittoria PG) | PG a terra | PG morti | Round |
|---|---|---|---|---|---|---|---|---|
| OST-B01 | Re del contenitore vuoto | Boss | 1 | 568 | 0% | 4.00 | 0.02 | 2.7 |
| OST-B03 | Occhio del percorso chiuso | Boss | 1 | 633.5 | 0% | 4.00 | 0.00 | 2.5 |
| OST-B04 | Matrice delle cicatrici | Boss | 1 | 650 | 0% | 4.00 | 0.07 | 2.9 |
| OST-B02 | Archivista delle bocche | Boss | 1 | 658 | 0% | 4.00 | 0.15 | 3.0 |
| OST-B05 | Porta che cammina | Boss | 1 | 695 | 0% | 4.00 | 0.00 | 2.2 |
| OST-B06 | Giudice delle voci ricopiate | Boss | 1 | 722.5 | 0% | 4.00 | 0.01 | 2.4 |
| OST-B07 | Cacciatore del passo finale | Boss | 1 | 733 | 0% | 4.00 | 0.00 | 2.2 |
| OST-B08 | Direttore delle giunture | Boss | 1 | 754.5 | 0% | 4.00 | 0.00 | 2.3 |
| OST-B09 | Custode del nono eco | Boss | 1 | 973 | 0% | 4.00 | 0.00 | 2.2 |
| OST-B10 | Concordato dei tre corpi | Boss | 3 | 1883.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G01 | Staffetta dei bisbigli | Gruppo | 2 | 53.5 | 100% | 0.00 | 0.00 | 1.4 |
| OST-G02 | Branco del calpestio | Gruppo | 3 | 198 | 100% | 0.00 | 0.00 | 2.1 |
| OST-G03 | Corte dei volti cancellati | Gruppo | 3 | 378 | 100% | 0.01 | 0.00 | 2.2 |
| OST-G04 | Trituratori di strada | Gruppo | 4 | 477.5 | 100% | 0.19 | 0.03 | 3.1 |
| OST-G05 | Pattuglia degli aghi bianchi | Gruppo | 3 | 678 | 100% | 0.12 | 0.06 | 3.4 |
| OST-G06 | Processione dei registri | Gruppo | 4 | 833.5 | 100% | 0.32 | 0.20 | 4.3 |
| OST-G07 | Maglia delle cerniere | Gruppo | 4 | 1177.5 | 78% | 1.87 | 1.31 | 7.2 |
| OST-G09 | Cerchio dei custodi muti | Gruppo | 4 | 1335.5 | 25% | 3.39 | 1.70 | 6.3 |
| OST-G10 | Tessitori dell’eco | Gruppo | 4 | 1348.5 | 43% | 2.90 | 1.67 | 7.0 |
| OST-G08 | Cantiere delle ossa | Gruppo | 5 | 1471 | 20% | 3.53 | 2.06 | 6.8 |
| OST-G12 | Nido delle cicatrici | Gruppo | 4 | 1474.5 | 8% | 3.85 | 1.38 | 5.2 |
| OST-G11 | Squadra delle scaglie | Gruppo | 5 | 1824.5 | 0% | 3.99 | 0.27 | 3.1 |
| OST-G13 | Fronte dei sigilli mobili | Gruppo | 5 | 2019.5 | 0% | 4.00 | 0.02 | 2.2 |
| OST-G14 | Collettivo degli interlocutori | Gruppo | 5 | 2041.5 | 0% | 4.00 | 0.00 | 2.2 |
| OST-G16 | Guardia del piano muto | Gruppo | 5 | 2364.5 | 0% | 4.00 | 0.00 | 1.3 |
| OST-G18 | Conclave della falsa quiete | Gruppo | 5 | 2579.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G15 | Marea delle giunture | Gruppo | 6 | 2611.5 | 0% | 4.00 | 0.00 | 1.7 |
| OST-G17 | Costellazione di mirini | Gruppo | 6 | 2815.5 | 0% | 4.00 | 0.00 | 1.1 |
| OST-G19 | Officina della carne chiusa | Gruppo | 6 | 3315.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G20 | Presidio delle sei soglie | Gruppo | 6 | 3668.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-MB01 | Custode del reliquiario | Mini Boss | 1 | 469 | 12% | 3.72 | 0.93 | 4.2 |
| OST-MB02 | Tiratore delle coordinate | Mini Boss | 1 | 493 | 0% | 4.00 | 0.05 | 2.8 |
| OST-MB03 | Chirurgo delle giunture | Mini Boss | 1 | 526 | 1% | 3.97 | 0.42 | 3.4 |
| OST-MB04 | Interprete del divieto | Mini Boss | 1 | 537.5 | 2% | 3.96 | 0.79 | 4.0 |
| OST-MB05 | Demolitore della volta | Mini Boss | 1 | 583 | 0% | 4.00 | 0.00 | 2.2 |
| OST-MB06 | Nodo delle interferenze | Mini Boss | 1 | 597.5 | 0% | 4.00 | 0.06 | 2.8 |
| OST-MB07 | Inseguitore del falso volto | Mini Boss | 1 | 655 | 0% | 4.00 | 0.00 | 2.3 |
| OST-MB08 | Araldo del silenzio | Mini Boss | 1 | 677.5 | 0% | 4.00 | 0.00 | 2.3 |
| OST-MB09 | Triade del contrassegno | Mini Boss | 3 | 1703.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-MB10 | Nido dei quattro custodi | Mini Boss | 4 | 2455.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-S02 | Raschiatore di soglia | Singolo | 1 | 4 | 100% | 0.00 | 0.00 | 1.1 |
| OST-S01 | Sussurratore di polvere | Singolo | 1 | 6 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S04 | Filo di carne | Singolo | 1 | 27 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S03 | Occhio nella cenere | Singolo | 1 | 33.5 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S05 | Portatore del nome | Singolo | 1 | 46.5 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S07 | Falena del vetro | Singolo | 1 | 97.5 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S06 | Segugio di gesso | Singolo | 1 | 98.5 | 100% | 0.00 | 0.00 | 1.1 |
| OST-S08 | Custode cieco | Singolo | 1 | 104.5 | 100% | 0.00 | 0.00 | 1.5 |
| OST-S10 | Nodulo pulsante | Singolo | 1 | 131 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S09 | Pelle rubata | Singolo | 1 | 144.5 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S12 | Sartore muto | Singolo | 1 | 229.5 | 100% | 0.00 | 0.00 | 1.2 |
| OST-S15 | Maschera della sosta | Singolo | 1 | 240 | 100% | 0.00 | 0.00 | 1.2 |
| OST-S13 | Sentinella cava | Singolo | 1 | 283 | 100% | 0.01 | 0.00 | 1.6 |
| OST-S14 | Giuntura errante | Singolo | 1 | 291.5 | 100% | 0.00 | 0.00 | 1.3 |
| OST-S11 | Artiglio di ruggine | Singolo | 1 | 299 | 100% | 0.05 | 0.00 | 2.1 |
| OST-S18 | Ventre di nebbia | Singolo | 1 | 351.5 | 100% | 0.02 | 0.00 | 1.6 |
| OST-S20 | Campanaro spento | Singolo | 1 | 357.5 | 100% | 0.12 | 0.01 | 2.1 |
| OST-S16 | Mastino delle pareti | Singolo | 1 | 362 | 100% | 0.21 | 0.02 | 2.7 |
| OST-S17 | Lancia di sale | Singolo | 1 | 363 | 90% | 1.19 | 0.28 | 2.6 |
| OST-S19 | Gemello incompleto | Singolo | 1 | 364 | 100% | 0.43 | 0.00 | 1.9 |
| OST-S23 | Sutura ambulante | Singolo | 1 | 423 | 92% | 1.36 | 0.35 | 3.1 |
| OST-S22 | Spargitore di schegge | Singolo | 1 | 427 | 38% | 3.10 | 0.96 | 4.0 |
| OST-S25 | Camminatore di interstizi | Singolo | 1 | 439 | 40% | 3.08 | 0.82 | 3.8 |
| OST-S21 | Portatore di lastre | Singolo | 1 | 451 | 78% | 1.69 | 0.78 | 4.9 |
| OST-S24 | Custode delle chiavi | Singolo | 1 | 452 | 84% | 1.63 | 0.54 | 3.5 |
| OST-S27 | Araldo minerale | Singolo | 1 | 500.5 | 1% | 3.98 | 0.15 | 3.1 |
| OST-S29 | Cartilagine di confine | Singolo | 1 | 508 | 0% | 3.99 | 0.23 | 3.2 |
| OST-S28 | Veicolatore di voci | Singolo | 1 | 525.5 | 15% | 3.65 | 0.68 | 3.7 |
| OST-S26 | Frantumatore di nicchie | Singolo | 1 | 528 | 0% | 4.00 | 0.02 | 2.7 |
| OST-S30 | Indice incarnato | Singolo | 1 | 530 | 15% | 3.69 | 0.85 | 3.9 |
| OST-S33 | Lettore del battito | Singolo | 1 | 585.5 | 0% | 4.00 | 0.35 | 3.3 |
| OST-S32 | Cacciatore di riflessi | Singolo | 1 | 591 | 0% | 4.00 | 0.01 | 2.6 |
| OST-S35 | Madre delle cicatrici | Singolo | 1 | 593 | 0% | 4.00 | 0.11 | 2.9 |
| OST-S34 | Sparatore di osso | Singolo | 1 | 594 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S31 | Custode della pressione | Singolo | 1 | 610 | 0% | 4.00 | 0.00 | 2.3 |
| OST-S37 | Lanciatore del crepuscolo | Singolo | 1 | 655.5 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S39 | Colonna vivente | Singolo | 1 | 665 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S40 | Messaggero della carne | Singolo | 1 | 668 | 0% | 4.00 | 0.00 | 2.3 |
| OST-S36 | Mastodonte del varco | Singolo | 1 | 677 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S38 | Testimone senza volto | Singolo | 1 | 682 | 0% | 4.00 | 0.00 | 2.3 |
