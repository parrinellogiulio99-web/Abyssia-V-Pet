# Specifica d'implementazione – Cap. X, XI, XIII, XIV, XV (LB1 16/10/2026)

ID studio: G_cap10_11_13_15. Dati macchina in `data/`. Etichette: **[DET]** deterministico; **[GUIDA]** lasciato al giudizio della Guida (va trasformato in parametro o politica per un videogioco).
Notazione: `floor` per difetto; frazioni conservate esattamente (consigliato `Fraction`/decimali); tempo = un solo calendario interno in secondi.

---
## 0. Tempo unico e ordine degli eventi (X.1.3-5, XI.14, XIV.2.3)
- round = 6 s; 1 min = 10 round; 1 h = 600 round. **Nessuna conversione AP→secondi** salvo record ("2 AP oppure 12 s").
- Il motore avanza sempre **fino alla prossima scadenza** (event queue ordinata per tempo). Cambio scena/sessione/scansione non azzera nulla.
- A parità d'istante (X.1.5 + XI.14.2):
  1. consumi e protezioni già ottenuti; 2. esposizioni Cap. X e contatori maturati; 3. eventi esterni, incrementi Orologio, soglie (crescenti), fallimenti; 4. danni; 5. recuperi ancora validi; 6. completamento dell'attività coincidente (salvo record che dichiari ordine diverso); 7. azioni successive.
- Una cura/consumo nello stesso istante non annulla un danno già maturato.

```
loop:
  t_next = min(scadenze: finestre cibo/acqua, blocco B, dose D, soglia W, istanze PF/PS/PM,
               pulsazioni, scadenze COND, stallo 600 s, eventi, fine attività)
  advance(t_next); resolve_in_order(); if stato cambia velocità/prosecuzione: ricalcola tratto
```

## 1. Sopravvivenza (Cap. X)  – `survival_rules.json`
Registro per soggetto (X.1.2, X.8.9): F, S, U, W, B, gradi Fatica/Freddo/Caldo, D freddo/caldo, P, e, fonti digestive, inizio intervalli PF/PS/PM, scorte. Iniziali 0 (salvo Dossier con storia esplicita). Penalità per grado: I −1, II −2, III −3 sui soli metodi indicati (X.1.6); stessa funzione → **solo la peggiore** (X.1.7). Prove imposte: 0 AP, 0 PM, anche ad AP esauriti.

### 1.1 Cibo – finestra 24 h (X.2.3-7) [DET]
- Fabbisogno umano 3 porzioni (OGG-006: 0,3 kg, 0,50 Cr); mangiare = 10 min/porzione.
- Alla chiusura: `N = min(3, porzioni_utili)`; `F = max(0,F-1)` se N=3, altrimenti `F = F + 1 - N/3`. Non umani: N/3 = quota del fabbisogno proprio (≤1).
- Fame: I se F≥2, II F≥4, III F≥6; ambito sforzo/lotta/movimento/resistenza; III blocca recupero naturale PF.
- Danno: alla chiusura 1 PF diretto (no PA/PEN) se la finestra **è iniziata a III, incompleta, e termina a III**. Prima entrata a III: nessun danno.
- Simulazione (checks): digiuno totale → Fame I g2, II g4, III g6, primo PF fine g7, poi 1/giorno.

### 1.2 Acqua – finestra 8 h (X.2.2-12) [DET]
- `Q = h_ord/8 + h_int/ (8/1,5)` (ogni ora una volta; intensa o Caldo e2–3 → 1,5 L/8 h). Non umani: L24/24 per h, L24/16 intensa.
- `A = min(bevuto_utile, Q)`; `S = max(0,S-1)` se A=Q, altrimenti `S = S + 1 - A/Q`.
- Sete: I S≥1, II S≥2, III S≥3; ambito corpo/attenzione/memoria; III blocca PF. Danno come Fame.
- Sorso in combattimento: ≤0,1 L, 1 AP, una mano; S cambia solo a fine finestra. Acqua OGG-005 1 kg/L, 0,20 Cr.
- Scorte n soggetti × d giorni: porzioni 3nd, acqua 3nd L, massa 3,9nd kg, costo 2,10nd Cr (tabella X.2.17 verificata). Contenitori OGG-004 (1 L, 0,2 kg), OGG-070 (10 L, 0,6 kg; carburante 0,8 kg/L).

### 1.3 Sforzo e Fatica (X.3) [DET salvo intensità]
- `B = max(1, floor((STR+VIT)/4))` (tabella verificata 14..36). Ricalcolo immediato al variare di STR/VIT, U conservato, blocchi già coperti risolti subito.
- Intensità **[GUIDA]**: E0=0, E1=1, E2=2 ore equivalenti/ora (combattimento = E2; tabella modalità di viaggio).
- `U += t*E; while U>=B: U-=B; if fat<3: fat+=1 else PF-=1 (diretto)`; blocchi risolti uno alla volta alle loro scadenze.
- Fatica III: −3, Velocità sostenuta ×0,5 (non cumulabile col dimezzamento da Sovraccarico), blocca PF.
- Riposo valido: ogni ora completa consecutiva → `fat=max(0,fat-1); U=0`; frazioni nulle.

