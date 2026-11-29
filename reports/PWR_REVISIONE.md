# Revisione PWR-2 e Indice di Pressione di Combattimento (IPC)

**Proposta del 29/11/2026**, da integrare nei Capitoli IX e XII. Le Definizioni GDR restano invariate, come richiesto dall'autore; per renderne la scelta deterministica si aggiunge solo PM-61.

Codice: `abyssis/pwr.py`, `abyssis/pressure.py`. Dati: `data/cap09-12_pwr_bestiario/ipc_bestiary.json`. Calibrazione: `tools/calibra_ipc.py` → `reports/pwr_calibrazione.json`. Test: `tests/test_pwr_ipc.py`.

## 1. Diagnosi del PWR di LB1

Il calcolo del PWR è aritmeticamente esatto: tutti i 156 corpi e le 80 tipologie sono stati ricalcolati senza differenze. Usato come misura della difficoltà, però, ha questi limiti:

| Problema | Evidenza |
|---|---|
| Misura lo sviluppo, non la minaccia | Il 73,6% del PWR del Bestiario viene dai Pilastri, il 3,6% dall'offesa. **Tutti i 25 archetipi valgono 359**, dal Combattente allo Studioso disarmato |
| Predice male l'esito | Su 24.000 scontri simulati, ρ_PWR = T/G indovina il vincitore nel **51,7%** dei casi, come lanciare una moneta (log-loss 0,648). Su Mini Boss e Boss sbaglia più di 8 volte su 10 |
| Gruppi sopravvalutati | OST-G08 (PWR 1.471) ha la stessa pressione di OST-S28 (PWR 525): i membri deboli cadono uno a uno, ma il PWR li somma linearmente |
| Riferimento irraggiungibile | La tabella XII.15.3 usa Q = 50, mentre ogni PG legale vale almeno 359: 69 configurazioni su 80 finiscono al Grado 16 |
| Salto alla soglia 7 | Un Pilastro vale 0 a 6 e 21 a 7, mentre 7 → 8 vale +3 |

## 2. Proposta

### 2.1 Ruoli separati
- **PWR** = misura dello **sviluppo**: progressione, fasce I-VIII, quote I/E, Definizioni GDR e premi straordinari. Il calcolo resta quello di IX.3-IX.5, con la sola correzione 2.2.
- **IPC** = misura della **minaccia in combattimento**: Gradi d'Incontro, budget degli incontri, premi d'incontro. Sostituisce ρ = T/G in IX.11 e XII.4-XII.6.

### 2.2 PWR continuo (correzione della soglia 7)
IX.3.2 diventa: **c_P(v) = 3·v** e **c_M(v) = v** per ogni valore v ≥ 1 di una Macro posseduta, senza soglia 7.
- I PG non cambiano, perché hanno Pilastri e Macro ≥ 7: tutti i 25 BO restano a 359 (verificato nei test).
- Cambiano solo 30 corpi del Bestiario su 156, quelli con valori sotto 7. Per esempio OST-S01 passa da 6 a 141 e OST-S03 da 33,5 a 183,5.
- Effetto: ogni punto di Pilastro vale sempre +3 e ogni punto di Macro +1, senza salti.

### 2.3 Definizione dell'IPC
Per ogni unità si calcolano due termini, in modo esatto con le regole del Cap. VI e sempre rispetto al **Combattente di riferimento R** (Attacco 10, Schivata 10, PA 1, 1D6 PEN 0 a 1 AP, PF 10, AP 2: circa un PG combattente appena creato).

- **Offesa relativa** o = DPR(unità → R) / DPR(R → R).
  DPR è il danno netto atteso per ciclo AP:
  - colpi = min(3, ⌊AP / AP attacco⌋);
  - P(colpo) = media fra colpo con Difesa e colpo senza Difesa (calibrazione: quota difesa 0,5);
  - danno netto con PA/PEN e limite della metà, senza contare l'eccesso oltre i PF del bersaglio.
- **Tenuta relativa** t = [PF / DPR(R → unità)] / [PF_R / DPR(R → R)].

**IPC di un insieme di unità** = (Σ o) × (Σ t). È la legge quadratica di Lanchester: la forza è il prodotto di danno totale e PF totali.
- R vale 1; n copie di R valgono n². Raddoppiare le unità quadruplica la forza.
- Si somma sempre all'interno dello stesso schieramento, PG o avversari.

**Rapporto d'incontro** ρ_IPC = IPC(avversari) / IPC(gruppo dei PG). Con ρ_IPC = 1 lo scontro è alla pari.

Il motore offre anche `matchup_ratio(gruppo, avversari)`: il rapporto calcolato direttamente sulle due squadre reali, invece che su R. Ha la stessa accuratezza del valore di catalogo (96,5%) e serve per incontri generati in tempo reale.

### 2.4 Gradi d'Incontro e probabilità di vittoria
Le soglie di IX.11 restano identiche, ma si applicano a ρ_IPC. Ogni Grado ora ha un significato misurato.

P(vittoria del gruppo) ≈ 1 / (1 + ρ_IPC^k), con **k = 3,16** stimato per massima verosimiglianza su 24.000 scontri.

