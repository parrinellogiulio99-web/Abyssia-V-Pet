# Cap. VIII – Equipaggiamento, economia, lavorazioni, trasporti – specifica d'implementazione

Fonte: LB1, Sezione 04 (righe 1–2971). Dati macchina in `data/*.json` (prodotti da `parse_cap08.py`), verifiche in `checks.py`.
Legenda: **[D]** deterministico; **[G]** lasciato alla Guida/narrativo. "µ" = microcredito (0,01 Cr). "q" = quantità di un componente.

## 0. Modello dati comune (VIII.1.1)
- Ogni esemplare: `model_id`, `instance_id`, `qty`, `location ∈ {portato, indossato, deposto, installato, stivato}`, `ip_cur`, scorte, contenuti. Prezzo/massa = unità nuova completa; contenuti pesati a parte. «—» = non applicabile; ND = dato mancante.
- RCF/RIP/DIS sono procedure sul medesimo esemplare (non copie).
- Accessori indossabili: max **3 anelli, 2 collane, 2 bracciali** (ordinari+incantati insieme). Scudo = 1 mano, non posizione accessoria (VIII.1.2).
- Modalità: prima dell'azione si dichiara una modalità completa (Macro, requisiti, mani, costo, danno, portata) (VIII.1.3).
- PWR: base = Gate d'impiego (armi, armature serie, mezzi 002–011), dedicata per gli altri (valori nei record); proprietà aggiuntive 0 salvo DEV-TRM-03 (+5). Contributo effettivo → Cap. IX.

## 1. Armi (VIII.2) – `weapons.json`
- 26 categorie × 8 professionali (Gate CAP 11..18) + 51 comuni (Gate 9/10; CAT-M01 ha solo WM-02 a Gate 9) + WM-01 Randello = **260**. Tutte **6 IP**.
- Record = profilo di categoria (Macro→ambito, mani, AP, tipo, portata ord/max, munizione, capacità, caricatore incluso) + voce modello (massa, prezzo, fascia, Gate CAP, Danno, PEN, PWR).
- Danno: valore fisso o pool `nDk` (+ altri dadi); "/" separa modalità: CAT-M07 = 1 mano (M-7, 1 AP, Perforante) / 2 mani (M-4, 2 AP, Tagliente); CAT-F07/F08 = singolo / raffica (PEN uguale). Media esatta `n(k+1)/2` per termine (VI.6.2: 1 e 2 fissi, massimo ≥3 si tira).
- Requisito: Possesso della Macro (eccezione WM-01: senza Possesso valore 6, Gate CAP M-5 9) + `CAP(macro) ≥ Gate`. CAP = (A+B)/2 del nodo (II.1.3).
- Massa = arma scarica con UN caricatore vuoto incluso.
- Regolarità verificate [D]: `prezzo = base_cat × L[Gate]`, L = {9:1, 10:1,3, 11:2, 12:2,4, 13:3, 14:3,8, 15:4,8, 16:6, 17:7,4, 18:9}; Gate fabbricazione = Gate impiego − 1; qualità per Gate (Q1 ≤12, Q2 13–14, Q3 15–16, Q4 17–18); Gate pari = stesso pool del dispari precedente, massa ×0,9.
- Munizioni (VIII.2.29, `ammunition.json`): massa per colpo, prezzo e RCF per **lotto da 10**; PWR 0; niente RIP/DIS. Nei kit si contano colpi singoli (prezzo = lotto/10).
- Caricatori (VIII.2.30): 3 IP (funziona 3..1, 0 non alimenta); munizioni = scorta separata (massa propria). Esempio: WF-PCO-11 0,65 kg + 6×0,012 = 0,722 kg.
- Integrità armi/scudi (VIII.10.1): IP 6–3 normale; 2–1 → −1 al Target delle prove con l'esemplare; 0 → indisponibile.

## 2. Armature e scudi (VIII.3) – `armor.json`
- Set completo = 8 pezzi; massa/IP/PA/PWR del set. Una sola armatura operativa. **Nessuna penalità** a Movimento/Schivata/Target (pesa solo nel carico).
- PA per classe: leggera 1, media 2, pesante 3 (identica in tutte le serie). Serie k=1..: prezzo = base × [1,2; 1,5; 1,9; 2,4; 3; 3,7; 4,5; 5,4], massa = base × (1 − 0,05k).
- Requisiti: ARM-001..003 Gate CAP M-6; serie anche Possesso M-6. Gate perso → pesa, PA 0.
- Vestizione/rimozione (s, fuori combattimento, senza tiro): leggera 60/30, media 180/60, pesante 300/90; interrotta all'inizio di uno scontro, riprende conservando il tempo. PA solo a vestizione completa.
- PA vs IP: 6–3 integra; 2–1 PA−1 (min 0); 0 → PA 0. Assorbimento: VI.6.1 (`PAeff=max(0,PA−PEN)`, `abs=min(PAeff, floor(lordo/2))`).
- Scudi CAT-S01: M-6→Parata, 1 mano, PA passiva 0, nessun bonus al Target; incompatibili con armi a 2 mani o da fuoco (versatile solo a 1 mano). SHD-001: PWR 9, nessun Gate; serie: Possesso M-6 + Gate. Prezzo serie = 12,50 × L[Gate].

