# Simulazioni Monte Carlo: PG prefabbricati contro il Bestiario

Generato da `tools/simula_bestiario.py`. Modello e limiti nel docstring dello script: niente incantesimi, Talenti attivi, facoltà NAT, seconde fasi, movimento e copertura. Misura la sola economia AP/danno del Cap. VI.

Archetipi con un'arma nel kit iniziale: 6/25 (BO-01, BO-02, BO-11, BO-13, BO-14, BO-25); gli altri combattono a mani nude (REF-NU, 2 danni) perché la loro offesa è magica o assente.

## Scenario: gruppo casuale

400 scontri per tipologia, seed 2026; gruppi di 4 PG estratti a caso fra i 25 BO, al momento della creazione.

### Sintesi

- Correlazione di rango (Spearman) fra PWR pubblicato e difficoltà osservata (1 − P(vittoria PG) + PG a terra/4): **ρ = 0.78** su 80 tipologie.

| Classe | Tipologie | PWR mediano | P(vittoria PG) mediana | PG a terra (media) | Round medi |
|---|---|---|---|---|---|
| Singolo | 40 | 394 | 31% | 2.31 | 3.5 |
| Gruppo | 20 | 1473 | 2% | 3.15 | 4.3 |
| Mini Boss | 10 | 590 | 0% | 3.99 | 2.3 |
| Boss | 10 | 709 | 0% | 4.00 | 2.0 |

- ρ entro la classe Singolo: 0.96

- ρ entro la classe Gruppo: 0.95

- ρ entro la classe Mini Boss: 0.66

- ρ entro la classe Boss: nan

- Coppie con PWR almeno doppio ma vittoria PG più probabile di ≥50 punti: **0**.


### Dettaglio per tipologia

