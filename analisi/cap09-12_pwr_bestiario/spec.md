# Spec F_cap09_12 – PWR, Definizioni GDR, Gradi d'Incontro, Bestiario, Ricompense (LB1)

Fonti: Sez.05 Cap. IX (righe 1–2279); Sez.07 Cap. XII (righe 1047–2631); scale di Cap. II (Sez.01 righe 893–1173).
Dati macchina in `data/` (generati da `build_data.py` direttamente dal testo; verificati da `checks.py`).
Legenda: **[D]** deterministico, implementabile senza giudizio; **[G]** lasciato alla Guida (serve una politica di default nel videogioco).

---

## 1. Modello dati di valutazione (IX.1–IX.2, IX.8)

```
Valutazione { soggetto_id, modello_versione, adattatore, lettura ∈ {STRUTTURALE, OPERATIVA, POTENZIALE},
              configurazione, condizioni, risorse{Max,Cor,AP}, finestra_temporale, completezza }
Contributo  { id_modello, id_istanza, origine ∈ {INTRINSECO, DOTAZIONE, COMUNE}, unità, valore: Fraction|ND, lettura }
```
- [D] Tre letture separate, mai mescolate (IX.1.2). Strutturale = sviluppo permanente legale; Operativa = stato attuale; Potenziale = raggiungibile con beni/capacità già possedute (no acquisti futuri, no concessioni non spese).
- [D] **Possesso / assegnazione / disponibilità** sono tre flag distinti (IX.2.1). Concessioni in riserva (R, G, T, S, H, CR) → 0 PWR finché non assegnate.
- [D] Unicità (IX.2.3): chiave di conteggio = (ID, Grado, istanza). Stessa istanza in più punti = 1 contributo; predecessori di una progressione restano contati.
- [D] Incapacità totale dei metodi volontari → PWR operativo volontario = 0 (strutturale invariato) (IX.1.4, IX.12.9).
- [D] **Stati del valore**: numero ≥ 0, `0` (determinato), `ND` (mancante: PWR parziale = noto + ND, nessuna fascia, nessuna quota, nessun Grado), `NA` (quote con totale 0) (IX.1.5, IX.5.2, IX.7.2 "Completezza").
- [D] Nessuna detrazione da consumo di PF/PS/PM, nessun moltiplicatore PF_cor/PF_max o IP_cor/IP_max (IX.2.1, IX.4.11, IX.12.9).

## 2. PWR intrinseco (IX.3)

```
I = Σ_pilastri c_P + Σ_macro_possedute c_M + Σ sviluppi
c_P(v) = 0 se v<7, altrimenti 3·v                 (STR,COO,TAG,VIT,FAT,INT,EGO,CAR,COG)
c_M(v) = 0 se non posseduta o v<7, altrimenti v    (mezzi punti conservati: 13,5 → 13,5)
```
- [D] Tabella IX.3.2 (7→21/7 … 18→54/18), max 9×54 = 486. Superare 18 richiede regola espressa.
- [D] Δ dopo uno sviluppo: ricalcolo e differenza (6→7: +21 Pilastro, +7 Macro; oltre: +3 / +1).
- [D] PF/PM/AP/PS di base **già inclusi** nei Pilastri; CAP, Target, soglie non sono addendi.
- [D] Matrice IX.3.3 (`pwr_rules.intrinsic.contribution_matrix_IX_3_3`): ogni Grado di Talento I–V, Sub-Talento I–VIII, Incantesimo I–V, Sub-Incantesimo I–VIII = 5; S, H, CR assegnate = 5 ciascuna; incremento Erudizione = 5; bonus autonomo di Sotto-Architettura/Scuola = 5 (salvo criterio specifico); aumento diretto di PF/PM/AP/PS = 1 per **punto effettivo** (dopo tetti); concessione non assegnata = 0; passivi/trasversali = valore del profilo (altrimenti ND).
  - Linea principale I–V = 25; linea locale I–VIII = 40; insieme 65. Più linee locali sulla stessa madre: madre contata una volta.
  - Accesso nominativo (sblocco Sub-Competenza) = 0 autonomo (IX.3.5).
  - Erudizione: Strutturale = capacità×5; Operativa = usi correnti×5, 0 se nessuna destinazione utilizzabile (IX.3.7).
  - Un beneficio di Sotto-Architettura che concede S/CR/Grado conta l'elemento concesso, non +5 aggiuntivi (IX.3.8).