## 3. Oggetti (VIII.4) – `items.json`
- OGG-001..100 (100), DEV 12, FOC 2, DOS 1, LAB 1; ostacoli OST-01..04 (non acquistabili); profili improvvisati USE-IMP-01/02 (OGG-049/050, M-5, senza Parata).
- Consumo: massa residua proporzionale alla quantità; batterie trasferite conservano la frazione: `ore_residue = autonomia_ricevente × frazione`.
- Riutilizzabili a 3 IP: funzionano 3..1, 0 indisponibile, nessuna penalità d'arma. Consumabili: niente IP, niente RIP/DIS.
- Collegamenti statici (OGG-009..012, 044): capacità = componente più debole (100 kg; spago 5 kg); si somma corpo + beni.
- Catena dinamica REG-ASSIC-01 (VIII.4.10): OGG-063/064/065, 6 IP, PWR 0; contributo 3 (arresto disponibile) / 1 (solo statica) / 0. Arresto: ogni componente ≥3 IP, TAG ≤18, carico entro C, arresto 1 m sotto, ogni arresto −1 IP a ciascun componente (4 arresti da 6 IP). Azioni: DON 2 AP, PREP 2 AP, LINK 1 AP, REL 1 AP (M-25 se incerto).
- Procedure sanitarie (VIII.4.11): SAN-01 (CAP 9, 30 min, OGG-030×1 + OGG-029) +1 PF, 1/4 h per corpo; SAN-02 (Chirurgia CAP 11, 1 h, OGG-030×3 + OGG-031) +2 PF, 1/24 h per corpo. Prova finale M-9; consumabili spesi anche su fallimento.
- Clima (VIII.4.12): P Freddo/Caldo per IP (OGG-066..069), non cumulabili (si usa la P maggiore). Filtro OGG-071: 10 min/L, carica 20 L distinta dagli IP; ricarica = record proprio (M-32 CAP 7, 10 min, CHI×20; Fallimento recupera 10). DIS filtro su 210 g MEC.
- Dispositivi DEV (VIII.4.13): 3 IP, Gate preparazione/ricerca/disinnesco, PWR base = Gate preparazione; TRX-04/05 lanciabili con M-29 CAP 11 (base 11). Procedure complete in VI.9.1.

## 4. Kit (VIII.5) – `kits.json`
- 54 = 13 KIT-F + 25 KIT-BO (+ Dotazione comune BO 6,120 kg / 16,40 Cr inclusa) + 16 KIT-BG. Nessuna massa/IP propri: `massa = Σ`, `prezzo = Σ` (nessuno sconto; verificato su tutti).
- ASM-[kit]: 10 min, nessuna prova, nessun componente extra. Creazione (III.1.9): KIT-BO + KIT-BG + oggetto personale (separato) + denaro Censo; valore dei beni non sottratto.

## 5. Supporti e servizi magici (VIII.6)
- FOC-MAG-01/02 (PWR 0), DOS-MAG-01, LAB-MAG-01 (PWR 1): RCF con M-2; **RIP/DIS specifici** (sostituiscono le formule generali): RIP consuma i componenti in ogni esito; Successo +1 IP, Fallimento 0, Fumble −1 IP; DIS: quantità nominate, Fallimento metà per difetto, Fumble 0.
- Coppie Aliene (INN/CAT-ALI-01..10): 6 IP per parte, PWR fisico 0. Operazioni: M-33 e M-49 (CAP ≥11 entrambe, Lancio I Aliena), due prove entrambe riuscite; RCF-ALI-01 richiede CAP 13 + Lancio III + POST-ELE. Fumble: −1 IP alla parte trattata.
- Listino servizi (economy.json `magic_services`): dose alchemica 10,50; ENCH-W-01/O-02 6/carica; ENCH-A-01 8; ENCH-O-01 4; OBJ-MAG-01 8; SIG-01/02/04 8; SIG-03 10; RIP-ALI-01 7 per parte e IP.