### 1.4 Veglia, sonno, recuperi (X.4, II.5.1, XIV.9.2) [DET]
- W cresce da svegli; Veglia I W≥24, II ≥32, III ≥40; danno 1 PF a W = 48 + 8k. Sonno valido (possibilità materiale, nessuna attività incompatibile) **sospende** W; 6 h consecutive → W=0 (interruzione = ricomincia).
- Recuperi (riposo valido): PF `floor((VIT+STR)/6)` ogni 4 h consecutive; PS `floor((EGO+CAR)/6)` e PM `floor((COG+FAT)/6)` ogni ora; entro Massimo.
- PF bloccato da: Fame/Sete/Fatica/Veglia III, Freddo/Caldo II–III, Malessere II–III. Fine impedimento → nuovo intervallo PF, nessun retroattivo (da Fatica III: prima istanza alla 5ª ora). Interruzione: istanze maturate restano, frazioni perse.
- Sonno imposto (FNT-XIV-03), Incoscienza, Paralisi, Pietrificato **non** sono sonno valido.
- Turno di guardia "vigile" = riposo solo se la Guida lo riconosce **[GUIDA]** (X.4.16).

### 1.5 Freddo / Caldo (X.5) [DET salvo intensità]
- Intensità ambientale 0–3 **[GUIDA]**; P 0–3 per tipo (max delle fonti, non somma); `e = max(0, I − P)`.
- Dose: e1 ogni 240 min, e2 ogni 60, e3 ogni 10. `D += dt / durata(e)`; al cambio di e D si conserva. Ogni dose: M-3 generica (base 6 entro CAP se non posseduta), difficoltà −e, 0 AP.
- Esiti: riuscita/Equal/Critico/SuccAuto → nessun cambio; Fallimento (ord./auto) +1 grado; Fumble +2 (max III). Se il grado **era già III prima** della prova: Fallimento 1 PF, Fumble 2 PF.
- Effetti: I −1, II −2 (blocca PF), III −3 (blocca PF); ambito corpo/attenzione/memoria.
- Recupero: ogni ora consecutiva a e=0 → grado −1, D=0; tornare e>0 prima dell'ora annulla l'ora.
- Protezioni ordinarie (OGG-066/067/068/069/008, locale temperato P3) con soglie IP; IP 0 → P 0. P ≠ PA.

### 1.6 Contaminazione digestiva e fonti (X.6) [DET]
- Severità C1–C3. Prima ingestione utile del lotto (acqua: per finestra 8 h; cibo: per pasto): M-3 → Acqua infetta / Cibo avariato, Target −C, base 6 senza Possesso.
- Fallimento → COND-017 grado C per 8 h; Fumble → grado min(3,C+1). Ogni esposizione che applica III → 1 PF una volta. Più fonti: scadenze proprie, vale il grado massimo attivo.
- Trattamenti: OGG-071 filtro (C1/C2 acqua, 10 min/L, carica 20 L), OGG-074 bollitura (C1, 10 min/L), INC-BIA-PUR.
- Fonti FNT-ACQ-01 (12 L potabili), FNT-ALI-01 (9 razioni), FNT-ACQ-02 (20 L C1). Una prova non crea risorse.

### 1.7 Corruzione nel tempo (X.9, II.6.5)
PC persistono a riposo/viaggio; COR-REC-01: 7 giorni consecutivi validi (cibo, acqua, sonno, riparo dalle fonti PC) → −1 PC; ogni incremento PC azzera il conteggio; ore equivalenti non contano.

## 2. Dossier e campagna (Cap. XI) – `dossier_rules.json`
### 2.1 Struttura
- Modalità Sandbox / Dossier; **max 1 Dossier Attivo per gruppo**; gruppo 2–6 PG; campagna nuova D=0.
- Stati: Proposto → Attivo ⇄ Bloccato → Completato | Fallito (terminali).
- Lunghezza: Breve ℓ1 L16; Medio ℓ2 L48; Lungo ℓ3 L64; Lungo esteso ℓ3 L80. Difficoltà Bassa/Media/Alta d=1/2/3 (**nessun modificatore ai Target**).