| ID | Nome | Classe | Membri | PWR | P(vittoria PG) | PG a terra | PG morti | Round |
|---|---|---|---|---|---|---|---|---|
| OST-B01 | Re del contenitore vuoto | Boss | 1 | 568 | 0% | 4.00 | 0.00 | 2.2 |
| OST-B03 | Occhio del percorso chiuso | Boss | 1 | 633.5 | 0% | 4.00 | 0.00 | 2.1 |
| OST-B04 | Matrice delle cicatrici | Boss | 1 | 650 | 0% | 4.00 | 0.01 | 2.3 |
| OST-B02 | Archivista delle bocche | Boss | 1 | 658 | 0% | 4.00 | 0.03 | 2.5 |
| OST-B05 | Porta che cammina | Boss | 1 | 695 | 0% | 4.00 | 0.00 | 2.0 |
| OST-B06 | Giudice delle voci ricopiate | Boss | 1 | 722.5 | 0% | 4.00 | 0.00 | 2.1 |
| OST-B07 | Cacciatore del passo finale | Boss | 1 | 733 | 0% | 4.00 | 0.00 | 2.0 |
| OST-B08 | Direttore delle giunture | Boss | 1 | 754.5 | 0% | 4.00 | 0.00 | 2.0 |
| OST-B09 | Custode del nono eco | Boss | 1 | 973 | 0% | 4.00 | 0.00 | 2.0 |
| OST-B10 | Concordato dei tre corpi | Boss | 3 | 1883.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G01 | Staffetta dei bisbigli | Gruppo | 2 | 53.5 | 100% | 0.00 | 0.00 | 3.8 |
| OST-G02 | Branco del calpestio | Gruppo | 3 | 198 | 100% | 0.16 | 0.12 | 6.5 |
| OST-G03 | Corte dei volti cancellati | Gruppo | 3 | 378 | 96% | 0.62 | 0.52 | 7.6 |
| OST-G04 | Trituratori di strada | Gruppo | 4 | 477.5 | 64% | 2.17 | 1.47 | 9.2 |
| OST-G05 | Pattuglia degli aghi bianchi | Gruppo | 3 | 678 | 64% | 2.17 | 1.58 | 10.7 |
| OST-G06 | Processione dei registri | Gruppo | 4 | 833.5 | 54% | 2.61 | 1.87 | 10.7 |
| OST-G07 | Maglia delle cerniere | Gruppo | 4 | 1177.5 | 22% | 3.54 | 1.67 | 6.4 |
| OST-G09 | Cerchio dei custodi muti | Gruppo | 4 | 1335.5 | 7% | 3.89 | 0.99 | 4.4 |
| OST-G10 | Tessitori dell’eco | Gruppo | 4 | 1348.5 | 8% | 3.83 | 1.38 | 5.1 |
| OST-G08 | Cantiere delle ossa | Gruppo | 5 | 1471 | 3% | 3.95 | 1.01 | 4.3 |
| OST-G12 | Nido delle cicatrici | Gruppo | 4 | 1474.5 | 2% | 3.98 | 0.80 | 4.0 |
| OST-G11 | Squadra delle scaglie | Gruppo | 5 | 1824.5 | 0% | 4.00 | 0.08 | 2.6 |
| OST-G13 | Fronte dei sigilli mobili | Gruppo | 5 | 2019.5 | 0% | 4.00 | 0.00 | 1.9 |
| OST-G14 | Collettivo degli interlocutori | Gruppo | 5 | 2041.5 | 0% | 4.00 | 0.00 | 1.8 |
| OST-G16 | Guardia del piano muto | Gruppo | 5 | 2364.5 | 0% | 4.00 | 0.00 | 1.1 |
| OST-G18 | Conclave della falsa quiete | Gruppo | 5 | 2579.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G15 | Marea delle giunture | Gruppo | 6 | 2611.5 | 0% | 4.00 | 0.00 | 1.2 |
| OST-G17 | Costellazione di mirini | Gruppo | 6 | 2815.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G19 | Officina della carne chiusa | Gruppo | 6 | 3315.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G20 | Presidio delle sei soglie | Gruppo | 6 | 3668.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-MB01 | Custode del reliquiario | Mini Boss | 1 | 469 | 3% | 3.94 | 0.51 | 3.8 |
| OST-MB02 | Tiratore delle coordinate | Mini Boss | 1 | 493 | 0% | 4.00 | 0.01 | 2.3 |
| OST-MB03 | Chirurgo delle giunture | Mini Boss | 1 | 526 | 0% | 4.00 | 0.15 | 2.7 |
| OST-MB04 | Interprete del divieto | Mini Boss | 1 | 537.5 | 0% | 3.99 | 0.40 | 3.3 |
| OST-MB05 | Demolitore della volta | Mini Boss | 1 | 583 | 0% | 4.00 | 0.00 | 2.0 |
| OST-MB06 | Nodo delle interferenze | Mini Boss | 1 | 597.5 | 0% | 4.00 | 0.01 | 2.3 |
| OST-MB07 | Inseguitore del falso volto | Mini Boss | 1 | 655 | 0% | 4.00 | 0.00 | 2.0 |
| OST-MB08 | Araldo del silenzio | Mini Boss | 1 | 677.5 | 0% | 4.00 | 0.00 | 2.1 |
| OST-MB09 | Triade del contrassegno | Mini Boss | 3 | 1703.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-MB10 | Nido dei quattro custodi | Mini Boss | 4 | 2455.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-S02 | Raschiatore di soglia | Singolo | 1 | 4 | 100% | 0.00 | 0.00 | 2.3 |
| OST-S01 | Sussurratore di polvere | Singolo | 1 | 6 | 100% | 0.00 | 0.00 | 1.7 |
| OST-S04 | Filo di carne | Singolo | 1 | 27 | 100% | 0.00 | 0.00 | 1.8 |
| OST-S03 | Occhio nella cenere | Singolo | 1 | 33.5 | 100% | 0.00 | 0.00 | 1.7 |
| OST-S05 | Portatore del nome | Singolo | 1 | 46.5 | 100% | 0.00 | 0.00 | 1.7 |
| OST-S07 | Falena del vetro | Singolo | 1 | 97.5 | 100% | 0.06 | 0.03 | 2.5 |
| OST-S06 | Segugio di gesso | Singolo | 1 | 98.5 | 100% | 0.02 | 0.01 | 2.8 |
| OST-S08 | Custode cieco | Singolo | 1 | 104.5 | 100% | 0.11 | 0.07 | 5.9 |
| OST-S10 | Nodulo pulsante | Singolo | 1 | 131 | 100% | 0.00 | 0.00 | 2.4 |
| OST-S09 | Pelle rubata | Singolo | 1 | 144.5 | 100% | 0.00 | 0.00 | 1.8 |
| OST-S12 | Sartore muto | Singolo | 1 | 229.5 | 100% | 0.03 | 0.01 | 2.9 |
| OST-S15 | Maschera della sosta | Singolo | 1 | 240 | 100% | 0.03 | 0.01 | 3.0 |
| OST-S13 | Sentinella cava | Singolo | 1 | 283 | 79% | 1.42 | 0.78 | 6.1 |
| OST-S14 | Giuntura errante | Singolo | 1 | 291.5 | 100% | 0.12 | 0.04 | 3.5 |
| OST-S11 | Artiglio di ruggine | Singolo | 1 | 299 | 67% | 1.97 | 1.16 | 7.7 |
| OST-S18 | Ventre di nebbia | Singolo | 1 | 351.5 | 95% | 0.69 | 0.33 | 4.8 |
| OST-S20 | Campanaro spento | Singolo | 1 | 357.5 | 69% | 1.98 | 1.08 | 7.0 |
| OST-S16 | Mastino delle pareti | Singolo | 1 | 362 | 52% | 2.69 | 1.58 | 8.3 |
| OST-S17 | Lancia di sale | Singolo | 1 | 363 | 32% | 3.21 | 1.01 | 4.8 |
| OST-S19 | Gemello incompleto | Singolo | 1 | 364 | 62% | 2.27 | 0.95 | 5.3 |
| OST-S23 | Sutura ambulante | Singolo | 1 | 423 | 30% | 3.32 | 1.44 | 5.7 |
| OST-S22 | Spargitore di schegge | Singolo | 1 | 427 | 12% | 3.79 | 0.84 | 3.9 |
| OST-S25 | Camminatore di interstizi | Singolo | 1 | 439 | 9% | 3.85 | 0.66 | 3.6 |
| OST-S21 | Portatore di lastre | Singolo | 1 | 451 | 19% | 3.53 | 1.93 | 7.5 |
| OST-S24 | Custode delle chiavi | Singolo | 1 | 452 | 22% | 3.52 | 1.52 | 5.8 |
| OST-S27 | Araldo minerale | Singolo | 1 | 500.5 | 0% | 4.00 | 0.02 | 2.6 |
| OST-S29 | Cartilagine di confine | Singolo | 1 | 508 | 0% | 4.00 | 0.04 | 2.6 |
| OST-S28 | Veicolatore di voci | Singolo | 1 | 525.5 | 5% | 3.94 | 0.39 | 3.2 |
| OST-S26 | Frantumatore di nicchie | Singolo | 1 | 528 | 0% | 4.00 | 0.01 | 2.2 |
| OST-S30 | Indice incarnato | Singolo | 1 | 530 | 5% | 3.93 | 0.38 | 3.2 |
| OST-S33 | Lettore del battito | Singolo | 1 | 585.5 | 0% | 4.00 | 0.08 | 2.7 |
| OST-S32 | Cacciatore di riflessi | Singolo | 1 | 591 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S35 | Madre delle cicatrici | Singolo | 1 | 593 | 0% | 4.00 | 0.01 | 2.3 |
| OST-S34 | Sparatore di osso | Singolo | 1 | 594 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S31 | Custode della pressione | Singolo | 1 | 610 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S37 | Lanciatore del crepuscolo | Singolo | 1 | 655.5 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S39 | Colonna vivente | Singolo | 1 | 665 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S40 | Messaggero della carne | Singolo | 1 | 668 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S36 | Mastodonte del varco | Singolo | 1 | 677 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S38 | Testimone senza volto | Singolo | 1 | 682 | 0% | 4.00 | 0.00 | 2.1 |

