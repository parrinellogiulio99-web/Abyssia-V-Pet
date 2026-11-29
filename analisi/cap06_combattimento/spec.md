# Capitolo VI – Combattimento: specifica per l'implementazione (LB1)

Fonte: `txtA/3D6_ABYSSIS_Sezione_02_Capitoli_V_VI.txt` righe 10589–12793. Riferimenti fra parentesi quadre: [VI.x.y].
Dati macchina: `data/actions.json` (73 procedure + 8 metodi delle presenze), `data/combat_tables.json`, `data/conditions_combat.json` (15 COND + 9 fonti), `data/allies_catalog.json` (VI.16), `data/hit_probability_grid.json` (DERIVATO, enumerazione esatta).
Legenda: **[D]** deterministico; **[G]** lasciato alla Guida (serve una politica del motore); **[R]** rinvio ad altro capitolo.
Motore delle prove (I.2–I.3) presupposto: R = somma dei 3 dadi conservati; Critico R∈CR (default {3}); Fumble R=18; Successo R<T; Equal R=T (riesce); Fallimento R>T; gerarchia Crit > SuccAut > Succ > Equal > Fall > FallAut > Fumble; a pari categoria MdS maggiore (Crit: max(0,T−R)), poi R minore; altrimenti stallo.

---------------------------------------------------------------------------------------------------
## 0. Mappa Macro → Target (da quali M-xx derivano i Target)

T = TBase + ΣΔT (I.1.4). TBase = valore operativo della Macro/SC (II.1.5, IV). Uso generale senza Possesso (IV.1.3): TBase = 6; per creature del catalogo TBase = min(6, CAP attuale) conservando i mezzi punti [VI.16.1]. Nessun minimo/massimo universale di T.

