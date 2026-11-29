# Errata di LB1 — revisione E1 (29/11/2026)

Correzioni da applicare al manuale LB1. Il testo in `docs/regole/` resta **identico all'originale**: questo documento elenca le modifiche puntuali. Ogni voce indica il paragrafo, il testo attuale, il testo corretto e l'anomalia che la motiva (`analisi/<area>/anomalie.md`).

Legenda: **[R]** modifica di regola decisa dall'autore · **[C]** correzione oggettiva (riferimento, ID, refuso, coerenza fra parti) · **[A]** voce che richiede un contenuto dell'autore.

---

## 1. Modifiche di regola

### E1-01 [R] Spareggio a parità di Margine — I.3.3 (decisione D1)
- **Testo attuale**: «A parità di categoria, quando entrambi gli esiti hanno un MdS, prevale il margine maggiore. Se anche i margini sono pari, prevale R più basso.»
- **Testo corretto**: «A parità di categoria, quando entrambi gli esiti hanno un MdS, prevale il margine maggiore. Se anche i margini sono pari, prevale il Target Finale più alto. Se anche i Target sono pari, si ha stallo (I.3.4).»
- **Motivo** (C-1, VI-01): poiché R = T − MdS, a margini pari «R più basso» significava «Target più basso». La regola premiava il contendente meno abile e rendeva inutile un +1 alla Difesa quando i Target erano pari: P(colpo) con Difesa = Attacco era uguale a P(colpo) con Difesa = Attacco + 1 in 91 casi su 91.
- **Conseguenze**:
  - a Target pari nulla cambia: i margini pari restano stallo, e in Attacco/Difesa lo stallo va al Difensore;
  - le matrici VI.15.2 (12 contro 12) e VI.15.4 (15 contro 15) restano valide;
  - cambia solo VI.15.1 fuori dalla diagonale (E1-02);
  - verificato: P(colpo) ora decresce in senso stretto con la Difesa e cresce con l'Attacco (`tests/test_cap06_combattimento.py`).
- **Riferimenti collegati**: in I.3.3 la frase «Lo spareggio usa il Risultato Definitivo dei tre dadi conservati…» va eliminata. In VI.4.3 il rinvio alla parità resta invariato: la parità persistente favorisce il Difensore.

### E1-02 [R] Matrice VI.15.1 aggiornata (conseguenza di E1-01)
Probabilità di colpo in %, Critico solo su 3, nessun Dado Esteso. Calcolo esatto su 216 × 216 esiti (`abyssis.combat.hit_probability`).

| Target Attacco | Nessuna Difesa | Difesa 6 | Difesa 9 | Difesa 12 | Difesa 15 | Difesa 18 |
|---|---|---|---|---|---|---|
| 6 | 9,26 | 8,67 | 6,58 | 3,40 | 1,16 | 0,52 |
| 9 | 37,50 | 36,71 | 28,93 | 16,69 | 5,96 | 1,38 |
| 12 | 74,07 | 73,08 | 67,10 | 42,87 | 20,41 | 6,30 |
| 15 | 95,37 | 94,64 | 91,15 | 78,39 | 45,30 | 20,65 |
| 18 | 99,54 | 99,06 | 98,33 | 93,58 | 79,33 | 45,36 |

Nella matrice LB1 i valori sulla diagonale (Target pari) erano già questi. Fuori dalla diagonale ora pesa di più la differenza di abilità: per esempio, con Attacco 12 contro Difesa 15 la probabilità passa da 27,36% a 20,41%.

---

## 2. Correzioni oggettive

