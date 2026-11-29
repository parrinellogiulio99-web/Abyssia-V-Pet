# Anomalie verificate – Cap. X, XI, XIII, XIV, XV, Schermo, Appendici (G_cap10_11_13_15)

Esito di `python3 -I checks.py`: **1184 asserzioni superate, 7 fallite**. Le 7 fallite corrispondono alle voci marcate [chk] qui sotto. Nessun ERRORE matematico: tutte le formule, tabelle ed esempi numerici del Cap. X, XI e XIII tornano.

## Incoerenze fra parti

**X-01 – INCOERENZA (rinvio pendente)** [chk]
- Posizione: X.8.9 «Il modello compilabile APP-K-024 appartiene alle appendici operative».
- Evidenza: nelle Appendici operative e compilabili non esiste nessun "APP-K-*". I moduli si chiamano A01–A32 (Spedizione = A16/A17). La sigla compare solo in X.8.9 e nel Registro di revisione.
- Correzione: sostituire con «A16–A19».

**XV-01 – INCOERENZA (sezione "Tecniche della guida", dopo XV.7)** [chk ×2]
- Posizione: blocco "ENIGMI, MINIGIOCHI E PROVE DI LOGICA" (righe ~4481–4759 della Sezione 07).
- Evidenza:
  (a) «Turno 1: Entrambi lanciano. Chi fa il punteggio più alto vince la mano»: è un tiro "più alto vince", incompatibile con il motore roll-under (Cap. I);
  (b) un "Orologio" da 3 successi e 2 fallimenti riusa il nome dell'Orologio del Dossier con un'altra semantica;
  (c) il titolo "ENIGMI, MINIGIOCHI E PROVE DI LOGICA" è ripetuto due volte.
- Correzione: dichiarare il blocco non normativo; riscrivere il gioco d'azzardo come prova contrapposta (I.3); rinominare il "Orologio delle fasi" (per es. "Sequenza di prove"); eliminare il titolo doppio.

**XIV-01 – NOTA/INCOERENZA (VI.11.4 contro XIV.9.1 e Schermo)** [chk]
- Evidenza: XIV.9.1 e lo Schermo danno alla Stabilizzazione «2 AP oppure 12 secondi fuori combattimento». VI.11.4 riporta solo «AP: 2, proprio turno» e non dà la durata fuori scontro.
- Correzione: aggiungere «Fuori scontro: 12 s» in VI.11.4.

**XV-02 – NOTA (rinvii dello Schermo)** [chk]
- Evidenza: lo Schermo, pagina 3, rinvia a «XI.8-10» per completamento, liquidazione e premi. XI.8 tratta l'investigazione, mentre il completamento sta in XI.9.
- Correzione: «XI.9-10».

**XIII-01 – NOTA (refusi nei raggi)** [chk]
- Evidenza: l'introduzione di XIII.11 scrive «Q3 1 8 m» e quella di XIII.12 «Q3 3 6 m», invece di 18 m e 36 m (la tabella XIII.4.1 è corretta).
- Correzione: unire le cifre.

**XI-01 – NOTA editoriale (titolo XI.11)** [chk]
- Evidenza: il titolo "XI.11 Progressione della campagna" non è mai su una riga propria. Compare spezzato dentro XI.2.8 («…sono definiti una sola volta in / XI.11 Progressione della campagna / .») e fuso in coda al paragrafo XI.10.24. Un indice automatico o un parser non trova il paragrafo.
- Correzione: rendere XI.11 un titolo autonomo; in XI.2.8 lasciarlo come semplice rinvio.

**XIV-02 – NOTA editoriale**
- Evidenza: alias e non-Condizioni («attassia», «Pietrificazione», «Mancanza di ossigeno», «Sorpresa») sono scritti dentro la riga di COND-034.
- Correzione: spostarli in un paragrafo "Alias" dopo il registro.

**XIV-03 – NOTA (collisione di simboli)**
- Evidenza: COND-007 e XIV.4.1 usano C = capacità di carico e L = carico, cioè le stesse lettere di C e L dell'Orologio (XI.5).
- Correzione: chiamarle per es. Cap e M_car. Nel JSON la soluzione è già applicata: `Cap` e `Load`.

**XIV-04 – AMBIGUITÀ minore (PC eccedenti)**
- Evidenza: XIV.7.1 dice «Quando il soggetto si trova **già** a 15 PC…». II.6.4 copre anche il superamento parziale (es. 14 + 3 → 15 e 2 PC eccedenti).
- Correzione: allineare XIV.7.1 a II.6.4. La regola implementata è quella di II.6.4.

## Ambiguità che bloccano la risoluzione deterministica

**XIV-05 – AMBIGUITÀ (doppio costo di stabilizzazione)**
- Evidenza: l'Arresto dell'Emorragia stabilizza «senza un secondo costo» (VI.9.2, XIV.9.1). ACT-XIV-02, invece, «può stabilizzarlo rispettando i requisiti della Stabilizzazione»: non è chiaro se serva un secondo OGG-030 o lo strumento sanitario.
- Proposta: usare la stessa formula dell'Emorragia («senza secondo costo»).

**XI-02 – AMBIGUITÀ (arretramento magico senza Faglia)**
- Evidenza: XI.5.12 richiede il «punto di ancoraggio del Dossier» entro 1 m. Non è definito che cosa sia l'ancoraggio di un Dossier che non ha una Faglia associata.
- Proposta: «solo se il Dossier ha un ancoraggio registrato», oppure definire un ancoraggio obbligatorio per ogni Dossier.

