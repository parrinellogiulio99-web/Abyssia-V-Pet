# Simulazioni Monte Carlo: PG prefabbricati contro il Bestiario

Generato da `tools/simula_bestiario.py`. Modello e limiti nel docstring dello script: niente incantesimi, Talenti attivi, facoltà NAT, seconde fasi, movimento e copertura. Misura la sola economia AP/danno del Cap. VI.

Archetipi con un'arma nel kit iniziale: 6/25 (BO-01, BO-02, BO-11, BO-13, BO-14, BO-25); gli altri combattono a mani nude (REF-NU, 2 danni) perché la loro offesa è magica o assente.

## Scenario: gruppo casuale

40 scontri per tipologia, seed 1; gruppi di 4 PG estratti a caso fra i 25 BO, al momento della creazione.

### Sintesi

- Correlazione di rango (Spearman) fra PWR pubblicato e difficoltà osservata (1 − P(vittoria PG) + PG a terra/4): **ρ = 0.77** su 80 tipologie.

| Classe | Tipologie | PWR mediano | P(vittoria PG) mediana | PG a terra (media) | Round medi |
|---|---|---|---|---|---|
| Singolo | 40 | 394 | 31% | 2.32 | 3.5 |
| Gruppo | 20 | 1473 | 1% | 3.18 | 4.3 |
| Mini Boss | 10 | 590 | 0% | 4.00 | 2.3 |
| Boss | 10 | 709 | 0% | 4.00 | 2.1 |

- ρ entro la classe Singolo: 0.95

- ρ entro la classe Gruppo: 0.93

- ρ entro la classe Mini Boss: 0.29

- ρ entro la classe Boss: nan

- Coppie con PWR almeno doppio ma vittoria PG più probabile di ≥50 punti: **0**.


### Dettaglio per tipologia