## 6. Carico (VIII.7) [D]
```
C = CaricoBase = floor(STR*TAG/4 + 15) kg  (+ modificatori, es. TAL-P-STR-01 +10)   (II.3.3)
L = Σ masse portate (indossato incluso, senza arrotondare i decimali)
L <= C          -> normale
C < L <= 1,5C   -> COND-007 (Vs dimezzata; movimento tattico x2, VI.3.5)
L > 1,5C        -> COND-008 (movimento volontario ordinario indisponibile)
LIFT: massa <= 2C, 2 AP (prova M-25 se incerto), mantiene fino al prossimo turno; HOLD 1 AP/turno
PUSH/DRAG: massa <= 2C, 1 AP per <=1 m (non usa Movimento gratuito)
```
Mezzo/cavalcatura: oggetto stivato non pesa su L finché non portato; l'indossato pesa anche sul mezzo col corpo.

## 7. Economia (VIII.8) – `economy.json`
- Unità: 1 Macrocredito = 10 Cr = 100 minicrediti = 1000 µ; **1 µ = 0,01 Cr è l'unità intera**. Tutte le divisioni in µ con floor nel punto indicato.
- Prezzo attuale: `Pµ_att = Pµ*(I+1)/(Imax+1)` (nessun floor anticipato). Rivendita: `floor(Pµ_att/2)` **solo se un mercante accetta** [G]. Kit = somma componenti residui.
- Censi (creazione, una tantum): 5 / 15 / 30 / 60 / 120 / 240 / 480 / 960 Cr.
- Mercati MKT-01..05 con Reputazione minima −4/−2/−1/0/+1; Reputazione −5..+5 per relazione, parte da 0, ±1 per evento significativo [G]. Scorte registrate dalla Guida [G]; nessun rifornimento automatico; nessuno sconto da Censo/Reputazione.
- Transazione: 1 identificare, 2 verificare ID/qty/IP/scorte, 3 prezzo totale in µ, 4 pagare/trasferire, 5 registrare. Negoziazione incerta: metodo IV [G – esito non tabellato].

## 8. Fabbricazione, riparazione, scomposizione (VIII.9) – `components.json`, `recipes.json`
- Componenti CMP (19): unità 10 g salvo ACQ 1 L=1 kg, DEV 100 g, FUM 100 g, CAR 1 L=0,8 kg. Prezzo Q1 per unità (MET/STR/VET/TES/CHI/MIN/ALI 0,01; BAL/MEC 0,02; ELE 0,03; SAN 0,10; ACQ 0,10; DEV 0,50; FUM 0,20; CAR 0,20; ETH/RIT 2; ALC 3; ALI-MAG 5). Moltiplicatore qualità Q1..Q4 = ×1,2,4,8.
- Profili LAV (Macro, postazione POST): MEC M-32, ELE M-33, TES/MAN M-25, CHI M-10, SAN M-9, ALI M-2, M34 M-34, ART-MET/ART-VET M-2, ALC-MAG; LAV-TRA e LAV-ASM senza Macro né prova.
- **Produzione** (VIII.9.4):
```
require: Possesso, accesso ambito, CAP >= Gate_fab, ricetta, postazione, componenti
impegna componenti all'avvio; tempo non combattivo (frazionabile)
prova unica: Target = valore operativo Macro (+ modificatori Cap. I)
Successo/Equal/Critico -> result_qty esemplari a IP max; scarto = input - massa risultato
Fallimento -> 0 prodotti; recupera floor(q/2) per componente (stessa qualità)
Fumble     -> 0 prodotti, 0 componenti funzionali (resto = scarto)
Bilancio: Σ q*massa_unità - scarto = result_qty*massa_prodotto   (verificato su 441/441 + RCF-ALI-01)
```
- **Riparazione** RIP-[ID] (VIII.9.5): `Gate = max(7, Gfab−2)`, `qRIP = max(1, floor(q/Imax))` per componente alla qualità del modello, `tRIP = max(5, floor(tprod/(4*Imax)))` min. Successo/Equal/Critico +1 IP; Fallimento recupera floor(qRIP/2); Fumble nulla. Servizio acquistato: componenti + `max(1, floor(Pµ/(3*Imax)))` µ. Oggetti a 0 IP riparabili se completi.
- **Scomposizione** DIS-[ID] (VIII.9.6): Gate GRIP, `t = max(5, floor(tprod/4))`, `R = floor(Mg*(I+1)/(20*(Imax+1)))` unità da 10 g; ripartizione proporzionale alle quantità di produzione con floor, resto nell'ordine dei componenti; qualità `max(1, Q−1)`; Fallimento floor(R/2), Fumble 0. Dispositivi: solo MET/MEC/ELE presenti, DEV/FUM → scarto. Niente DIS per oggetti senza IP, cibo, munizioni, consumabili.
```
def dis_split(R, comps):           # comps = [(code, q)] in ordine ricetta, solo famiglie recuperabili
    Q = sum(q for _, q in comps)
    out = [(c, R*q//Q) for c, q in comps]
    rest = R - sum(n for _, n in out)
    i = 0
    while rest > 0: out[i] = (out[i][0], out[i][1]+1); rest -= 1; i = (i+1) % len(out)
    return out
```