- [D] Precisione (IX.3.2): verifica soglia → contributo → `floor_to_0.5` del solo contributo con frazione ≠ .5 → somma; nessun arrotondamento intermedio dei parametri di gioco.
- [D] Tariffa concessioni straordinarie (pianificazione premi, **non** PWR): `ref(v) = v + max(0, v−10)` con v valore raggiunto (tabella 8..18). R/G nominale 5.

## 3. PWR equipaggiamento (IX.4)

```
PWR_oggetto = PWR_base + Σ proprietà_aggiuntive         (≤ 5 proprietà; standard = 5 ciascuna)
PWR_base   = soglia del Gate d'impiego  (più Gate simultanei → max; modalità alternative → quella selezionata;
             nessun Gate → valore dedicato del profilo, altrimenti ND)
E = Σ contributi degli oggetti/sistemi selezionati nella configurazione
```
- [D] Gate di fabbricazione/riparazione non contano. Danno, PA, PEN, mani, Integrità del modello non danno +5.
- [D] Set d'armatura (8 pezzi) = 1 unità; accessori 3 anelli / 2 collane / 2 bracciali; kit = somma contenuti; supporto che soddisfa solo un requisito = 0 proprio.
- [D] Copie di riserva non raddoppiano; consumabili/cariche determinano disponibilità, non moltiplicano; Integrità: funzione disponibile = valore pieno, indisponibile = 0 (Operativa).
- [D] Mezzi: unità di dotazione; Gate di conduzione ≠ PWR della creatura/mezzo; istanza condivisa contata una volta nel gruppo.

## 4. Totale, quote, fasce (IX.5)

```
PWR = I + E
qI = I/PWR·100 ; qE = E/PWR·100           (solo se PWR>0 e completo; PWR=0 → NA ; ND → ND)
display: qI arrotondata al centesimo, qE = 100 − qI_visualizzata (più decimali se una quota positiva sparirebbe)
Fascia: I[0,20) II[20,40) III[40,80) IV[80,160) V[160,320) VI[320,640) VII[640,1280) VIII[1280,∞)
```
- [D] Soglia esatta → fascia superiore. Totale con ND → nessuna fascia. La fascia non concede nulla (IX.8.5).

## 5. Definizioni GDR (IX.10)

- Catalogo: 61 definizioni in 5 ambiti (13 combattimento, 12 per indagine/relazione/tecnica/spedizione) + 25 profili composti (`definitions_gdr.json`). Il manuale non dichiara il conteggio.
- [D] Max **2** definizioni per elemento e per profilo complessivo (tutti gli ambiti insieme); nome composto che riunisce due funzioni occupa 2 posizioni; sinonimi/qualificatori non occupano posizioni.
- [D] Tabella IX.10.2: 0 funzioni (valutazione completa) → "Nessuna definizione"; 1; 2; >2 → selezione delle 2 più rappresentative [G]; dati insufficienti → ND/provvisoria.
- [D] Posizioni: primaria/secondaria/coprimaria; stati: Disponibile/Condizionata/Sospesa; "Nessun ruolo operativo"; "vocazione" separata.
- [G] La scelta delle 2 più rappresentative e la priorità (IX.10.4) sono giudizio. Profondità (Efficacia/Affidabilità/Sostenibilità/Alternative) è descrittiva, non numerica.
- Le definizioni **non modificano** PWR, Target, effetti. Per i nemici restano segrete (IX.10.9).

## 6. Confronto e Gradi d'Incontro (IX.11, XII.4–XII.6)