| ID | Nome | Classe | Membri | PWR | P(vittoria PG) | PG a terra | PG morti | Round |
|---|---|---|---|---|---|---|---|---|
| OST-B01 | Re del contenitore vuoto | Boss | 1 | 568 | 0% | 4.00 | 0.00 | 2.4 |
| OST-B03 | Occhio del percorso chiuso | Boss | 1 | 633.5 | 0% | 4.00 | 0.00 | 2.2 |
| OST-B04 | Matrice delle cicatrici | Boss | 1 | 650 | 0% | 4.00 | 0.03 | 2.2 |
| OST-B02 | Archivista delle bocche | Boss | 1 | 658 | 0% | 4.00 | 0.03 | 2.5 |
| OST-B05 | Porta che cammina | Boss | 1 | 695 | 0% | 4.00 | 0.00 | 2.0 |
| OST-B06 | Giudice delle voci ricopiate | Boss | 1 | 722.5 | 0% | 4.00 | 0.00 | 2.1 |
| OST-B07 | Cacciatore del passo finale | Boss | 1 | 733 | 0% | 4.00 | 0.00 | 2.0 |
| OST-B08 | Direttore delle giunture | Boss | 1 | 754.5 | 0% | 4.00 | 0.00 | 2.0 |
| OST-B09 | Custode del nono eco | Boss | 1 | 973 | 0% | 4.00 | 0.00 | 2.1 |
| OST-B10 | Concordato dei tre corpi | Boss | 3 | 1883.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G01 | Staffetta dei bisbigli | Gruppo | 2 | 53.5 | 100% | 0.00 | 0.00 | 3.4 |
| OST-G02 | Branco del calpestio | Gruppo | 3 | 198 | 100% | 0.20 | 0.20 | 7.3 |
| OST-G03 | Corte dei volti cancellati | Gruppo | 3 | 378 | 95% | 0.82 | 0.70 | 8.6 |
| OST-G04 | Trituratori di strada | Gruppo | 4 | 477.5 | 57% | 2.40 | 1.65 | 9.8 |
| OST-G05 | Pattuglia degli aghi bianchi | Gruppo | 3 | 678 | 62% | 2.20 | 1.40 | 10.5 |
| OST-G06 | Processione dei registri | Gruppo | 4 | 833.5 | 60% | 2.62 | 2.00 | 10.9 |
| OST-G07 | Maglia delle cerniere | Gruppo | 4 | 1177.5 | 22% | 3.52 | 1.65 | 6.3 |
| OST-G09 | Cerchio dei custodi muti | Gruppo | 4 | 1335.5 | 5% | 3.95 | 0.70 | 4.1 |
| OST-G10 | Tessitori dell’eco | Gruppo | 4 | 1348.5 | 5% | 3.92 | 1.25 | 4.8 |
| OST-G08 | Cantiere delle ossa | Gruppo | 5 | 1471 | 2% | 3.95 | 0.72 | 4.0 |
| OST-G12 | Nido delle cicatrici | Gruppo | 4 | 1474.5 | 0% | 4.00 | 0.50 | 3.5 |
| OST-G11 | Squadra delle scaglie | Gruppo | 5 | 1824.5 | 0% | 4.00 | 0.05 | 2.6 |
| OST-G13 | Fronte dei sigilli mobili | Gruppo | 5 | 2019.5 | 0% | 4.00 | 0.00 | 1.8 |
| OST-G14 | Collettivo degli interlocutori | Gruppo | 5 | 2041.5 | 0% | 4.00 | 0.00 | 1.8 |
| OST-G16 | Guardia del piano muto | Gruppo | 5 | 2364.5 | 0% | 4.00 | 0.00 | 1.1 |
| OST-G18 | Conclave della falsa quiete | Gruppo | 5 | 2579.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G15 | Marea delle giunture | Gruppo | 6 | 2611.5 | 0% | 4.00 | 0.00 | 1.1 |
| OST-G17 | Costellazione di mirini | Gruppo | 6 | 2815.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G19 | Officina della carne chiusa | Gruppo | 6 | 3315.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G20 | Presidio delle sei soglie | Gruppo | 6 | 3668.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-MB01 | Custode del reliquiario | Mini Boss | 1 | 469 | 0% | 4.00 | 0.55 | 3.8 |
| OST-MB02 | Tiratore delle coordinate | Mini Boss | 1 | 493 | 0% | 4.00 | 0.00 | 2.4 |
| OST-MB03 | Chirurgo delle giunture | Mini Boss | 1 | 526 | 2% | 3.95 | 0.30 | 2.9 |
| OST-MB04 | Interprete del divieto | Mini Boss | 1 | 537.5 | 0% | 4.00 | 0.45 | 3.4 |
| OST-MB05 | Demolitore della volta | Mini Boss | 1 | 583 | 0% | 4.00 | 0.00 | 2.0 |
| OST-MB06 | Nodo delle interferenze | Mini Boss | 1 | 597.5 | 0% | 4.00 | 0.00 | 2.2 |
| OST-MB07 | Inseguitore del falso volto | Mini Boss | 1 | 655 | 0% | 4.00 | 0.00 | 2.0 |
| OST-MB08 | Araldo del silenzio | Mini Boss | 1 | 677.5 | 0% | 4.00 | 0.00 | 2.1 |
| OST-MB09 | Triade del contrassegno | Mini Boss | 3 | 1703.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-MB10 | Nido dei quattro custodi | Mini Boss | 4 | 2455.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-S02 | Raschiatore di soglia | Singolo | 1 | 4 | 100% | 0.00 | 0.00 | 2.4 |
| OST-S01 | Sussurratore di polvere | Singolo | 1 | 6 | 100% | 0.00 | 0.00 | 2.0 |
| OST-S04 | Filo di carne | Singolo | 1 | 27 | 100% | 0.00 | 0.00 | 1.6 |
| OST-S03 | Occhio nella cenere | Singolo | 1 | 33.5 | 100% | 0.00 | 0.00 | 1.6 |
| OST-S05 | Portatore del nome | Singolo | 1 | 46.5 | 100% | 0.00 | 0.00 | 1.6 |
| OST-S07 | Falena del vetro | Singolo | 1 | 97.5 | 100% | 0.07 | 0.05 | 2.8 |
| OST-S06 | Segugio di gesso | Singolo | 1 | 98.5 | 100% | 0.05 | 0.05 | 2.5 |
| OST-S08 | Custode cieco | Singolo | 1 | 104.5 | 100% | 0.10 | 0.07 | 5.7 |
| OST-S10 | Nodulo pulsante | Singolo | 1 | 131 | 100% | 0.00 | 0.00 | 2.4 |
| OST-S09 | Pelle rubata | Singolo | 1 | 144.5 | 100% | 0.00 | 0.00 | 1.9 |
| OST-S12 | Sartore muto | Singolo | 1 | 229.5 | 100% | 0.03 | 0.00 | 3.0 |
| OST-S15 | Maschera della sosta | Singolo | 1 | 240 | 100% | 0.00 | 0.00 | 3.6 |
| OST-S13 | Sentinella cava | Singolo | 1 | 283 | 90% | 1.05 | 0.47 | 4.7 |
| OST-S14 | Giuntura errante | Singolo | 1 | 291.5 | 100% | 0.12 | 0.03 | 3.8 |
| OST-S11 | Artiglio di ruggine | Singolo | 1 | 299 | 52% | 2.60 | 1.55 | 8.7 |
| OST-S18 | Ventre di nebbia | Singolo | 1 | 351.5 | 98% | 0.60 | 0.25 | 4.6 |
| OST-S20 | Campanaro spento | Singolo | 1 | 357.5 | 72% | 1.85 | 0.95 | 6.4 |
| OST-S16 | Mastino delle pareti | Singolo | 1 | 362 | 48% | 2.70 | 1.70 | 8.2 |
| OST-S17 | Lancia di sale | Singolo | 1 | 363 | 30% | 3.17 | 1.15 | 4.7 |
| OST-S19 | Gemello incompleto | Singolo | 1 | 364 | 65% | 2.35 | 0.97 | 5.5 |
| OST-S23 | Sutura ambulante | Singolo | 1 | 423 | 25% | 3.50 | 1.65 | 6.2 |
| OST-S22 | Spargitore di schegge | Singolo | 1 | 427 | 8% | 3.88 | 0.90 | 3.9 |
| OST-S25 | Camminatore di interstizi | Singolo | 1 | 439 | 10% | 3.85 | 0.57 | 3.5 |
| OST-S21 | Portatore di lastre | Singolo | 1 | 451 | 20% | 3.45 | 1.93 | 7.3 |
| OST-S24 | Custode delle chiavi | Singolo | 1 | 452 | 32% | 3.27 | 1.18 | 5.2 |
| OST-S27 | Araldo minerale | Singolo | 1 | 500.5 | 0% | 4.00 | 0.07 | 2.7 |
| OST-S29 | Cartilagine di confine | Singolo | 1 | 508 | 0% | 4.00 | 0.00 | 2.6 |
| OST-S28 | Veicolatore di voci | Singolo | 1 | 525.5 | 2% | 3.98 | 0.53 | 3.4 |
| OST-S26 | Frantumatore di nicchie | Singolo | 1 | 528 | 0% | 4.00 | 0.00 | 2.1 |
| OST-S30 | Indice incarnato | Singolo | 1 | 530 | 0% | 4.00 | 0.68 | 3.6 |
| OST-S33 | Lettore del battito | Singolo | 1 | 585.5 | 0% | 4.00 | 0.00 | 2.6 |
| OST-S32 | Cacciatore di riflessi | Singolo | 1 | 591 | 0% | 4.00 | 0.00 | 2.1 |
| OST-S35 | Madre delle cicatrici | Singolo | 1 | 593 | 0% | 4.00 | 0.00 | 2.3 |
| OST-S34 | Sparatore di osso | Singolo | 1 | 594 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S31 | Custode della pressione | Singolo | 1 | 610 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S37 | Lanciatore del crepuscolo | Singolo | 1 | 655.5 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S39 | Colonna vivente | Singolo | 1 | 665 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S40 | Messaggero della carne | Singolo | 1 | 668 | 0% | 4.00 | 0.00 | 2.0 |
| OST-S36 | Mastodonte del varco | Singolo | 1 | 677 | 0% | 4.00 | 0.00 | 2.1 |
| OST-S38 | Testimone senza volto | Singolo | 1 | 682 | 0% | 4.00 | 0.00 | 2.1 |

