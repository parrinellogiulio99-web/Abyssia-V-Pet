# Bilanciamento LB2 — magia offensiva e lanciatori

Generato da `tools/bilanciamento_lb2.py`. Scontro di riferimento: 3 round contro un difensore con Schivata e PA crescenti; P(colpo) = media fra colpo difeso e non difeso; la magia è limitata dai PM disponibili.

## Danno per scontro: incantesimo d'attacco migliore contro arma

| Livello | Arma (danno, PEN) | Danno arma | Incantesimo | Danno LB1 | Danno LB2 | LB2 / arma |
|---|---|---|---|---|---|---|
| Creazione (Grado PG I) | 1D6 PEN 0 | 6.8 | Grado I (5 lanci, 11 PM) | 2.1 | 5.3 | 78% |
| Intermedio (Grado PG ~XII) | 1D8 PEN 1 | 23.6 | Grado III (4 lanci, 18 PM) | 4.7 | 11.7 | 50% |
| Avanzato (Grado PG ~XXV) | 1D10 PEN 2 | 34.5 | Grado V (4 lanci, 25 PM) | 7.0 | 20.3 | 59% |
| Vertice (Grado PG XXXIII) | 1D10 PEN 2 | 37.0 | Grado VIII (2 lanci, 25 PM) | 7.8 | 19.7 | 53% |

Obiettivo della decisione 32: lanciatore offensivo al 50-60% del danno marziale per scontro, a cui si aggiungono gittata (6-24 m), assenza di Parata, aree e controllo. Alla creazione il mago resta comparabile al combattente.

## IPC degli archetipi lanciatori alla creazione

| Archetipo | IPC LB1 | IPC LB2 |
|---|---|---|
| BO-09 Ritualista | 0.14 | 0.36 |
| BO-10 Canalizzatore | 0.14 | 0.36 |
| BO-14 Combattente mistico | 0.23 | 0.58 |
| BO-19 Specialista alieno | 0.19 | 0.48 |
| BO-20 Suggestore | 0.14 | 0.36 |
| BO-24 Ricognitore anomalo | 0.19 | 0.48 |

## Simulazione: 2 lanciatori + 2 combattenti contro i 40 Singoli

- Vittoria media del gruppo con le regole LB1: **56%**
- Vittoria media del gruppo con le regole LB2: **57%**

Alla creazione la differenza è contenuta (Grado I: 1D4+1 contro 2): la revisione agisce soprattutto ai Gradi alti, dove LB1 lasciava la magia offensiva a circa un quarto del danno marziale.

## Simulazione: gruppi di 4 archetipi casuali (armi base e Target 8 in LB2) contro tutto il Bestiario

| Classe | Vittoria media LB1 | Vittoria media LB2 |
|---|---|---|
| Singolo | 48% | 55% |
| Gruppo | 27% | 33% |
| Mini Boss | 1% | 1% |
| Boss | 0% | 0% |

Mini Boss e Boss restano fuori portata per PG appena creati: si affrontano più avanti o con i ranghi di minaccia (XVI.7) scelti in base all'IPC del gruppo.