### 2.2 Orologio [DET]
```
open(D):  if D >= L: campaign_fail(); C0 = D; C = C0; fire_thresholds()
inc(n):   C = min(L, C+n); fire_thresholds() (Q1..Q4 = L/4, L/2, 3L/4, L, ordine crescente, flag permanente)
          if C == L and not completed: state = Fallito; D += 2 (una volta per istanza)
resume(D):if D >= L: campaign_fail(); C += D - C0; C0 = D; fire_thresholds(); if C >= L: Fallito
rollback (INC-BIA-DEC-05, 8 PM, 10 min, ancoraggio ≤1 m): C = max(C0, C-4); 1 successo per istanza (fallimento non consuma)
```
- Trigger (solo Attivo e rilevanti **[GUIDA: rilevanza]**): fallimento magico (anche automatico) +1; Fumble naturale +2 (sostituisce, non somma); stallo +1 ogni 600 s; evento predisposto (quantità del record). Stessa causa → solo il maggiore.
- Stallo: `seg = floor((u+t)/600); u = (u+t) mod 600`; u unico per gruppo; azzerato da avanzamento effettivo; congelato durante tentativi pertinenti e a Dossier Bloccato; viaggio necessario ≠ stallo. Classificazione dell'attività **[GUIDA]**.
- Completamento: obiettivo + requisiti obbligatori con C<L, verificato nell'istante dell'azione (prima dei trigger del proprio esito).

### 2.3 Chiusura e ricompense [DET]
- IC: Fallito 0; Completato m=0 → 100; altrimenti `50 + floor(50k/m)`.
- PExp completamento `40·ℓ·d` per PG partecipante (40–360), indipendente da IC; riconoscimento personale ≤40; Fallito/Bloccato 0. PExp incontri separati.
- Crediti: plafond `10·ℓ·d·n` (n partecipanti iniziali); liquidato `floor(plafond_μCr·IC/100)` (1 Cr = 100 μCr). Nessuna conversione PExp↔Cr.
- Debito: fallimento +2 D; successo 0. D≥16/48/64/80 vieta Breve/Medio/Lungo/Esteso (8/24/32/40 fallimenti).
- Progressione: 20.000 PExp su 55 sessioni (milestone verificate con la tabella costi del Cap. III); distribuzione 27 Dossier/46 sessioni + 9 Sandbox = 3.040 PExp di completamento.
- Downtime: tempo reale, nessun recupero extra; accesso SC/Sub-Qualità: 8 h (blocchi ≥1 h, conservati), 1 accesso per percorso, costo 2 R / 2 G alla conclusione.
- Reputazione locale −5..+5, iniziale 0, ±1 per evento significativo **[GUIDA]**.
- Investigazione: area/traccia 10 min, intervista 10, documenti 30; ogni nodo essenziale ≥2 vie.

## 3. Faglie (Cap. XIII) – `faglie.json`
- 8 identità AVV × 5 Faglie = 40 (20 F, 10 N, 10 D), 160 EVT, 15 estensioni (1 F, 5 N, 9 D). Sorteggio: `k=36(a−1)+6(b−1)+(c−1)`; Entità `1+k mod 8`; Faglia: scarta k≥200, `1+k mod 40|20|10` (uniforme, verificato).
- Fasce: raggi Q1–Q4 F 3/6/9/12, N 6/12/18/24, D 12/24/36/48 m; malus F −1×4, N −1/−1/−2/−2, D −1/−2/−2/−3; via operativa 10/20/30 min; pista 10 min.
- Impronta Qn = Zona F ∩ sfera(Rn, ancoraggio) ∩ canale praticabile; le impronte si sommano spazialmente, i malus no (peggiore). Zona F e canali sono dati di livello **[GUIDA→dato]**.
- EVT: attivazione al primo raggiungimento di Qn (flag storico, anche dopo arretramento); colpisce solo **azioni volontarie** con Macro+metodo indicati, non Difese né prove imposte; 0 AP/PM; sospeso da uscita/canale negato/contromisura/contenimento; termina con la chiusura della fonte.
- Estensioni: E-STN (casella S, M-20, COND-019, una volta per istanza), E-PAU (≤10 m, M-39, COND-020, 1/persona/24 h, immunità 24 h), E-COR (10 min consecutivi, M-39, +1 PC / Fumble +2, 1/24 h), E-PS3 (≤10 m, M-39, −3 PS / Fumble −4, 1/24 h, tetto 6 PS/scena).
- ACT-FAG-01: ancoraggio identificato e ≤1 m, 2 mani, strumento della via; prova M-25 (base 6) **solo se c'è incertezza [GUIDA]**, una sola alla fine; Fallimento → fonte aperta, nessun +1 C; Fumble rilevante +2 C; nuovo tentativo solo se cambia un presupposto.
- Contenimento: sospende le impronte della via fino alla prossima nuova soglia o perdita materiale. Fallimento Dossier: Faglia resta aperta con flag ed effetti.
- Stati istanza: Latente / Aperta / Contenuta / Chiusa. Nessuna scala con il numero di PG; nessun incremento periodico di C.