```
Q = Σ p_PG,i / n          (n ∈ [2,6], solo PG)
G = n·Q + A               (A = alleati autonomi + fonti comuni residue; presenze controllate NON in A)
T = Σ PWR operativo degli ostili autonomi presenti nella fase + fonti autonome ostili condivise
ρ = T / G  (G>0, non arrotondato, Fraction)
Grado: 01 [0,0.25) ; g=2..15: [0.25+0.1(g−2), 0.35+0.1(g−2)) ; 16 [1.65,∞)   — soglia esatta → Grado superiore
nominali ρn: 0.20, 0.30 … 1.70  (Grado 01 = 0.20, non centro dell'intervallo)
T_nom = ρn·G = ρn·n·Q + ρn·A    (matrice IX.11.6 = n·ρn·Q ; tabella IX.11.8 = Q 50)
```
- Casi speciali [D]: G>0,T=0 quantificabile → Grado 01; G=0 → nessun Grado (mai 16 automatico); ND in G o T → nessun Grado definitivo; nessuna opposizione quantificabile → valutazione per requisiti.
- ρ > 1,75 → Grado 16 con annotazione "oltre il campo nominale".
- Il Grado non modifica statistiche, non è probabilità di vittoria; numero di PG non scala i nemici (IX.11.11, XII.3.3).
- Procedura (IX.11.14 / XII.5.1) [D salvo pertinenza]: 1) contributi operativi pertinenti dei PG [G: selezione "pertinente allo scenario"]; 2) +A una volta; 3) G; 4) Grado desiderato; 5) T_nom; 6) scegliere record reali; 7) T effettivo; 8) ρ; 9) Grado effettivo; 10) pannello qualitativo [G]. Registrare budget, T, scostamento, ρ, Grado effettivo (XII.6.3, XII.6.6).
- PWR pertinente allo scenario: `PWR_s = I_s + E_s`; unità indivisibile conserva il peso se sostiene ≥1 funzione pertinente; ambiti multipli: unione delle fonti, non somma (IX.11.10).
- Gruppo lato PG: `PWR_gruppo = Σ p_i + C` con fonti comuni una volta.
- **Multifase** (XII.12): per fase `T_f`, `ρ_f = T_f/G_f`, Grado di fase; fasi non sommate; registrare massimo T simultaneo; premio unico con il **maggiore Grado previsto** fra le fasi.

## 7. Creature: contratto numerico e PWR nativo (XII.3, XII.6.4)

Ordine Pilastri: STR/COO/TAG/VIT/FAT/INT/EGO/CAR/COG. Parametri derivati con le scale di Cap. II (verificati su 156 corpi + 10 PNG, 0 errori):
```
PF  = scalaPF((STR+VIT+TAG)/2) + bonusPF   ≤60      PS = scalaPS((EGO+CAR)/2) ≤30
PM  = scalaPM(FAT/2+2) ≤25                           AP = scalaAP((COG+INT+COO)/8) + bonusAP ≤15
Ini = ⌊(COG+COO)/2⌋   Mov = ⌊(COO+TAG)/4+2⌋ m   Vs = 1+⌊(COO+VIT)/4⌋ km/h   Visione = ⌊(INT+COG)/2+1⌋ m
PP  = ⌊(INT+CAR+EGO+COG)/4⌋   SPELL = ⌊(FAT+INT+EGO+COG)/8⌋   Carico = ⌊STR·TAG/4+15⌋ kg
lookup scala: fascia che inizia alla soglia ≤ indice (indice esatto → nuova fascia)
```
PWR del corpo integro di riferimento (XII.6.4) — **riprodotto esattamente su 156/156 corpi**:
```
noto    = Σ c_P + Σ c_M + bonusPF_effettivo + bonusAP_effettivo
offesa  = floor½( 4 · E[netto(lordo, PA=1, PEN)] / AP_attacco )        (s=1 se ≥3 impieghi: proiettili ≥3)
PA_nat  = floor½( 4 · PA_nativa )
facoltà = Σ floor½( coeff · s )   s = min(1, ⌊PM_cor / costoPM⌋ / 3); passiva disponibile s=1;
          one-shot (F01, F11) coeff 2/3 fisso → 0,5; 0 dopo l'uso o se quorum/AP/organo mancano;
          alternative stessa funzione (F01 vs F11): solo il maggiore
I = noto + offesa + PA_nat + facoltà ;  E = 0 salvo dotazione ; PWR = I + E
netto(g, PA, PEN) = g − min(max(0,PA−PEN), ⌊g/2⌋)    (per esito, poi media)
```
Coefficienti NAT (`bestiary_nat.json`): F01 2/3 one-shot; F02 (2/3)·s; F03 4s; F04 4s; F05 2s; F06/F07/F08 2; F09 6; F10 1s; F11 2/3 one-shot; F12 2s; F13 2s; F14 6.
- Boss Singoli: fase II la prima volta che `0 < PF_cor ≤ ⌊PF_max/2⌋`; irreversibile; sostituisce solo il dado di danno; niente cure/AP/azioni; PWR fase II = ricalcolo con il nuovo danno (es. B01 568→571). Se l'evento porta a 0 PF → nessuna fase II.
- OST-B10 (Gruppo): fase II alla prima neutralizzazione di un membro; PWR = somma superstiti (F11 rimossa se quorum perso o già usata).
- Gruppi: PWR = Σ membri (nessun moltiplicatore); AP/PM/munizioni non condivisi; F11 sul Portavoce, quorum 2 entro 6 m, 2 AP + 4 PM, 1/istanza; Portavoce neutralizzato → facoltà non trasferite.