## Scenario: gruppo di combattenti

40 scontri per tipologia, seed 1; gruppi di 4 PG estratti a caso fra i 6 BO armati, al momento della creazione.

### Sintesi

- Correlazione di rango (Spearman) fra PWR pubblicato e difficoltà osservata (1 − P(vittoria PG) + PG a terra/4): **ρ = 0.77** su 80 tipologie.

| Classe | Tipologie | PWR mediano | P(vittoria PG) mediana | PG a terra (media) | Round medi |
|---|---|---|---|---|---|
| Singolo | 40 | 394 | 88% | 1.82 | 2.2 |
| Gruppo | 20 | 1473 | 11% | 2.61 | 3.1 |
| Mini Boss | 10 | 590 | 0% | 3.97 | 2.6 |
| Boss | 10 | 709 | 0% | 4.00 | 2.3 |

- ρ entro la classe Singolo: 0.94

- ρ entro la classe Gruppo: 0.95

- ρ entro la classe Mini Boss: 0.70

- ρ entro la classe Boss: nan

- Coppie con PWR almeno doppio ma vittoria PG più probabile di ≥50 punti: **12**.

  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-MB01 (Mini Boss, PWR 469, vittoria PG 8%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-MB02 (Mini Boss, PWR 493, vittoria PG 2%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-S27 (Singolo, PWR 500.5, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-S29 (Singolo, PWR 508, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-S28 (Singolo, PWR 525.5, vittoria PG 10%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-MB03 (Mini Boss, PWR 526, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-S26 (Singolo, PWR 528, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-S30 (Singolo, PWR 530, vittoria PG 18%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-MB04 (Mini Boss, PWR 537.5, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-B01 (Boss, PWR 568, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-MB05 (Mini Boss, PWR 583, vittoria PG 0%)
  - OST-G07 (Gruppo, PWR 1177.5, vittoria PG 70%) è più facile di OST-S33 (Singolo, PWR 585.5, vittoria PG 0%)

### Dettaglio per tipologia

| ID | Nome | Classe | Membri | PWR | P(vittoria PG) | PG a terra | PG morti | Round |
|---|---|---|---|---|---|---|---|---|
| OST-B01 | Re del contenitore vuoto | Boss | 1 | 568 | 0% | 4.00 | 0.00 | 2.6 |
| OST-B03 | Occhio del percorso chiuso | Boss | 1 | 633.5 | 0% | 4.00 | 0.00 | 2.5 |
| OST-B04 | Matrice delle cicatrici | Boss | 1 | 650 | 0% | 4.00 | 0.07 | 2.7 |
| OST-B02 | Archivista delle bocche | Boss | 1 | 658 | 0% | 4.00 | 0.20 | 3.0 |
| OST-B05 | Porta che cammina | Boss | 1 | 695 | 0% | 4.00 | 0.00 | 2.2 |
| OST-B06 | Giudice delle voci ricopiate | Boss | 1 | 722.5 | 0% | 4.00 | 0.00 | 2.4 |
| OST-B07 | Cacciatore del passo finale | Boss | 1 | 733 | 0% | 4.00 | 0.00 | 2.2 |
| OST-B08 | Direttore delle giunture | Boss | 1 | 754.5 | 0% | 4.00 | 0.00 | 2.3 |
| OST-B09 | Custode del nono eco | Boss | 1 | 973 | 0% | 4.00 | 0.00 | 2.1 |
| OST-B10 | Concordato dei tre corpi | Boss | 3 | 1883.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G01 | Staffetta dei bisbigli | Gruppo | 2 | 53.5 | 100% | 0.00 | 0.00 | 1.4 |
| OST-G02 | Branco del calpestio | Gruppo | 3 | 198 | 100% | 0.00 | 0.00 | 2.0 |
| OST-G03 | Corte dei volti cancellati | Gruppo | 3 | 378 | 100% | 0.00 | 0.00 | 2.0 |
| OST-G04 | Trituratori di strada | Gruppo | 4 | 477.5 | 100% | 0.17 | 0.00 | 2.9 |
| OST-G05 | Pattuglia degli aghi bianchi | Gruppo | 3 | 678 | 100% | 0.07 | 0.05 | 3.4 |
| OST-G06 | Processione dei registri | Gruppo | 4 | 833.5 | 100% | 0.33 | 0.25 | 4.2 |
| OST-G07 | Maglia delle cerniere | Gruppo | 4 | 1177.5 | 70% | 1.98 | 1.38 | 7.1 |
| OST-G09 | Cerchio dei custodi muti | Gruppo | 4 | 1335.5 | 22% | 3.42 | 1.55 | 6.1 |
| OST-G10 | Tessitori dell’eco | Gruppo | 4 | 1348.5 | 45% | 2.73 | 1.48 | 6.2 |
| OST-G08 | Cantiere delle ossa | Gruppo | 5 | 1471 | 15% | 3.65 | 2.08 | 6.7 |
| OST-G12 | Nido delle cicatrici | Gruppo | 4 | 1474.5 | 8% | 3.83 | 1.27 | 5.2 |
| OST-G11 | Squadra delle scaglie | Gruppo | 5 | 1824.5 | 0% | 4.00 | 0.28 | 3.0 |
| OST-G13 | Fronte dei sigilli mobili | Gruppo | 5 | 2019.5 | 0% | 4.00 | 0.00 | 2.0 |
| OST-G14 | Collettivo degli interlocutori | Gruppo | 5 | 2041.5 | 0% | 4.00 | 0.00 | 2.1 |
| OST-G16 | Guardia del piano muto | Gruppo | 5 | 2364.5 | 0% | 4.00 | 0.00 | 1.3 |
| OST-G18 | Conclave della falsa quiete | Gruppo | 5 | 2579.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G15 | Marea delle giunture | Gruppo | 6 | 2611.5 | 0% | 4.00 | 0.00 | 1.5 |
| OST-G17 | Costellazione di mirini | Gruppo | 6 | 2815.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G19 | Officina della carne chiusa | Gruppo | 6 | 3315.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-G20 | Presidio delle sei soglie | Gruppo | 6 | 3668.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-MB01 | Custode del reliquiario | Mini Boss | 1 | 469 | 8% | 3.80 | 0.95 | 4.4 |
| OST-MB02 | Tiratore delle coordinate | Mini Boss | 1 | 493 | 2% | 3.92 | 0.03 | 2.6 |
| OST-MB03 | Chirurgo delle giunture | Mini Boss | 1 | 526 | 0% | 4.00 | 0.47 | 3.4 |
| OST-MB04 | Interprete del divieto | Mini Boss | 1 | 537.5 | 0% | 4.00 | 0.80 | 3.9 |
| OST-MB05 | Demolitore della volta | Mini Boss | 1 | 583 | 0% | 4.00 | 0.00 | 2.2 |
| OST-MB06 | Nodo delle interferenze | Mini Boss | 1 | 597.5 | 0% | 4.00 | 0.10 | 2.9 |
| OST-MB07 | Inseguitore del falso volto | Mini Boss | 1 | 655 | 0% | 4.00 | 0.00 | 2.2 |
| OST-MB08 | Araldo del silenzio | Mini Boss | 1 | 677.5 | 0% | 4.00 | 0.00 | 2.3 |
| OST-MB09 | Triade del contrassegno | Mini Boss | 3 | 1703.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-MB10 | Nido dei quattro custodi | Mini Boss | 4 | 2455.5 | 0% | 4.00 | 0.00 | 1.0 |
| OST-S02 | Raschiatore di soglia | Singolo | 1 | 4 | 100% | 0.00 | 0.00 | 1.1 |
| OST-S01 | Sussurratore di polvere | Singolo | 1 | 6 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S04 | Filo di carne | Singolo | 1 | 27 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S03 | Occhio nella cenere | Singolo | 1 | 33.5 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S05 | Portatore del nome | Singolo | 1 | 46.5 | 100% | 0.00 | 0.00 | 1.1 |
| OST-S07 | Falena del vetro | Singolo | 1 | 97.5 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S06 | Segugio di gesso | Singolo | 1 | 98.5 | 100% | 0.00 | 0.00 | 1.1 |
| OST-S08 | Custode cieco | Singolo | 1 | 104.5 | 100% | 0.00 | 0.00 | 1.6 |
| OST-S10 | Nodulo pulsante | Singolo | 1 | 131 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S09 | Pelle rubata | Singolo | 1 | 144.5 | 100% | 0.00 | 0.00 | 1.0 |
| OST-S12 | Sartore muto | Singolo | 1 | 229.5 | 100% | 0.00 | 0.00 | 1.2 |
| OST-S15 | Maschera della sosta | Singolo | 1 | 240 | 100% | 0.00 | 0.00 | 1.2 |
| OST-S13 | Sentinella cava | Singolo | 1 | 283 | 100% | 0.05 | 0.00 | 1.9 |
| OST-S14 | Giuntura errante | Singolo | 1 | 291.5 | 100% | 0.00 | 0.00 | 1.2 |
| OST-S11 | Artiglio di ruggine | Singolo | 1 | 299 | 100% | 0.00 | 0.00 | 2.0 |
| OST-S18 | Ventre di nebbia | Singolo | 1 | 351.5 | 100% | 0.00 | 0.00 | 1.6 |
| OST-S20 | Campanaro spento | Singolo | 1 | 357.5 | 100% | 0.05 | 0.00 | 2.0 |
| OST-S16 | Mastino delle pareti | Singolo | 1 | 362 | 100% | 0.25 | 0.07 | 2.5 |
| OST-S17 | Lancia di sale | Singolo | 1 | 363 | 85% | 1.35 | 0.20 | 2.4 |
| OST-S19 | Gemello incompleto | Singolo | 1 | 364 | 100% | 0.28 | 0.00 | 1.8 |
| OST-S23 | Sutura ambulante | Singolo | 1 | 423 | 90% | 1.38 | 0.50 | 3.4 |
| OST-S22 | Spargitore di schegge | Singolo | 1 | 427 | 32% | 3.33 | 1.10 | 4.2 |
| OST-S25 | Camminatore di interstizi | Singolo | 1 | 439 | 28% | 3.42 | 1.20 | 4.2 |
| OST-S21 | Portatore di lastre | Singolo | 1 | 451 | 78% | 1.75 | 0.80 | 5.1 |
| OST-S24 | Custode delle chiavi | Singolo | 1 | 452 | 80% | 1.57 | 0.55 | 3.4 |
| OST-S27 | Araldo minerale | Singolo | 1 | 500.5 | 0% | 4.00 | 0.07 | 3.0 |
| OST-S29 | Cartilagine di confine | Singolo | 1 | 508 | 0% | 4.00 | 0.25 | 3.1 |
| OST-S28 | Veicolatore di voci | Singolo | 1 | 525.5 | 10% | 3.83 | 0.53 | 3.7 |
| OST-S26 | Frantumatore di nicchie | Singolo | 1 | 528 | 0% | 4.00 | 0.03 | 2.7 |
| OST-S30 | Indice incarnato | Singolo | 1 | 530 | 18% | 3.62 | 0.82 | 3.9 |
| OST-S33 | Lettore del battito | Singolo | 1 | 585.5 | 0% | 4.00 | 0.30 | 3.2 |
| OST-S32 | Cacciatore di riflessi | Singolo | 1 | 591 | 0% | 4.00 | 0.00 | 2.5 |
| OST-S35 | Madre delle cicatrici | Singolo | 1 | 593 | 0% | 4.00 | 0.03 | 2.8 |
| OST-S34 | Sparatore di osso | Singolo | 1 | 594 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S31 | Custode della pressione | Singolo | 1 | 610 | 0% | 4.00 | 0.00 | 2.1 |
| OST-S37 | Lanciatore del crepuscolo | Singolo | 1 | 655.5 | 0% | 4.00 | 0.00 | 2.1 |
| OST-S39 | Colonna vivente | Singolo | 1 | 665 | 0% | 4.00 | 0.00 | 2.1 |
| OST-S40 | Messaggero della carne | Singolo | 1 | 668 | 0% | 4.00 | 0.00 | 2.3 |
| OST-S36 | Mastodonte del varco | Singolo | 1 | 677 | 0% | 4.00 | 0.00 | 2.2 |
| OST-S38 | Testimone senza volto | Singolo | 1 | 682 | 0% | 4.00 | 0.00 | 2.1 |
