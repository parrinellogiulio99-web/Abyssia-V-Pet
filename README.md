# 3D6 ABYSSIS — regole, dati e motore di gioco

Sistema di gioco di ruolo originale, basato su 3D6 roll-under. È pensato per il tavolo e, attraverso questo repository, anche come **motore per videogiochi** e altre applicazioni.

- **Gioco completo, edizione LB2 (PDF)**: [`docs/3D6_ABYSSIS_LB2_Gioco_completo.pdf`](docs/3D6_ABYSSIS_LB2_Gioco_completo.pdf): 979 pagine, revisionato e bilanciato; testo sorgente in `docs/gioco_LB2/`.
- **Regole di partenza**: revisione **LB1** (16/10/2026), in `docs/regole/` (originale non modificato).
- **Decisioni dell'autore**: [`reports/DECISIONI_PRESE.md`](reports/DECISIONI_PRESE.md) (40 decisioni). Modifiche puntuali LB1 → LB2: [`reports/REVISIONE_LB2_registro.md`](reports/REVISIONE_LB2_registro.md). Verifica del bilanciamento: [`reports/BILANCIAMENTO_LB2.md`](reports/BILANCIAMENTO_LB2.md).
- **Stato**: aritmetica verificata. Le decisioni di design ancora aperte sono in `reports/DECISIONI.md`.
- **Rapporto completo**: [`reports/VALIDAZIONE.md`](reports/VALIDAZIONE.md).
- **Errata E1** (correzioni a LB1, compreso il nuovo spareggio): [`reports/ERRATA.md`](reports/ERRATA.md).
- **Profilo motore** (default per le decisioni affidate alla Guida): [`docs/PROFILO_MOTORE.md`](docs/PROFILO_MOTORE.md).
- **Revisione PWR-2 e IPC** (difficoltà degli incontri): [`reports/PWR_REVISIONE.md`](reports/PWR_REVISIONE.md).

## Struttura

| Percorso | Contenuto |
|---|---|
| `docs/gioco_LB2/` | Edizione LB2 revisionata (sorgente del PDF), con il nuovo Capitolo XVI |
| `docs/regole/` | Manuale LB1 originale in Markdown: Capitoli I-XV in 7 sezioni, indice, appendici, Schermo della Guida, griglie |
| `docs/controllo/` | Attestazione e registro della revisione LB1 |
| `docs/storico/` | Versioni precedenti (manuali beta, consolidati Merged, patch P6): solo confronto, **non** sono regole correnti |
| `abyssis/` | Implementazione di riferimento in Python, solo libreria standard: `dice`, `resolution`, `pillars`, `combat`, `pwr`, `pressure` (IPC), `profile` (profilo motore) |
| `data/<area>/` | Dati di gioco in JSON, indipendenti dal motore (Unity, Godot, web…). Ogni file ha `_meta` con fonte e conteggi |
| `analisi/<area>/` | Per ogni area: `spec.md` (specifica implementativa), `anomalie.md`, estrattori e `checks.py` riproducibili |
| `analisi/fonti/` | Testo plain di LB1 ed evidenze di controllo usati dalle verifiche |
| `tests/` | Test del motore contro le tabelle pubblicate nel manuale |
| `tools/` | Verifica globale, tabelle di probabilità, simulazioni Monte Carlo |
| `reports/` | Validazione, decisioni, probabilità esatte, simulazioni |

Aree: `cap03-04_creazione_macro`, `cap05_talenti`, `cap06_combattimento`, `cap07_magia`, `cap08_equipaggiamento`, `cap09-12_pwr_bestiario`, `cap10-15_sopravvivenza_campagna_condizioni`.

## Uso rapido del motore

```python
import random
from abyssis import Pillars, resolve
from abyssis.pillars import derived_sheet
from abyssis.resolution import success_probability
from abyssis.combat import hit_probability, DamageProfile, expected_net_damage

rng = random.Random(42)                    # RNG iniettabile: tiri riproducibili (replay, rete)
esito = resolve(T=12, G=+1, rng=rng)       # Target 12 con Vantaggio I (4D6, tieni i 3 più bassi)
print(esito.outcome.name, esito.R, esito.mds)

print(float(success_probability(11, -2)))  # 0.2254… (I.7.4)
print(derived_sheet(Pillars(11, 9, 11, 11, 7, 7, 7, 7, 11)))   # PF, PS, PM, AP, Iniziativa…
print(float(hit_probability(12, 12)))      # 0.4287… (VI.15.1)
print(float(expected_net_damage(DamageProfile.parse("1D10", pen=2), pa=3)))   # 4.6 (VI.15.3)

from abyssis.pressure import matchup_ratio, encounter_grade, win_probability
# rho = matchup_ratio(gruppo_PG, avversari) -> encounter_grade(rho), win_probability(rho)
```

## Verifiche

```bash
pip install pytest
python3 tools/verifica_tutto.py        # test del motore + checks.py di tutte le aree
python3 tools/tabelle_probabilita.py   # rigenera reports/probabilita.md
python3 tools/simula_bestiario.py      # rigenera reports/simulazioni_bestiario.md
python3 tools/calibra_ipc.py           # ricalibra l'IPC (reports/pwr_calibrazione.json)
python3 tools/bilanciamento_lb2.py     # verifica il bilanciamento LB2
python3 tools/progressione_ipc.py      # IPC dei PG per Grado (Talenti e incantesimi) e ranghi consigliati
python3 tools/edizione/revisione_lb2.py && python3 tools/edizione/genera_pdf.py   # rigenera edizione LB2 e PDF
```

Risultato attuale: 84 test superati; 40.032 asserzioni superate e 16 fallite. Le 16 fallite corrispondono ad anomalie note del testo, documentate e attese finché il manuale non viene corretto.

## Principi del motore

- **Fedeltà**: ogni funzione cita il paragrafo LB1 che implementa. Dove il manuale delega alla Guida, il motore applica il default documentato del Profilo motore (PM-xx), sempre sovrascrivibile.
- **Determinismo**: nessuno stato globale nascosto; probabilità esatte con `fractions.Fraction`.
- **Dati separati dal codice**: i cataloghi vivono in `data/` e si caricano in qualunque motore.