**XI-03 – AMBIGUITÀ (stato "ritirato")**
- Evidenza: XI.3.1 dice che un Proposto può «essere ritirato dalla disponibilità», ma "ritirato" non è fra i cinque stati.
- Proposta: aggiungere lo stato terminale "Ritirato" (senza +2 D), oppure trattarlo come cancellazione del record.

**X-02 – AMBIGUITÀ/LACUNA (Q = 0)**
- Evidenza: la formula S = S + 1 − A/Q non è definita per i corpi con fabbisogno idrico nullo o assente. X.2.1 rinvia alle «eccezioni dichiarate».
- Proposta: «Q = 0 ⇒ finestra sempre completa, S invariato» oppure «nessun contatore S».

## Lacune per il videogioco (determinismo)

**G-01 – LACUNA: decisioni affidate alla Guida senza parametri.** Ognuna va trasformata in dato di livello o in politica del motore:
- intensità di sforzo E0/E1/E2 (X.3.2);
- intensità climatica 0–3, senza conversione dalle temperature (X.5);
- turno di guardia «riconosciuto come riposo» (X.4.16);
- rilevanza di un evento per l'Orologio (XI.6.2);
- classificazione stallo/attività pertinente e "avanzamento effettivo" (XI.6.5–8);
- partecipazione effettiva al premio (XI.10.2);
- incertezza che rende necessaria la prova ACT-FAG-01 (XIII.8.2);
- variazioni di Reputazione (XI.13.2);
- condizioni terminali dei Dossier (XI.9.8).

**G-02 – LACUNA/EXPLOIT: blocco del Dossier gratuito.**
- Evidenza: XI.3.2 e XI.12.13 permettono di bloccare e riprendere senza costi né limiti. Durante il blocco lo stallo non matura (u conservato) e alla ripresa entra solo ΔD.
- Rischio: un giocatore può bloccare ogni volta che resta inattivo e azzerare di fatto la pressione dello stallo.
- Proposta: un costo o un limite, per esempio massimo N blocchi per istanza, durata minima, oppure +1 C a ogni ripresa.

**G-03 – LACUNA: sonno volontario.** COND-026 ordinario «termina secondo il proprio metodo di risveglio», ma non esiste una durata né una regola di risveglio spontaneo. Per una simulazione serve un orario di sonno dichiarato o una politica.

**G-04 – LACUNA: modello di percezione.** Paura (fine dopo «6 s senza percezione della fonte»), E-PAU/E-PS3 («canale libero» entro 10 m) e le impronte («canale praticabile») richiedono un modello di linea di vista e di udito che il testo lascia descrittivo.

**G-05 – NOTA: discontinuità delle formule F e S.**
- Evidenza: N = 3 dà ΔF = −1, mentre N = 2,99 dà ΔF ≈ +0,003; lo stesso vale per A = Q contro A = 0,99Q. Il comportamento è voluto dal testo.
- Rischio: in un motore con quantità continue, pochi grammi mancanti costano circa 1 punto di debito.
- Proposta: definire la granularità minima delle porzioni e dei litri (per es. 0,05 L), oppure arrotondare N e A al grano dichiarato.

**G-06 – NOTA: privazione totale.**
- Evidenza: la simulazione con 0 cibo e 0 acqua dà 3 PF al giorno dal 2° giorno (Sete) e +1 dal 7° (Fame): 31 PF in 10 giorni.
- Effetto: la morte arriva per esaurimento dei PF e poi per Instabilità; non esiste un limite massimo indipendente di giorni senz'acqua. È coerente col testo ma va segnalato per il bilanciamento.

## Decisioni per l'autore
1. **Blocco del Dossier (G-02)**: deve avere un costo? Opzioni: (a) nessun costo (come ora); (b) massimo un blocco per istanza; (c) +1 C a ogni ripresa; (d) il blocco richiede una condizione narrativa dichiarata nel record del Dossier.
2. **Arretramento magico senza Faglia (XI-02)**: (a) vietato; (b) ancoraggio obbligatorio per ogni Dossier; (c) senza Faglia l'ancoraggio è un luogo-chiave dichiarato nella preparazione.
3. **Proposto ritirato (XI-03)**: (a) nuovo stato terminale "Ritirato" senza debito; (b) cancellazione del record; (c) torna "non accessibile".
4. **Stabilizzazione combinata con ACT-XIV-02 (XIV-05)**: (a) senza secondo costo, come per l'Emorragia; (b) richiede un secondo OGG-030.
5. **Corpi senza fabbisogno idrico (X-02)**: (a) nessun contatore S; (b) Q = 0 ⇒ finestra completa.
6. **Granularità di porzioni e acqua (G-05)**: unità minima? (a) libera, come ora; (b) 0,5 porzione e 0,05 L; (c) arrotondare per difetto al grano.
7. **Sezione "Tecniche della guida" (XV-01)**: (a) eliminarla dal regolamento; (b) tenerla come appendice non normativa con le meccaniche riscritte sul roll-under.
8. **Per il videogioco (G-01)**: le scelte della Guida diventano (a) dati di livello o scenario (intensità, Zona F, rilevanza, condizioni terminali), oppure (b) regole di default del motore (per es. "attività senza tag obiettivo = stallo")? Serve una lista ufficiale di default.