## 9. Integrità, ricerca, recupero (VIII.10)
- Soglie IP: armi/scudi (vedi §1), armature (§2), strumenti con IP: funzionano 1..Max. Perdite IP solo da eventi espressi (Fumble VI.6.6).
- Ricerca ordinaria: zona, 10 min; se incerta prova M-14 (Percezione e Allerta); Successo/Equal/Critico trovano lo stock assegnato [G: stock della zona]; niente ripetizione senza nuovi elementi. Acquisire un lotto = 1 AP in scansione tattica.

## 10. Mezzi (VIII.11) – `vehicles.json`
- 12 VCL: massa, IP (6/8/12), prezzo, Gate conduzione (M-35), Possesso, sagoma, posti (incluso conducente), portata, volume, traino, prestazioni (velocità sostenuta, manovra, consumo, serbatoio).
- Velocità effettiva: `v = v_profilo × fondo × fattore_IP × fattore_traino`; fondo regolare 1, difficile 3/4, molto difficile 1/2, impraticabile 0. Traino VCL-012: ×3/4 una volta sola (velocità e manovra), consumo ×5/4 per VCL-006..008.
- Autonomia `100F/c` km; consumo per d km `d*c/100` L (frazioni conservate); ogni ora a motore fermo = consumo per 10 km; carburante 0,8 kg/L; rifornimento 1 min/L (in combattimento 2 AP per ≤1 L predisposto).
- Fascia IP: `I > floor(Imax/3)` normale; `1..floor(Imax/3)` velocità e manovra ×1/2, −1 Target conduzione; 0 fuori servizio.
- Manutenzione: debito a 200 km di servizio; −1 IP per ogni blocco completo di 50 km oltre; manutenzione 30 min, OGG-035, Possesso M-32, CAP 7, `max(1, floor(q/100))` unità Q1 per componente; azzera distanza e debito.
- Economia: noleggio 24 h `floor(Pµ/50)`; deposito P/4; servizio manutenzione `floor(Pµ/200)`.
- Servizi di trasporto: SRV-TR-01 0,02 Cr/persona-km, 02 0,03, 03 0,10, 04 0,05 Cr per 100 kg-km; solo il totale finale floor in µ.
- Durata tratto `d/v` ore senza arrotondamento; rotta incerta → M-11 con diramazione d'errore dichiarata [G].

## 11. Cavalcature e finimenti (VIII.12) – `mounts_gear.json`
- CAV-001..005 prezzi 30/60/90/120/180 Cr; corpo (VI.16.9): C = massa corporea/4 (62,5/75/100/125/175 kg), T solo CAV-003 (250) e CAV-005 (500). Montata: C comprende cavaliere+beni+finimenti+bagagli; niente fascia 1,5C.
- VCL-012 trainato da CAV: merci max `min(250, T−80)`.
- FIN-001..004 (3 IP, PA 0, PWR 1): briglia 0,5 kg/4 Cr (60/30 s), sella 4/12 (180/60 s), basto 3/8 (180/60 s), tiro 5/15 (300/120 s; solo CAV-003/005). Sella e basto non insieme.
- BAR-001 (6 kg, 30 Cr, PA 1/0/0 per IP 6–3/2–1/0, PWR 7, 300/120 s), BAR-002 (12 kg, 60 Cr, PA 2/1/0, PWR 10, 600/180 s); una sola BAR per animale; massa dentro C.

## 12. Ordine di risoluzione riassunto
1. Verifica requisiti (Possesso, ambito, CAP ≥ Gate, mani, accessibilità, IP>0) → 2. dichiarazione modalità → 3. pagamento costi (AP/componenti/tempo) all'avvio → 4. prova unica (se incerta) → 5. esito (Successo/Equal/Critico identici per resa) → 6. aggiornamento inventario, masse, IP, scorte, µ (floor solo nel punto prescritto).