## 4. Condizioni (Cap. XIV) – `conditions.json` (macchina a stati)
- Regola = ID COND (34). Istanza = {cond_id, source_instance_id, state ∈ active|suspended|concluded, expires_at, next_pulse_at, pulses_left, immunity/refractory_until, …} (XIV.10.3).
- Applicazione (XIV.11.3): soggetto/fonte/trigger → compatibilità, immunità, limiti già consumati → resistenza (0 AP, base 6 se uso generale; favorevoli Critico/SuccAuto/Successo/Equal) e danno iniziale → applicare solo se requisiti (anche danno netto >0) → registrare durata/pulsazioni/refrattarietà → Anti-Stacking per azione.
- Anti-Stacking: stessa funzione → peggiore (es. −2,−2,−2,−3 → −3); dimezzamenti del Movimento gratuito (019, 028, 031-gamba) una sola volta floor; impedimenti materiali ≠ malus.
- Modelli:
  - *derived_resource*: 001 (PF=0), 003, 007/008 (carico: Cap=floor(STR·TAG/4)+15 kg; Sovraccarico se Cap<L≤1,5Cap), 022 (PS=0), 034 (PC≥1, fasce 1–3/4–7/8–12/13–15: Target −1..−4, MaxPS −1..−4, MaxPM 0/0/−1/−2, AP −1 a IV).
  - *graded_counter*: 011–016 (Cap. X); *multi_source_timed*: 017.
  - *timed/acute* (max 18 s, Paralisi 6 s; riapplicazione ignorata; refrattarietà 6 s dopo la fine): 023, 025, 026 imposto, 027, 028, 029, 031, 032. Stordimento 019: fino a fine del prossimo turno del soggetto / 6 s; immunità un turno / 6 s. Paura 020: max 60 s, riprova M-39 a fine turno / ogni 6 s, immunità 24 h alla stessa fonte su riuscita.
  - *pulse*: 018 (1–3 pulsazioni ×1 PF, fusione = max residuo), 021 (VEN-ORD-01: 5 × 1 PF/min), 030 (1–3 × 1 PF/6 s), 010 (2 PF/6 s).
  - *counter*: 002 Instabilità 3 → −1 per round completo (non quello della caduta) o 6 s, −1 per trauma distinto netto>0, 0 → 004; 009 riserva apnea `max(1,floor(VIT/2))` unità da 6 s.
  - *cause_bound*: 005 Presa, 033 Vincolo; *persistent*: 024; *terminal*: 004.
- Pietrificato sospende fame, sete, fatica, veglia, termico, apnea, pulsazioni 018/VEN/030, recuperi; NON sospende Instabilità, PC, magie, Orologio.
- Rimozioni (XIV.9.1): Stabilizzazione / Arresto Emorragia / ACT-XIV-02 (2 AP o 12 s, M-9 con Possesso, OGG-030 consumato all'avvio, OGG-029 per le ultime due); neutralizzare VEN-ORD-01 (OGG-099); ACT-XIV-01 risveglio (1 AP/6 s, nessuna prova); aperture FNT-XIV-06/10 (1 AP/6 s).
- Fonti di scenario FNT-XIV-01..11 (one-shot, un bersaglio, poi esaurite) e Stress STR-PS-01/02/03 (1/2/3 PS, Fumble +1 max 4, 1 prova/fonte/24 h, tetto 6 PS/scena).

## 5. Schede e registri (Cap. XV) – `sheet_schema.json`
- Tipo vs istanza per ogni elemento; Base/bonus/Massimo/Corrente separati; AP budget vs residuo; quota offensiva 3; valore permanente vs operativo delle Macro; Target Finale mai memorizzato; ND ≠ 0.
- Scheda PG: identità, 9 Pilastri (STR/COO/TAG/VIT/FAT/INT/EGO/CAR/COG), risorse, derivati (Iniziativa, Movimento gratuito, Vs, Visione, PP, SPELL, Carico), ciclo tattico, metodi pronti, difese, protezioni per zona, istanze di Condizione, emergenza, Macro, Talenti, progressione/Marker, inventario modello/esemplare, PWR (3 letture), finestre di recupero; moduli Magia e Spedizione; registri Campagna, Dossier, Faglia.
- Griglia 1 casella = 1 m; diagonali 1,2,1,2 per round; distanza `max(dx,dy)+floor(min/2)`.

## 6. Coerenza Schermo/Appendici
Valori dello Schermo (soglie 25/50/75/100, +1/+2/600 s, 40ℓd, Prono, Stordimento, Paura, zero PF, soccorso, distanza, copertura, gittata, assorbimento, quota 3) coincidono con i capitoli. Appendici A01–A32 sono moduli; i pochi valori (C0=D, D<L, +2 D, quota 3) coincidono. Eccezioni in `issues.md`.