| ID | Paragrafo | Testo attuale | Correzione | Anomalia |
|---|---|---|---|---|
| E1-10 [C] | IX.6.2 | «si consideri PNG-N01 Custode di VI.16.7» | «PNG-N02 Custode degli accessi»: I 293, E 20 e totale 313 appartengono a PNG-N02 | IX-01 |
| E1-11 [C] | XII.2.5 | «si utilizza il contributo di R presenza e la migliore configurazione offensiva legalmente disponibile» | «si utilizza il contributo della fonte secondo IX.12.3 nella configurazione realmente disponibile (IX.12.4)»: «R presenza» è un termine eliminato | IX-02 |
| E1-12 [C] | XII.2.11 | «La media Q rimane riferita ai soli PG, secondo IX.9.» | «… secondo IX.11.» | IX-03 |
| E1-13 [C] | IX.10.7, IX.11.2, IX.10.10 | «nelil catalogo», «dalil catalogo», «Negozziatore» | «nel catalogo», «dal catalogo», «Negoziatore» | IX-04 |
| E1-14 [C] | IX.3.2 | Pilastri elencati STR, COO, TAG, VIT, INT, COG, EGO, CAR, FAT | ordine canonico STR/COO/TAG/VIT/FAT/INT/EGO/CAR/COG (II.1.1) | IX-04 |
| E1-15 [C] | X.8.9 | «Il modello compilabile APP-K-024 appartiene alle appendici operative» | «I moduli A16–A19 delle appendici operative»: APP-K-024 non esiste | X-01 |
| E1-16 [C] | VI.11.4 | «AP: 2, proprio turno» | «AP: 2, proprio turno. Fuori scontro: 12 secondi.», allineato a XIV.9.1 e allo Schermo | VI-08, XIV-01 |
| E1-17 [C] | Schermo, pag. 3 | rinvio «XI.8-10» per completamento, liquidazione e premi | «XI.9-10» | XV-02 |
| E1-18 [C] | XIII.11, XIII.12 (introduzioni) | «Q3 1 8 m», «Q3 3 6 m» | «Q3 18 m», «Q3 36 m», come nella tabella XIII.4.1 | XIII-01 |
| E1-19 [C] | XI.2.8 / XI.10.24 | titolo «XI.11 Progressione della campagna» spezzato dentro due paragrafi | titolo autonomo XI.11; in XI.2.8 resta un semplice rinvio | XI-01 |
| E1-20 [C] | XIV, riga COND-034 | alias («attassia», «Pietrificazione», «Mancanza di ossigeno», «Sorpresa») dentro la riga della Condizione | paragrafo «Alias» separato dopo il registro | XIV-02 |
| E1-21 [C] | COND-007, XIV.4.1 | simboli C (capacità) e L (carico), che collidono con C/L dell'Orologio (XI.5) | «Cap» e «Carico» | XIV-03 |
| E1-22 [C] | VIII.4.2, VIII.4.12 | RCF-OGG-005 «Gate CAP di fabbricazione: 0», RCF-OGG-072 «—» | valore unico «—» (non applicabile) per tutte le LAV-TRA, che non richiedono Macro né prova | VIII-01 |
| E1-23 [C] | V.7 / IV.3 | 9 nomi di Sub diversi (es. «Streetfight»/«Street fight», «Mazze a una mano»/«Mazze», «Mezzi terrestri pesanti»/«Autoveicoli pesanti»…); V.2.5 «Parata con armi»; Raccordo IV.3 «Caratterizzazione delle anomalie» | uniformare ai nomi di IV.3; «Parata con arma o appendice»; «Caratterizzazione dell'anomalia». Elenco completo in V-04 | V-04 |
| E1-24 [C] | V.3 TAL-A-M006-01 | «Concede Parata» | «Concede una scelta registrata fra SC-M006-01 Parata con arma o appendice e SC-M006-02 Parata con scudo», come in V.2.5 | V-13 |
| E1-25 [C] | III.2.2 e IX.10.10 | orientamenti «Supporto Tecnico», «Supporto Tattico», «Analista dell'Anomalo» assenti dal vocabolario; «DPS a distanza» contro «DPS ranged» | aggiungere le tre voci a IX.10.10; uniformare a «DPS ranged» (vedi anche E1-30) | III-02 |
| E1-26 [C] | III.1.6 | esempi di Macro di pool con prerequisito: solo OR-04, BG-01, BG-06 | aggiungere RD-12 → M-17 | III-07 |
| E1-27 [C] | III.2.2 BO-09 | nota «La vocazione Nuker richiede capacità offensive…» con orientamento «Healer / Ritualista» | nota coerente con Healer/Ritualista (residuo di TAG-R12) | III-10 |
| E1-28 [C] | «Tecniche della guida» (dopo XV.7) | gioco con «chi fa il punteggio più alto vince»; «Orologio» da 3 successi e 2 fallimenti; titolo «ENIGMI, MINIGIOCHI E PROVE DI LOGICA» ripetuto | dichiarare la sezione **non normativa**; riscrivere il gioco come prova contrapposta I.3 (roll-under); rinominare «Sequenza di prove»; eliminare il titolo doppio | XV-01 |

---

## 3. Voci che richiedono un contenuto dell'autore

| ID | Paragrafo | Mancanza | Proposta da confermare | Anomalia |
|---|---|---|---|---|
| E1-30 [A] | III.2.3 TAG-R02, BO-01 | «Bruiser / Demolitore» occupa 3 posizioni GDR (Bruiser ne vale 2), mentre il limite è 2 | Demolitore come qualificatore a 0 posizioni, oppure una coppia da 2 posizioni | III-01 |
| E1-31 [A] | IV.3.3 M-25 | manca la riga «Confine operativo» richiesta da IV.3 | «Manualità generale; riparazioni M-32/33/36, scasso M-36, disinnesco M-34», ricavata dalle note successive | IV-01 |

Le questioni di bilanciamento e di design (PWR, economia, magia, politiche del motore) non sono errata: sono raccolte in `reports/DECISIONI.md` e trattate in `docs/PROFILO_MOTORE.md` e `reports/PWR_REVISIONE.md`.