## 8. Economia azioni degli avversari (XII.7–XII.8) [D]

- 1 Iniziativa, 1 turno, budget AP proprio; AP iniziali concessi una volta (reazione prima del primo turno consuma); max **3 azioni offensive per ciclo**; Schivata/Parata 1 AP; prove imposte 0 AP.
- Colpo naturale M-5: 1 m, 1 bersaglio, Contundente. Proiezione naturale M-29: 12 m, Perforante, 9 proiettili, nessuna rigenerazione; AP pagati prima, proiettile consumato al rilascio.
- Colpi massimi = Σ min(3, ⌊AP_corpo/AP_attacco⌋).
- Danno: PA_eff = max(0, PA−PEN); assorbimento = min(PA_eff, ⌊lordo/2⌋); poi Resistenze/Vulnerabilità/Immunità del record. Matrice XII.8.4 e probabilità XII.8.5 (Attacco vs Difesa pagata, 216×216, gerarchia I.3, stallo → Difensore) verificate.
- 0 PF → Incoscienza/Instabilità (VI) anche per corpi "minerali"; una fase successiva non riattiva un corpo a 0 PF.

## 9. Ricompense (XII.15, XII.9.7, XII.14.7)

```
PExp_per_PG = 40 · (B + ⌊(g−1)/4⌋)     B: Singolo 1, Gruppo 2, Mini Boss 4, Boss 8 ; composizioni miste: B massimo una sola volta
g = Grado effettivo (multifase: Grado massimo previsto fra le fasi)
```
- Una volta per istanza ENC; ogni PG partecipante riceve l'intero premio; vittoria alternativa = stesso premio; cambiare luogo/fase non crea nuova istanza; premio dichiarato prima dell'incontro.
- Scarti: 1 resa per tipologia (anche Gruppi), q ∈ [1,8] unità da 10 g Q1; ACT-SCART-XII-01: sorgente inerte, 2 mani, 10 min, prova M-25 base 6, 1 tentativo; Successo/Equal/Critico → q, Fallimento/Fumble → perso.
- Campagna Lunga: 55 sessioni, 20.000 PExp: 48 Singoli×80 + 33 Gruppi×160 + 16 MB×240 + 10 Boss×400 = 16.960 + 3.040 Dossier.

## 10. Catalogo (XII.14)

- 10 PNG neutri (VI.16.7, `pwr_rules.png_neutral_*`), 40 Singoli, 20 Gruppi (89 membri), 10 Mini Boss (8 Singoli + MB09 3 membri + MB10 4 membri), 10 Boss (9 Singoli + B10 3 membri) = **80 tipologie, 156 corpi**; 14 NAT; 80 SCART.
- 80 configurazioni di riferimento XII.15.3 (n=2..6 × riferimento 01..16) con Q=50, A=0 (`bestiary_compositions.reference_configurations`).

## 11. Adattatore (IX.13)

`I_a = Σ_{u∈U_I} w_a(u)`, `E_a = Σ_{u∈U_E} w_a(u)`, `PWR_a = I_a+E_a`; pesi ≥0; ρ invariante per riscalatura uniforme k>0; soglie in PWR da riscalare. Specifica minima: identità/versione, perimetro, configurazione, letture, attribuzione, unità, pesi, precisione, tempo/risorse, funzioni, gruppi, scale, completezza, verifica (IX.13.3).

## 12. Politiche di default suggerite per il videogioco (non nel manuale)

1. "PWR pertinente" = PWR operativo completo (nessuna selezione per scenario) salvo flag di scenario esplicito.
2. Q di riferimento = Q reale del party (mai 50).
3. Selezione delle 2 Definizioni GDR: ordinamento per contributo PWR delle fonti che le sostengono (tie-break alfabetico) – da approvare.