| Grado | ρ nominale | P(vittoria) prevista | P(vittoria) osservata | PG a terra (quota) |
|---|---|---|---|---|
| 1 | 0,20 | 99% | 100% | 1% |
| 2 | 0,30 | 98% | 99% | 14% |
| 3 | 0,40 | 95% | 94% | 23% |
| 4 | 0,50 | 90% | 92% | 29% |
| 5 | 0,60 | 83% | 84% | 41% |
| 6 | 0,70 | 76% | 79% | 44% |
| 7 | 0,80 | 67% | 76% | 50% |
| 8 | 0,90 | 58% | 73% | 55% |
| 9 | 1,00 | 50% | 53% | 67% |
| 10 | 1,10 | 43% | 53% | 71% |
| 11 | 1,20 | 36% | 43% | 76% |
| 12 | 1,30 | 30% | 46% | 77% |
| 13 | 1,40 | 26% | 32% | 84% |
| 14 | 1,50 | 22% | 23% | 88% |
| 15 | 1,60 | 18% | 28% | 83% |
| 16 | ≥ 1,65 | ≤ 16% | 1% (comprende ρ molto alti) | 100% |

Lettura per la Guida e per il game design:
- **Gradi 1-4**: scontri di routine.
- **Gradi 5-8**: impegnativi, con PG a terra probabili.
- **Grado 9**: alla pari.
- **Gradi 10-15**: pericolosi.
- **Grado 16**: proibitivo.

### 2.5 Confronto dei predittori (24.000 scontri, gruppi di 2-6 PG, 80 tipologie)

| Predittore | Accuratezza | Log-loss | Brier | Singolo | Gruppo | Mini Boss | Boss |
|---|---|---|---|---|---|---|---|
| ρ_PWR (LB1) | 51,7% | 0,648 | 0,231 | 52% | 85% | 19% | 16% |
| ρ_IPC di catalogo | **96,5%** | **0,083** | **0,026** | 96% | 95% | 98% | 100% |
| ρ_IPC di confronto diretto | 96,5% | 0,084 | 0,026 | 96% | 96% | 96% | 100% |

### 2.6 Budget degli incontri (sostituisce IX.11.6-IX.11.8 e XII.15.3)
Budget IPC per un Grado g = ρ nominale(g) × IPC del gruppo. Il Q fisso a 50 viene eliminato: si usa sempre l'IPC reale dei PG presenti.

Esempio con un gruppo di 4 combattenti appena creati (BO-01, BO-11, BO-13, BO-25: IPC 18,0):

| Grado | Budget IPC | Tipologia più vicina del catalogo |
|---|---|---|
| 1 | 3,6 | OST-S23 Sutura ambulante (Singolo, IPC 3,9) |
| 3 | 7,2 | OST-S21 Portatore di lastre (Singolo, IPC 7,2) |
| 5 | 10,8 | OST-S22 Spargitore di schegge (Singolo, IPC 10,0) |
| 7 | 14,4 | OST-G08 Cantiere delle ossa (Gruppo, IPC 15,6) |
| 9 | 18,0 | OST-S28 Veicolatore di voci (Singolo, IPC 17,5) |
| 11 | 21,5 | OST-MB01 Custode del reliquiario (Mini Boss, IPC 22,2) |
| 14 | 26,9 | OST-G12 Nido delle cicatrici (Gruppo, IPC 28,4) |
| 15 | 28,7 | OST-MB04 Interprete del divieto (Mini Boss, IPC 28,7) |

IPC di catalogo per classe:

| Classe | IPC mediano | IPC minimo | IPC massimo |
|---|---|---|---|
| Singolo | 4,1 | 0,001 | 119 |
| Gruppo | 25 | 0,014 | 3.220 |
| Mini Boss | 73 | 22 | 1.461 |
| Boss | 117 | 59 | 791 |

Ne segue che la maggior parte dei Mini Boss e dei Boss è pensata per gruppi già sviluppati, il che è coerente con la Campagna Lunga. I valori per tutte le tipologie sono in `ipc_bestiary.json`.

### 2.7 Premi
XII.15 resta: PExp = 40 · (B + ⌊(g − 1)/4⌋), con B di classe invariato e **g = Grado IPC effettivo**. Il premio cresce così con la difficoltà reale e non con il PWR, che sovrastima i Gruppi.

### 2.8 Definizioni GDR
Invariate (IX.10). Il motore applica PM-61: le due definizioni sostenute dal PWR più alto delle fonti; a parità, ordine del catalogo IX.10.10.

## 3. Limiti e passi successivi

- **Incantesimi**: gli archetipi lanciatori oggi hanno IPC ≈ 0,03, perché si considerano solo le armi. Il prossimo passo è aggiungere all'IPC il DPR degli incantesimi offensivi (danni in `data/cap07_magia/spells.json`), con il costo in PM distribuito su uno scontro di riferimento di 3 round.
- **Facoltà NAT e seconde fasi dei Boss**: non sono incluse. Si possono aggiungere come termini di offesa e tenuta con lo stesso metodo.
- **Modello di scontro**: tutti a portata, senza movimento né copertura, focus fire sul più ferito. L'IPC misura l'economia AP/danno; posizionamento e tattica possono spostare l'esito di qualche Grado.
- **Taratura con persone**: k = 3,16 e la quota difesa 0,5 vanno confermati nel beta test (modulo A29).