| Procedura | Attaccante / attore | Difensore / opposizione | Rif. |
|---|---|---|---|
| Arma a una mano | **M-7** (+SC categoria) | Parata **M-6** o Schivata **M-31** | VI.5.1, VI.4.2 |
| Arma a due mani | **M-4** (spada lunga: Macro dell'assetto) | M-6 / M-31 | VI.5.1 |
| Improvvisate (WM-01), mani nude non marziali REF-NU | **M-5** | M-6 (Parata a mani nude vs lame/proiettili: tecnica specifica) / M-31 | VI.5.1 |
| Tecniche marziali | **M-28** (solo record di V) | M-6 / M-31 | VI.5.1 |
| Lancio, archi, balestre, dispositivi lanciati | **M-29** | Schivata M-31; Parata solo con scudo ammesso | VI.4.4, VI.9.1 |
| Armi da fuoco, raffica | **M-27** | solo Schivata **M-31** | VI.4.4, VI.5.2 |
| Presa | **M-8 → Presa** | Difesa ordinaria lecita (M-6/M-31) | VI.7.3 |
| Atterramento / Spintone | **M-8** | prova imposta **M-8 → Resistenza all'atterramento** (0 AP, sostituisce la Difesa) | VI.7.2 |
| Svincolamento | **M-8 → Svincolamento** | prova imposta **M-8 → Presa** del controllore (ACT-M8-PRESA-OPP) | VI.7.4 |
| Attacco autonomo di dispositivo DEV-TRM-03/04 | Target del dispositivo (non la Macro dell'installatore) | Difese VI.4 | VI.9.1 |
| Esplosione | (lancio M-29 o trigger) | Schivata M-31 come **prova propria non contrapposta** | VI.6.4 |
| Presenze FAM/EVO | **M-5** (attacco nativo) | M-31; Parata M-6 solo EVO | VI.12.5, VI.16.1 |
| Cavalcature | calcio **M-5** | M-31 | VI.16.9.1 |
| Magia | record di VII | contrapposta / imposta / prova propria secondo record | VI.10.2 |
| Furtività / ricerca | M-30 (Movimento furtivo, Occultamento) | M-14 (Vigilanza, Reattività) | VI.1.4, VI.3.7, VI.8.3 |
| Altri | Atterraggio controllato M-26; Tenuta appoggio/Inciampo/LAC-01 M-26 Equilibrio; Paura e stress M-39; veleno M-3; STN-01 M-20; soccorso M-9; conduzione mezzi M-35; conduzione animali M-43 | | |

Modificatori al Target dell'attaccante (tutti "stessa funzione" se modificano lo stesso Target ⇒ si applica **solo la penalità peggiore e il bonus maggiore**, I.1.5 + XIV.3.1; unica somma espressa: distanza+copertura p=r+c [VI.8.2]):
- distanza: ≤R 0; R<d≤M −2; >M indisponibile [VI.5.2]; copertura COV −1/−2/−3, totale indisponibile [VI.8.1];
- Prono attaccante −1 (attacchi fisici); bersaglio Prono +1 mischia / −1 distanza [VI.7.1];
- Stordimento −2 (azioni volontarie) [VI.9.3]; Paura −2 (solo contro la fonte) [VI.9.4]; Sovraccarico psichico −2 (M-12–24, M-37–53, Lanci) [VI.9.7];
- Sovraccarico COND-007 −2 a M-1, M-26, M-31, M-30 furtivo (NON attacchi/Parata) [VI.3.5];
- tiro a distanza dopo movimento della cavalcatura nel round −1 [VI.13.4]; tiro da mezzo: manovra −1, crociera −2 [VI.14.4];
- difesa: Schivata da Prono −1; Sovraccarico −2 alla Schivata (M-31).
- Copertura NON modifica il Target del Difensore, PA, PEN, danno [VI.8.1].

---------------------------------------------------------------------------------------------------
## 1. Stato per soggetto (registro tattico VI.15.6, A24)

```
Combatant:
  id, regime ∈ {autonomo, presenza_controllata, dispositivo}, controller_id?, source?
  initiative, entry_round, aware, surprised(bool), first_budget_used(bool)
  ap_budget (Massimo da II.2.5-6), ap_left, offensive_used ∈ 0..3, turns_taken
  nominal_left (solo presenze), link_ok
  pf, pf_max, ps, pm, ip (strutture/oggetti)
  pos(x,y,z), posture ∈ {eretto, prono}, support (appoggio/sella/mezzo/arrampicata/galleggiamento)
  G_left (mov. gratuito), P_left (metri acquistati, scade a fine turno), R_run (credito corsa), K (diagonali nel round)
  hands[], weapons(ready, loaded, chamber), ammo, devices, grapple{controller|held}
  conditions{COND-xxx: {source, counter, next_due, pulses_left, refractory_until}}
  apnea{units, partial_s}, instability, stealth_results{observer:result}, knowledge{...}
```

---------------------------------------------------------------------------------------------------
## 2. Ingresso nel combattimento [VI.1]

1. [G] La Guida avvia la scansione tattica quando ordine/reazioni contano. Round = 6 s; un turno ordinario per partecipante per round; turni extra solo con autorizzazione espressa.
2. Passaggio narrativo→tattico conserva posizione, risorse, movimento consumato, munizioni, condizioni, durate (I.5.2); **si annotano le spese AP anteriori al primo turno** (vanno a carico del primo budget).
3. **Sorpresa** [VI.1.3] per ciascuno, prima del primo budget: [G] in base a informazioni, avvisi, Visione/Lux/PP (II.4). Se il riconoscimento è incerto contro una M-30 attiva: per ogni osservatore capace **una** prova imposta M-14 → Reattività (0 AP, uso generale) contrapposta al risultato di Furtività già tirato (stallo generico I.3) [VI.1.4]:
   - Reattività riuscita e prevalente → consapevole; Furtività riuscita e prevalente → non riconosce via quel segnale; doppio fallimento/parità → solo fatti palesi/informazioni precedenti.
   - nessuna informazione valida ⇒ `surprised = True`. Effetti: −1 AP sul primo budget (min 0), nessuna reazione prima dell'inizio del proprio primo turno; Iniziativa e risoluzione degli attacchi invariate. Avviso successivo non annulla riduzione/blocco.
4. **Iniziativa** [VI.1.2]: passiva (II.3.1 floor((COG+COO)/2) + modificatori); ordine decrescente. Parità: [G] la Guida fissa una volta l'ordine relativo (vedi issues VI-02). Variazione dell'Iniziativa: riordino **all'inizio del round successivo**; nessun secondo turno nel round.
5. **Ingresso tardivo**: primo turno ordinario dal round successivo; inserito nell'ordine con la sua Iniziativa; prima del primo turno può usare il primo budget per reazioni ammesse (se non sorpreso).

---------------------------------------------------------------------------------------------------
## 3. Ciclo round/turno e economia AP [VI.2, VI.3.2, VI.15.5]

```
on_enter(c):
    c.ap_left = c.ap_budget          # primo budget, unico; disponibile subito per reazioni ammesse
    c.offensive_used = 0; c.turns_taken = 0

start_round(r):
    reorder_if_initiative_changed()
    for c in all: c.G_left = free_move(c) (autonomi); c.K = 0      # G e K per round
    # presenze controllate: G si rinnova al rinnovo AP del controllore (VI.12.3)

start_turn(c):
    if c.turns_taken == 0:
        c.ap_left = max(0, c.ap_budget - (1 if c.surprised else 0) - spent_before_first_turn)   # VI.2.1
        # quota offensiva: conta anche le offensive dichiarate prima del primo turno (NON azzerata)
    else:
        c.ap_left = c.ap_budget       # residui scartati, nessun debito/accumulo
        c.offensive_used = 0
        for p in presences_of(c): p.nominal_left = p.nominal_max   # rinnovo insieme al controllore
    c.turns_taken += 1
    pay_maintenances(c)   # dopo il rinnovo, prima di altre azioni: ACT-M8-PRESA-MNT, ACT-M1-CLIMB-MNT, ACT-M1-SWIM-MNT
                          # mancato pagamento ⇒ la Presa termina / il sostegno cessa (caduta, perdita galleggiamento)
    if incapacitated(c): skip voluntary actions (COND-001)
    loop: declare action → legality (prima del pagamento) → pay (tutti gli AP: costo positivo richiede ap_left ≥ costo) → resolve

end_turn(c):
    c.P_left = 0; c.R_run = 0                       # metri acquistati e credito corsa scadono senza rimborso
    end_of_turn_timers(c):                           # nell'ordine di calendario (XIV.2.3)
        Emorragia: pulsazione se dovuta (prima alla fine del turno successivo all'applicazione) [VI.9.2]
        Stordimento: termina alla fine del "prossimo turno" (se applicato durante il proprio turno, alla sua fine) [VI.9.3]
        Paura: riprova M-39 alla fine di ogni proprio turno successivo all'applicazione [VI.9.4]

end_round(r):
    for c Instabile and not Stabilizzato: if r > c.instability_round_applied: c.instability -= 1 → 0 ⇒ COND-004 Morto
    timers in secondi (apnea, veleno, Paura 1 min, FNT) avanzano di 6 s sul calendario unico
```
Regole chiave:
- Il semplice cambio di round **non** rinnova gli AP; AP e quota offensiva si rinnovano per **proprio turno**; G e K per **round** [VI.2.4, VI.3.2].
- Ricalcolo del budget (II.2.6): se diminuisce, `ap_left = min(ap_left, nuovo)`; se aumenta, il consumato resta consumato. Un effetto che cambia AP deve dichiarare quantità, finestra, durata, limiti [VI.2.1]. Corruzione: il budget ricalcolato vale dal rinnovo [VI.10.3].
- **Quota offensiva** [VI.2.4]: max 3 per ciclo AP (dall'inizio di un proprio turno al rinnovo successivo), indipendente da Grado/AP/mani/armi. Conta 1: ogni Attacco fisico, Lancio ostile, manovra contro non consenziente, comando che risolve subito un attacco di una propria emanazione, reazione offensiva autorizzata, lancio/posa di dispositivo come attacco. Un'area/raffica/pool = 1. Si consuma al pagamento (anche Fallimento, Fumble, interruzione dopo il pagamento); una dichiarazione respinta prima del pagamento non consuma. Non contano: Difese, prove imposte, movimento, ricarica, cure, studio, supporto consenziente, danni periodici, trigger di dispositivi autonomi.
- **Reazioni** [VI.2.3]: fuori turno solo se un record le autorizza (trigger, finestra, bersaglio, requisiti, costo, effetto); AP residui da soli non bastano. **Prove imposte**: 0 AP, anche a budget esaurito; Incoscienza solo se il metodo lo ammette.
- Attività generale semplice: 1 AP [VI.2.2]. Assistenza: contributo 1 AP (se manca costo specifico) nel turno dell'aiutante; con ≥1 aiutante idoneo +1 complessivo alla prova principale [VI.2.5].
- Interruzioni, rimborsi, consumabili: I.5.3. Munizione/esemplare rilasciato dopo il pagamento e prima della prova; interruzione prima del rilascio la conserva [VI.5.2].

---------------------------------------------------------------------------------------------------
## 4. Movimento [VI.3]

Griglia 1 m; un soggetto ordinario occupa una casella; attraversare alleato consenziente ok (finire in casella libera); avversario: manovra autorizzata. Diagonale (x,y)→(x+sx,y+sy) lecita se almeno una laterale (x+sx,y),(x,y+sy) è attraversabile; due bloccate la vietano [VI.3.1]. Nessun attacco d'opportunità né costo di disingaggio [VI.7.4].

```
step_cost(c, step, cell_to, method):
    if step.diagonal: base = 1 if c.K % 2 == 0 else 2;  c.K += 1     # K per round, continua fra ortogonali/terreni
    else:             base = 1
    m = base
    if method == FURTIVO or method == NUOTO: m *= 2                     # costo base ×2
    if method in TERRESTRI:
        if c.posture == PRONO: m *= 2
        if difficult(cell_to): m *= 2                                    # cause multiple della stessa classe: un solo fattore
    if COND_007(c): m *= 2                                               # carico, una volta
    return m       # COND-008 ⇒ movimento volontario ordinario indisponibile
finance(c, C):   # prima del passo, integralmente
    use R_run (corsa) → G_left → P_left; E = max(0, C - G - P); pay ceil(E/2) AP (1 AP = fino a 2 m), P += 2*AP
```
- Costo cumulativo N diagonali = floor(3N/2); nuove N dopo K: floor(3(K+N)/2) − floor(3K/2) [VI.3.2]. Distanza convenzionale (misura, non consuma K) = max(dx,dy)+floor(min/2) [VI.3.3] (verificata = costo minimo del percorso libero).
- Tabella terreno [VI.3.3]: ortogonale 1/2; diagonale dispari 1/2; pari 2/4. Prono+difficile ×4.
- Acquisto [VI.3.4]: E 0→0 AP; 1–2→1; 3–4→2; 5–6→3 (residuo utilizzabile nello stesso turno, scade a fine turno).
- **Correre** ACT-M1-RUN-01, 1 AP, M-1: fase rettilinea, eretto; prova solo se incerta; riuscita ⇒ R_run = 4 m consumati per primi; chiusura fase (arrivo/arresto/azione/cambio metodo/fine turno) azzera R_run; comprare metri prolunga la fase senza nuovo R; nuova fase = nuova azione. Fallimento: niente R. [VI.3.6]
- **Tratto furtivo** ACT-M30-FUR-01, 1 AP: un risultato M-30 per il tratto; non dà metri; passo = base×2 poi fattori; termina l'Occultamento precedente. Ogni osservatore con primo segnale incerto: ACT-M14-FUR-RES01 (0 AP) contrapposta. Tratto fallito: si può muovere senza effetto furtivo [VI.3.7].
- **Arrampicarsi** ACT-M1-CLIMB-01, 1 AP/fase, due mani: 2 m di G/P per metro verticale (× carico); non usa K né Prono/terreno. Fallimento: fermo all'appoggio; **Fumble: caduta dalla quota iniziale** (VI.8.4–5). Sostegno fino al proprio turno successivo; poi ACT-M1-CLIMB-MNT 1 AP prima delle altre azioni [VI.3.8].
- **Salto in lungo** ACT-M1-JUMP-L01, 1 AP: con rincorsa (≥2 m reali, stessa direzione e turno) floor(CAP_bio_M1/2); da fermo floor(rincorsa/2); CAP_bio_M1 = (STR+VIT)/2 con mezzi punti. Volo finanziato prima dello stacco (fattibilità con distanza convenzionale, consumo coi passi reali e K), carico sì, terreno no. Fallimento/Fumble: si ferma una casella prima (salto di 1 casella: resta), Prono se c'è appoggio, altrimenti caduta; Fumble +2 lordi Contundenti PEN 0 al primo impatto, nello **stesso** pool dell'altezza [VI.3.9].
- **Salto al ripiano** ACT-M1-JUMP-H01, 1 AP: h intero ≤ floor(CAP_bio_M1/8); budget = 2h + passo orizzontale (K), × carico una volta. Fallimento: nessuno stacco; Fumble: Prono alla partenza + impatto 2 Contundente PEN 0 [VI.3.10]. Griglia (CAP 7/8/11/15/16/18): vedi combat_tables.jump.
- **Nuotare** ACT-M1-SWIM-01, 1 AP/fase, una mano libera: passo = base×2, poi carico; niente Prono/terreno/furtivo. Fallimento: nessun passo; Fumble: perde il galleggiamento. ACT-M1-SWIM-MNT 1 AP (dopo il rinnovo) mantiene il galleggiamento [VI.3.11].
- Spintone = movimento forzato: non consuma G/K del bersaglio [VI.7.2]. Stordimento dimezza G: quota residua = max(0, floor(G/2) − già consumati) (XIV.3.2).

---------------------------------------------------------------------------------------------------
## 5. Attacco e Difesa [VI.4]

Costi: attacco normale 1 AP; modalità impegnativa/pesante 2 AP salvo profilo; il costo maggiore non dà bonus [VI.4.1]. Raffica controllata M-27: 2 AP, 3 cartucce, una prova, un bersaglio, una Difesa, un evento di danno col pool raffica, PEN invariata [VI.5.2].

```
resolve_attack(att, tgt, method):
    # 1. legalità PRIMA del pagamento: portata (mischia: profilo; distanza: ≤M), percezione di una porzione del bersaglio,
    #    percorso raggiungibile, copertura ≠ COV-002, munizioni, mani/impugnatura, Gate/Possesso, quota offensiva < 3
    # 2. pagamento
    pay(att, method.ap); att.offensive_used += 1; release_ammo(method)
    # 3. Difesa: dichiarata e pagata DOPO l'attacco e PRIMA dei dadi; max 1 Difesa ordinaria per attacco; 1 AP
    d = None
    if tgt.can_react() and tgt.ap_left >= 1 and legal_defense(tgt, method):   # cosciente, non sorpreso-prima-del-primo-turno,
        d = tgt.policy_choose_defense(method)                                  # mezzo pronto (Parata) / spazio (Schivata)
        if d: pay(tgt, 1)          # resta speso anche se l'attacco fallisce; non si cambia dopo
    # 4. prove
    Ta = TBase(att, method.macro) + anti_stack(mods_att)                          # sez. 0
    oa = roll_outcome(G_net(att), Ta, crit_set(att, method))
    if d: od = roll_outcome(G_net(tgt), TBase(tgt, d.macro) + anti_stack(mods_def), {3})
    hit = success(oa) and (d is None or prevails(oa, od))      # parità persistente ⇒ Difensore
    # automatici: nessun R/MdS; SuccAut perde solo contro Critico; due automatici uguali = stallo ⇒ Difensore
    # 5. usura: Fumble di Attacco o Parata con arma/scudo registrato ⇒ -1 IP all'esemplare DOPO la risoluzione
    if hit: apply_damage(event(method), tgt)   # VI.6 + proprietà espresse del record; Critico: SOLO effetti scritti
```
- `success(o)` ⇔ categoria ∈ {Crit, SuccAut, Succ, Equal}. Un Attacco fallito non colpisce anche se la Difesa fallisce peggio. Senza Difesa: sola prova d'attacco (nessun tiro/T/MdS fittizio) [VI.4.3]. Equal non richiede conferma (I.2.7).
- Legalità difese [VI.4.4]: requisiti comuni (consapevolezza, corpo, reazione, AP). Schivata: attacco diretto percepibile + spazio; non cambia casella. Parata: mezzo ammesso pronto e mani; arma da mischia ⇒ solo colpi diretti di mischia; scudo ⇒ anche frecce/dardi/armi da lancio; **armi da fuoco ⇒ solo Schivata**; minacce ambientali: autorizzazione specifica; raffica: una sola Difesa; Presa: Difesa ordinaria; Atterramento/Spintone: resistenza imposta M-8; esplosioni/cadute/asfissia: procedure proprie; Parata non vale contro dardo immateriale [VI.10.2].
- Probabilità (verificate esattamente, vedi §16 e `hit_probability_grid.json`): es. T12 vs D12 = 42,87%; T15 senza Difesa 95,37%.

---------------------------------------------------------------------------------------------------
## 6. Armi, mani, munizioni [VI.5]

- Scelta di arma/assetto/tipo di danno prima della prova; cambiare assetto = una manipolazione VI-E-GRIP-01. Due armi: attacchi e costi distinti, nessun colpo gratuito.
- REF-NU: M-5, 1 AP, portata 1 m, 2 Contundente, PEN 0, uso generale.
- Ricariche [VI.5.3]: arco incluso nel colpo; balestra leggera CAT-D07 1 AP, pesante CAT-D08 2 AP (interrotta ⇒ non pronta, si ripaga tutto, il dardo valido non si riconsuma); caricatore staccabile preparato 2 AP; riempire caricatore 1 AP/cartuccia; revolver 1 AP/cartuccia; serbatoio canna liscia 1 AP/cartuccia; esemplare da lancio: estrazione/recupero (+percorso).
- Manipolazioni [VI.5.4]: Estrarre VI-E-EXT-01, Riporre VI-E-STO-01, Raccogliere VI-E-TAK-01, Cambiare impugnatura VI-E-GRIP-01: 1 AP ciascuna, un oggetto, senza prova; se un record le comprende, si pagano una volta.

---------------------------------------------------------------------------------------------------
## 7. Danno, PA, PEN, Integrità [VI.6]

```
apply_damage(ev, tgt):
    gross = ev.fixed if ev.max <= 2 else sum(dice) + bonus      # 1 e 2 fissi; dadi danno ≠ prove (no Crit/Fumble/usura)
    if ev.explosion and tgt.dodge_success: gross //= 2           # VI.6.4, Critico incluso
    if ev.admits_PA:
        pa_eff = max(0, PA_operativa(tgt) - ev.PEN)
        gross -= min(pa_eff, gross // 2)                         # una sola PA per pool/evento
    net = gross
    if ev.magic_typed: net = elemental_ratio(net)   [R VII]; net = post_net_absorptions(net)
    net = max(0, net)
    lose_pf(tgt, net, event_id=ev.id)
lose_pf(t, net):
    if t.pf > 0:
        t.pf -= min(t.pf, net)
        if t.pf == 0 and net > 0 and t.living: set COND-001 + COND-002 (instability=3, round_applied=now)  # eccedenza ignorata
        if t.pf == 0 and t.is_ordinary_evocation: cease(t)                                                  # VI.12.6
    elif net > 0: zero_pf_trauma(t)                                                                         # §13
```
- Griglia [VI.6.2]: (2,3,0)→1; (5,3,1)→3; (5,3,3)→5; (5,3,5)→5. Un lordo positivo non è mai annullato dalla sola PA (netto ≥ ceil(lordo/2)).
- Perdite dirette (pulsazioni, asfissia, costi, PS/PM): niente PA.
- Esplosione [VI.6.4]: Schivate dichiarate prima dei dadi di lancio (o del danno del trigger), prova propria non contrapposta, 1 AP; **un pool condiviso**; barriera solida completa esclude; copertura parziale non mitiga; Parata non difende; nessun danno automatico agli IP degli oggetti portati.
- Strutture [VI.6.5]: netto = max(0, lordo − max(0, PA_strutt − PEN)) (nessun limite della metà); IP persi = min(IP, floor(netto/2)); 0 IP ⇒ perde la funzione.
- Usura [VI.6.6]: una sola armatura operativa; scudo = Parata, nessuna PA passiva; protezione senza requisiti sospende la funzione; Fumble Attacco/Parata con arma/scudo ⇒ −1 IP.

---------------------------------------------------------------------------------------------------
## 8. Prono, Presa, controllo [VI.7]

- COND-006 Prono: −1 attacchi fisici propri; +1 mischia contro; −1 distanza contro; −1 Schivata; movimento ×2. Assumere Prono / Rialzarsi: 1 AP ciascuno (M-26, senza prova); non concedono nuove Difese.
- Atterramento ACT-M8-ATT-01 (2 AP) / Spintone ACT-M8-SPINTA-01 (2 AP): attore cosciente con una mano libera, bersaglio cosciente in piedi entro 1 m; bersaglio: prova imposta M-8 Resistenza (0 AP, sostitutiva della Difesa); successo individuale + prevalenza; parità ⇒ nulla. Atterramento ⇒ Prono (non su bersaglio già Prono). Spintone ⇒ sposta fino a 1 casella su destinazione lecita dichiarata (senza destinazione l'azione non inizia); interrompe Presa se rompe contatto.
- Presa ACT-M8-PRESA-01 (2 AP, una mano libera, entro 1 m, un solo bersaglio): bersaglio può usare Difesa ordinaria; riuscita ⇒ COND-005 su entrambi (niente movimento volontario ordinario; mano impegnata). Mantenere ACT-M8-PRESA-MNT 1 AP dal turno successivo del controllore (dopo il rinnovo); Svincolamento ACT-M8-SVIN-01 1 AP vs prova imposta M-8 Presa del controllore (parità ⇒ resta); Rilascio ACT-M8-PRESA-REL 0 AP. Cessa anche: controllore incosciente/morto, perdita mano/contatto, separazione >1 m. Alla cessazione resta solo il movimento residuo del round.

---------------------------------------------------------------------------------------------------
## 9. Copertura, occultamento, ricerca [VI.8.1–3]

- Tiro diretto: porzione percepita + percorso. Bande [G] (valutate dalla Guida, nessuna misura): COV-000 0, COV-003 25% −1, COV-001 50% −2, COV-004 75% −3, COV-002 100%/nessun percorso: indisponibile (verifica prima del pagamento, stato effettivo alla risoluzione). Più ostacoli = una configurazione. Fumo/oscurità ≠ barriera; PEN non attraversa muri. Matrice distanza+copertura: COV-000 0/−2, COV-003 −1/−3, COV-001 −2/−4, COV-004 −3/−5.
- Occultamento ACT-M30-OCC-01 (1 AP): una prova per episodio stazionario, conservata senza costo periodico finché compatibile; indisponibile in piena osservazione continua. Ogni osservatore: ACT-M14-OCC-RES01 (0 AP) una volta al primo segnale incerto. Ricerca ACT-M14-CERCA-01 (1 AP): una casella + metodo. Confronti I.3 con stallo generico: Occultamento prevalente ⇒ efficace verso quell'osservatore (resta l'ultima posizione nota); Vigilanza prevalente ⇒ localizza; stallo/doppio fallimento ⇒ informazione precedente. Informazione individuale, si trasmette solo con mezzi reali. Ultima posizione nota NON abilita il tiro diretto.

---------------------------------------------------------------------------------------------------
## 10. Cadute, assicurazione, respirazione, appoggi [VI.8.4–8]

```
fall_impact(t, H, controlled_success=False, extra_gross=0):      # H = altezza reale di caduta libera (m) al primo impatto su suolo solido
    Hh = max(0, H - 2) if controlled_success else H
    gross = 2 * max(0, Hh - 1) + extra_gross                      # Contundente, PEN 0, un solo pool, PA una volta
    apply_damage(event(gross, PEN=0, admits_PA=True), t)
    if H > 0 and not (controlled_success and H <= 2 and conscious(t)): t.posture = PRONO   # anche a netto 0
```
Tabella: H 1/2/3/4/5/10 → 0/2/4/6/8/18; con atterraggio riuscito 0/0/0/2/4/14. Atterraggio controllato ACT-M26-LAND-01: reazione 1 AP, una volta per episodio, solo H>0.
- Catena dinamica REG-ASSIC-01 [VI.8.5]: OGG-063+064+065 montati, ciascuno ≥3 IP, TAG ≤18, ancoraggio valido, stessa colonna: arresta a 1 m sotto la posizione iniziale senza AP/tiro (anche incosciente); impatto entro 1 m non evitato; ogni arresto −1 IP a ogni componente; con 1–2 IP solo sospensione statica; 0 IP cessa.
- Apnea [VI.8.6]: capacità = max(1, floor(VIT/2)) unità da 6 s; dopo l'ultima, ogni intervallo completo non protetto ⇒ REF-RESP-01 (2 PF diretti, no PA/Difesa). COND-009/010. Incoscienza ⇒ protezione a 0 (tempo parziale conservato); aria <6 s pausa; 6 s continui ricaricano. ACT-M1-SURFACE-REC 1 AP.
- Tenuta dell'appoggio [VI.8.7]: M-26 Equilibrio, 0 AP, una volta per episodio, solo con perturbazione reale (danno/Stordimento/Paura da soli no); negativo ⇒ separazione [VI.8.8] (stessa quota con appoggio ≠ caduta; senza sostegno caduta dalla posizione reale; conserva AP/quote/metri).

---------------------------------------------------------------------------------------------------
## 11. Dispositivi, condizioni acute, PS [VI.9]

- Dispositivi [VI.9.1]: Configurare (minuti, fuori scansione) → Posare 2 AP entro 1 m (prova) → Armare 1 AP; Ricerca specialistica M-34 2 AP/30 s; Disinnescare M-34 2 AP/30 s (Fumble lo attiva); Ripristinare 2 AP; Lanciare DEV-TRX-04/05 M-29 2 AP, Gate Possesso+CAP 11, portate 5/10 m (riuscita: effetto senza secondo attacco; fallimento/Fumble: consumato senza effetto). Innesco una sola volta al primo ingresso **volontario** (posa sotto soggetto presente, movimento forzato, oggetti lanciati: no); non distingue alleati. Trappola meccanica riutilizzabile: scatta, diventa inerte, −1 IP anche se fallisce.
- COND-018 Emorragia: 1–3 pulsazioni da 1 PF diretto; prima alla fine del turno successivo del soggetto, poi ogni suo turno (fuori scontro ogni 6 s); più istanze ⇒ il massimo residuo; a 0 PF ogni pulsazione = trauma (§13). Arrestare: M-9, 2 AP/12 s, due mani, OGG-029, consuma OGG-030; riuscita anche Equal ferma tutto e stabilizza un Instabile.
- COND-019 Stordimento: −2 azioni volontarie, G dimezzato; durata vedi §3; non cumula/prolunga; refrattario un proprio turno completo (6 s).
- COND-020 Paura: −2 alle azioni volontarie contro la fonte; resistenza M-39 all'applicazione (riuscita anche Equal impedisce) e a fine di ogni proprio turno; max 1 min; cessa anche dopo 6 s senza percezione della fonte; superata ⇒ immunità 24 h alla fonte; fonti diverse non sommano.
- COND-021 / VEN-ORD-01: resistenza M-3 (0 AP); latenza 1 min, poi 1 PF/min per 5 pulsazioni; dosi successive non sommano; no nuova resistenza entro 1 h. Identificazione M-10, 10 min, OGG-033.
- PS [VI.9.6]: STR-PS-01/02/03 = 1/2/3 PS su fallimento; M-39 imposta; Fumble +1 (max 4 per evento); stessa fonte una prova/24 h; max 6 PS per scena per questi record; scena termina dopo 10 min al riparo. COND-022 a PS 0: −2 a M-12–24, M-37–53, Lanci volontari; finisce a PS ≥1.
- Fonti ambientali [VI.9.8]: LAC-01 (M-26; fallimento: 2 Taglio PEN 0, se netto>0 Emorragia 3); STN-01 (M-20; Stordimento; una volta); PAU-01 (entro 10 m; Paura).

---------------------------------------------------------------------------------------------------
## 12. Capacità speciali, magia, Corruzione, conoscenze [VI.10]

[R VII] Il record dell'incantesimo fissa AP, PM, prova, risposta difensiva, area, ecc.; danno magico con PA usa VI.6.1; COV non si estende automaticamente ai Lanci; Prono non dà malus magico universale. PM esauriti bloccano solo le procedure a PM. Corruzione: incremento dopo riuscita e prevalenza, aggiorna subito fasce; AP ricalcolato dal rinnovo.
Conoscenze sui nemici [VI.10.4–12]: **[G] narrativo**. Stati: Indizio / Ipotesi / Verificata / Non determinata; procedura di studio (domanda → metodo/fonti → verifica possibilità → prova se incerto); Successo/Equal = esito informativo; nessun bonus meccanico automatico dalla conoscenza; nuova prova solo con nuove evidenze/metodo diverso; conoscenza individuale. Per videogioco: modellare come flag di bestiario per personaggio.

---------------------------------------------------------------------------------------------------
## 13. Zero PF, Instabilità, morte, stabilizzazione [VI.11]

```
on_zero_pf(t):           # vivente portato a 0 dal danno
    add COND-001 Incosciente, COND-002 Instabile; t.instability = 3; t.instab_round = current_round
end_round(r): if Instabile and not Stabilizzato and r > t.instab_round: t.instability -= 1   # fuori scontro: -1 ogni 6 s
zero_pf_trauma(t):       # ogni evento DISTINTO con netto > 0 a soggetto già a 0 PF (pool = 1 evento)
    if Stabilizzato: remove COND-003; t.instability = 3 - 1     # = 2
    else: t.instability -= 1
check: t.instability == 0 ⇒ COND-004 Morto (irreversibile senza record eccezionale)
stabilize(medic, t):     # M-9, 2 AP, entro 1 m, strumenti, consuma OGG-030 all'avvio; prova propria
    if success_or_equal: t.instability frozen; add COND-003 (PF 0, Incosciente permane)
recover(t, pf>=1): remove COND-001/002/003 dovute allo zero PF; nessun turno o rinnovo AP aggiuntivo
```
- Incosciente: nessuna azione volontaria, movimento, Difesa; protezioni passive valide. Scadenza respiratoria, pulsazioni e scadenza periodica sono eventi distinti, ciascuno una volta.
- Evocazioni ordinarie a 0 PF: cessano, senza Instabilità [VI.12.6].

---------------------------------------------------------------------------------------------------
## 14. Alleati, animali, presenze controllate [VI.12, VI.16.1]

Regimi [VI.12.2]: **autonomo** (budget, turno, Iniziativa, quota e G per round propri); **presenza controllata** (agisce nella finestra del controllore, usa AP del controllore); **dispositivo autonomo** (solo funzioni previste). Il nome (alleato/famiglio/evocazione) non determina il regime; una capacità che concede budget indipendente ⇒ autonomo.
```
can_pay_presence(ctrl, p, a): return ctrl.ap_left >= a and p.nominal_left >= a and p.link_ok
pay_presence(ctrl, p, a): ctrl.ap_left -= a; p.nominal_left -= a       # azioni dirette del controllore non toccano nominal_left
offensive: ctrl e presenza condividono 3 caselle per ciclo AP del controllore
p.G si rinnova al rinnovo AP del controllore; consuma metri propri
```
- Una sola presenza controllata attiva fra famiglio, evocazione celeste/demoniaca/elementare, servo delle ossa; prima di attivarne una nuova cessare legalmente la precedente; il famiglio non può essere congedato durante la propria azione. Animali ordinari e alleati autonomi non occupano il posto.
- Canale [VI.12.4]: controllore cosciente, situazione percepita, voce udibile entro 5 m (10/20 m con CAP-SCU06-04-1/2); niente telepatia/percezione condivisa; fuori portata solo "seguire/attendere" già ordinati. Comando semplice compreso nell'azione (nessun costo extra). Alleato autonomo: ordine ≠ esecuzione [G].
- Metodi presenze [VI.12.5/16.1]: attacco 1 AP M-5 portata 1 m; G 0 AP per ciclo; +2 m per 1 AP; Schivata 1 AP reazione (M-31); Parata evocazione 1 AP (M-6); resistenze M-39/M-3 0 AP; sorveglianza 1 AP M-14; trasporto 1 AP.
- Interruzioni [VI.12.6]: incoscienza del controllore ⇒ evocazioni cessano, famiglio sospeso; evocazioni a 0 PF/scadenza/congedo ⇒ terminano senza Instabilità né bottino; morte del famiglio termina il legame. Perdita del controllo non promuove ad autonomo.

---------------------------------------------------------------------------------------------------
## 15. Sella [VI.13] e mezzi [VI.14]

Sella: cavaliere e cavalcatura soggetti distinti (bersagli, PA, risorse, sorpresa distinti). Cavalcatura autonoma: proprio turno, AP, G per round, quota; controllata: regime §14. Montare/Smontare 1 AP del cavaliere (animale fermo, una mano libera / spazio adiacente); istruzione semplice 0 AP; manovra incerta 1 AP M-43; redini impegnano ≥1 mano. Tiro a distanza dopo che la cavalcatura si è mossa nel round: −1. Danno non disarciona: Tenuta (VI.8.7) solo su perturbazione reale. Carico: L ≤ C (C = massa/4 per i CAV); oltre C non parte.
Mezzi: un'unica quota di distanza per round; occupanti con propri turni/AP/quote; conduzione M-35 (due mani).
- Costi [VI.14.2]: salire/scendere 1 AP/persona (fermo); avviare motore 2 AP; remi/bici 1 AP; condurre/mantenere marcia 1 AP per round (turno del conducente); arrestare/ormeggiare 1 AP; svolta difficile/strettoia/frenata 1 AP + prova M-35.
- Crociera: B = floor(5v/3) m (v km/h); cambio di modo: residuo = max(0, min(residuo_prec, nuovo_budget − consumato)). Arresto in crociera / crociera→manovra: M-35 −2 e spazio ≥ budget di crociera. Modificatori: strettoia/fondo −1, emergenza −2, estreme −3 (Anti-Stacking).
- Tiro dal mezzo: fermo 0, manovra −1, crociera −2. Speronamento: solo con metodo dedicato.
- Integrità: I > floor(Imax/3) normale; 1..floor(Imax/3) velocità/budget ×½ e −1 conduzione; 0 fuori servizio. Senza controllo prosegue nell'ultimo corso alla fine della finestra del conducente; davanti a ostacolo, operatore cosciente ai comandi: M-35 −2 imposta 0 AP. Incidenti (gravità dichiarata prima): 0/I/II/III ⇒ lordo per occupante 0/2/4/8 (PEN 0, PA una volta), IP 0/1/2/4; Fumble +1 grado (max III).

---------------------------------------------------------------------------------------------------
## 16. Matrici VI.15 (tutte verificate da checks.py)

- VI.15.1: 30/30 valori riprodotti esattamente (216×216 esiti, Critico solo 3). Confermate anche le 41 frazioni esatte (hit_*) di Controllo/probabilities.json.
- VI.15.2: 28/28 (Dadi Estesi solo all'Attacco, CR 3 / 3–4 / 3–5).
- VI.15.3: 8 profili × (netto medio, AP medi ciclo, netto/AP) riprodotti; i cicli usano capacità e ricariche di VIII (WF-PRE: 5 colpi, 2 AP + 2 AP caricatore ⇒ 12/5; raffica: 6 raffiche su 20 cartucce ⇒ 7/3).
- VI.15.4: 12 righe (PF persi medi, % zero PF) riprodotte con enumerazione esatta (difensore difende i primi n attacchi; stop a 30 PF).
- VI.15.5: regimi e esempio (B arriva al primo turno con 0 AP) coerenti con VI.2.1.
- Griglia estesa Target 6–16 × Difesa {nessuna, 6–16} × G −3..+3: `data/hit_probability_grid.json`. Proprietà verificate: monotonia in T_att, T_dif, G; difendersi non aumenta mai P(colpo); a parità di Target P<50%. **Anomalia**: P(Ta, Td=Ta) = P(Ta, Td=Ta+1) per ogni Ta e G (issues VI-01).

## 17. Catalogo VI.16 (in allies_catalog.json)

10 PNG civili (N01–N10), 6 FAM, 4 famiglie EVO × 5 corpi = 20, 5 CAV, 12 assetti, 10 abbinamenti BAR: conteggi conformi. Verificati da II: PF/PS/PM/AP/Ini/Mov/Vs/Visione/PP/SPELL/Carico; recuperi CAV; PWR (3×ΣPilastri≥7 + ΣMacro≥7), quote I/E; Macro FAM = min(6, floor(CAP)); Macro EVO = floor(CAP); Macro PNG/CAV ≤ CAP; capienze assetti (C − finimenti − BAR), PWR assetti, prestazioni rimorchio floor(Mov·3/4), Vs·3/4; richiami (corpo 01/01/02/02/03/04/04/05, PM 4…15) e Patto (TAG max 3…8, PM 3…14); 65 PWR per linea completa.

## 18. Mappa del determinismo

Deterministico: costi AP, rinnovi, quota, movimento e costi, diagonali, salti (limiti), risoluzione Attacco/Difesa, danno, PA/PEN, strutture, cadute, apnea, Instabilità, stabilizzazione, condizioni con durate in turni/secondi, presenze (doppio residuo), mezzi (crociera, integrità, incidenti dato il grado).
Lasciato alla Guida (serve politica): avvio scansione; sorpresa e consapevolezza; parità d'Iniziativa; "prova solo se incerto"; fascia di copertura; terreno difficile; gravità dell'incidente; condotta di alleati autonomi/animali; segnali percepiti; conoscenze; legalità materiale ("spazio sufficiente", "corpo idoneo").