## Scenario: gruppo di combattenti

400 scontri per tipologia, seed 2026; gruppi di 4 PG estratti a caso fra i 6 BO armati, al momento della creazione.

### Sintesi

- Correlazione di rango (Spearman) fra PWR pubblicato e difficoltà osservata (1 − P(vittoria PG) + PG a terra/4): **ρ = 0.79** su 80 tipologie.

| Classe | Tipologie | PWR mediano | P(vittoria PG) mediana | PG a terra (media) | Round medi |
|---|---|---|---|---|---|
| Singolo | 40 | 394 | 91% | 1.81 | 2.2 |
| Gruppo | 20 | 1473 | 15% | 2.59 | 3.1 |
| Mini Boss | 10 | 590 | 0% | 3.97 | 2.6 |
| Boss | 10 | 709 | 0% | 4.00 | 2.3 |

- ρ entro la classe Singolo: 0.96

- ρ entro la classe Gruppo: 0.95

- ρ entro la classe Mini Boss: 0.83

- ρ entro la classe Boss: nan

- Coppie con PWR almeno doppio ma vittoria PG più probabile di ≥50 punti: **12**.

  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-MB01 (Mini Boss, PWR 469, vittoria PG 10%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-MB02 (Mini Boss, PWR 493, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-S27 (Singolo, PWR 500.5, vittoria PG 1%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-S29 (Singolo, PWR 508, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-S28 (Singolo, PWR 525.5, vittoria PG 16%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-MB03 (Mini Boss, PWR 526, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-S26 (Singolo, PWR 528, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-S30 (Singolo, PWR 530, vittoria PG 13%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-MB04 (Mini Boss, PWR 537.5, vittoria PG 2%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-B01 (Boss, PWR 568, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-MB05 (Mini Boss, PWR 583, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 82%) è più facile di OST-S33 (Singolo, PWR 585.5, vittoria PG 0%)

### Dettaglio per tipologia

| ID | Nome | Classe | Membri | PWR | P(vittoria PG) | PG a terra | PG morti | Round |
|---|---|---|---|---|---|---|---|---|
| OST-B01 | Re del contenitore vuoto | Boss | 1 | 568 | 0% | 4.00 | 0.02 | 2.6 |
| OST-B03 | Occhio del percorso chiuso | Boss | 1 | 633.5 | 0% | 4.00 | 0.00 | 2.5 |
| OST-B04 | Matrice delle cicatrici | Boss | 1 | 650 | 0% | 4.00 | 0.10 | 2.8 |
| OST-B02 | Archivista delle bocche | Boss | 1 | 658 | 0% | 4.00 | 0.16 | 3.0 |
| OST-B05 | Porta che cammina | Boss | 1 | 695 | 0% | 4.00 | 0.00 | 2.2 |
| OST-B06 | Giudice delle voci ricopiate | Boss | 1 | 722.5 | 0% | 4.00 | 0.00 | 2.3 |
| OST-B07 | Cacciatore del passo finale | Boss | 1 | 733 | 0% | 4.00 | 0.00 | 2.2 |
| OST-B08 | Direttore delle giunture | Boss | 1 | 754.5 | 0% | 4.00 | 0.00 | 2.3 |
| OST-B09 | Custode del nono eco | Boss | 1 | 973 | 0% | 4.00 | 0.00 | 2.2 |
| OST-B10 | Concordato dei tre corpi | Boss | 3 | 1883.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G01 | Staffetta dei bisbigli | Gruppo | 2 | 53.5 | 100% | 0.00 | 0.00 | 1.4 |
| OST-G02 | Branco del calpestio | Gruppo | 3 | 198 | 100% | 0.00 | 0.00 | 2.0 |
| OST-G03 | Corte dei volti cancellati | Gruppo | 3 | 378 | 100% | 0.01 | 0.00 | 2.1 |
| OST-G04 | Trituratori di strada | Gruppo | 4 | 477.5 | 100% | 0.16 | 0.03 | 3.1 |
| OST-G05 | Pattuglia degli aghi bianchi | Gruppo | 3 | 678 | 100% | 0.14 | 0.06 | 3.5 |
| OST-G06 | Processione dei registri | Gruppo | 4 | 833.5 | 100% | 0.28 | 0.16 | 4.1 |
| OST-G07 | Maglia delle cerniere | Gruppo | 4 | 1177.5 | 82% | 1.65 | 1.10 | 6.5 |
| OST-G09 | Cerchio dei custodi muti | Gruppo | 4 | 1335.5 | 24% | 3.47 | 1.76 | 6.1 |
| OST-G10 | Tessitori dell’eco | Gruppo | 4 | 1348.5 | 49% | 2.75 | 1.61 | 6.7 |
| OST-G08 | Cantiere delle ossa | Gruppo | 5 | 1471 | 24% | 3.48 | 1.99 | 6.6 |
| OST-G12 | Nido delle cicatrici | Gruppo | 4 | 1474.5 | 6% | 3.88 | 1.39 | 5.2 |
| OST-G11 | Squadra delle scaglie | Gruppo | 5 | 1824.5 | 0% | 4.00 | 0.24 | 3.1 |
| OST-G13 | Fronte dei sigilli mobili | Gruppo | 5 | 2019.5 | 0% | 4.00 | 0.01 | 2.1 |
| OST-G14 | Collettivo degli interlocutori | Gruppo | 5 | 2041.5 | 0% | 4.00 | 0.00 | 2.1 |
| OST-G16 | Guardia del piano muto | Gruppo | 5 | 2364.5 | 0% | 4.00 | 0.00 | 1.2 |
| OST-G18 | Conclave della falsa quiete | Gruppo | 5 | 2579.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G15 | Marea delle giunture | Gruppo | 6 | 2611.5 | 0% | 4.00 | 0.00 | 1.6 |
| OST-G17 | Costellazione di mirini | Gruppo | 6 | 2815.5 | 0% | 4.00 | 0.00 | 1.1 |
| OST-G19 | Officina della carne chiusa | Gruppo | 6 | 3315.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G20 | Presidio delle sei soglie | Gruppo | 6 | 3668.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-MB01 | Custode del reliquiario | Mini Boss | 1 | 469 | 10% | 3.77 | 0.90 | 4.1 |
| OST-MB02 | Tiratore delle coordinate | Mini Boss | 1 | 493 | 0% | 4.00 | 0.04 | 2.7 |
| OST-MB03 | Chirurgo delle giunture | Mini Boss | 1 | 526 | 0% | 3.99 | 0.40 | 3.3 |
| OST-MB04 | Interprete del divieto | Mini Boss | 1 | 537.5 | 2% | 3.95 | 0.78 | 3.9 |
| OST-MB05 | Demolitore della volta | Mini Boss | 1 | 583 | 0% | 4.00 | 0.00 | 2.3 |
| OST-MB06 | Nodo delle interferenze | Mini Boss | 1 | 597.5 | 0% | 4.00 | 0.04 | 2.8 |
| OST-MB07 | Inseguitore del falso volto | Mini Boss | 1 | 655 | 0% | 4.00 | 0.00 | 2.2 |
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
| OST-S12 | Sartore muto | Singolo | 1 | 229.5 | 100% | 0.00 | 0.00 | 1.1 |
| OST-S15 | Maschera della sosta | Singolo | 1 | 240 | 100% | 0.00 | 0.00 | 1.2 |
| OST-S13 | Sentinella cava | Singolo | 1 | 283 | 100% | 0.02 | 0.00 | 1.6 |
| OST-S14 | Giuntura errante | Singolo | 1 | 291.5 | 100% | 0.00 | 0.00 | 1.3 |
| OST-S11 | Artiglio di ruggine | Singolo | 1 | 299 | 100% | 0.05 | 0.00 | 2.1 |
| OST-S18 | Ventre di nebbia | Singolo | 1 | 351.5 | 100% | 0.03 | 0.00 | 1.6 |
| OST-S20 | Campanaro spento | Singolo | 1 | 357.5 | 100% | 0.11 | 0.01 | 2.0 |
| OST-S16 | Mastino delle pareti | Singolo | 1 | 362 | 100% | 0.22 | 0.04 | 2.6 |
| OST-S17 | Lancia di sale | Singolo | 1 | 363 | 90% | 1.17 | 0.28 | 2.6 |
| OST-S19 | Gemello incompleto | Singolo | 1 | 364 | 100% | 0.43 | 0.01 | 1.9 |
| OST-S23 | Sutura ambulante | Singolo | 1 | 423 | 92% | 1.41 | 0.37 | 3.1 |
| OST-S22 | Spargitore di schegge | Singolo | 1 | 427 | 34% | 3.19 | 1.03 | 4.0 |
| OST-S25 | Camminatore di interstizi | Singolo | 1 | 439 | 41% | 3.02 | 0.81 | 3.7 |
| OST-S21 | Portatore di lastre | Singolo | 1 | 451 | 79% | 1.68 | 0.80 | 4.8 |
| OST-S24 | Custode delle chiavi | Singolo | 1 | 452 | 80% | 1.84 | 0.62 | 3.7 |
| OST-S27 | Araldo minerale | Singolo | 1 | 500.5 | 1% | 3.98 | 0.13 | 3.1 |
| OST-S29 | Cartilagine di confine | Singolo | 1 | 508 | 0% | 4.00 | 0.25 | 3.2 |
| OST-S28 | Veicolatore di voci | Singolo | 1 | 525.5 | 16% | 3.67 | 0.65 | 3.7 |
| OST-S26 | Frantumatore di nicchie | Singolo | 1 | 528 | 0% | 4.00 | 0.01 | 2.6 |
| OST-S30 | Indice incarnato | Singolo | 1 | 530 | 13% | 3.73 | 0.85 | 3.8 |
| OST-S33 | Lettore del battito | Singolo | 1 | 585.5 | 0% | 4.00 | 0.37 | 3.3 |
| OST-S32 | Cacciatore di riflessi | Singolo | 1 | 591 | 0% | 4.00 | 0.01 | 2.6 |
| OST-S35 | Madre delle cicatrici | Singolo | 1 | 593 | 0% | 4.00 | 0.12 | 2.9 |
| OST-S34 | Sparatore di osso | Singolo | 1 | 594 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S31 | Custode della pressione | Singolo | 1 | 610 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S37 | Lanciatore del crepuscolo | Singolo | 1 | 655.5 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S39 | Colonna vivente | Singolo | 1 | 665 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S40 | Messaggero della carne | Singolo | 1 | 668 | 0% | 4.00 | 0.00 | 2.3 |
| OST-S36 | Mastodonte del varco | Singolo | 1 | 677 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S38 | Testimone senza volto | Singolo | 1 | 682 | 0% | 4.00 | 0.00 | 2.2 |
