# --- percorsi riscritti per la repo (dati in data/<area>, fonti in analisi/fonti) ---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_ROOT = _os.path.abspath(_os.path.join(_HERE, '..', '..'))
DATA_DIR = _os.path.join(_ROOT, 'data', 'cap06_combattimento')
FONTI = _os.path.join(_ROOT, 'analisi', 'fonti')
# -*- coding: utf-8 -*-
"""Generatore dei JSON di C_cap06 (Capitolo VI LB1). Eseguire: python3 -I _build_data.py
I valori sono trascritti dal testo LB1 (Sezione_02 righe 10589-12793); nessuna regola inventata.
Gli ID con prefisso 'SYN-' sono sintetici (il manuale non assegna un ID) e sono marcati id_synthetic=true."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
D = DATA_DIR
os.makedirs(D, exist_ok=True)
SRC = "LB1 16/10/2026, 3D6_ABYSSIS_Sezione_02_Capitoli_V_VI, Capitolo VI"

def dump(name, obj):
    with open(os.path.join(D, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- actions
def A(id, name, sec, macro=None, ap=None, unit="per_action", window="own_turn", kind="action",
      offensive=False, roll="none", vs=None, general_use=False, req=(), effect="", ooc=None,
      consumes=None, note=None, synth=False):
    r = dict(id=id, id_synthetic=synth, name=name, section=sec, macro=macro, ap_cost=ap, ap_unit=unit,
             window=window, kind=kind, offensive_quota=offensive, roll=roll, opposed_by=vs,
             general_use_without_possession=general_use, requirements=list(req), effect=effect)
    if ooc: r["out_of_combat_time"] = ooc
    if consumes: r["consumes"] = consumes
    if note: r["note"] = note
    return r

actions = [
 A("SYN-VI.1.4-REATT", "Reattività iniziale", "VI.1.4", "M-14 → Reattività", 0, window="imposed", kind="imposed_test",
   roll="opposed", vs="risultato valido di M-30 (Furtività), senza rilanciarlo", general_use=True,
   req=["riconoscimento della minaccia incerto contro M-30 ancora valida", "osservatore capace di cogliere un segnale", "una sola prova per osservatore"],
   effect="Reattività riuscita e prevalente: riconosce la minaccia (non sorpreso via quel segnale). Furtività riuscita e prevalente: impedisce il riconoscimento via quel metodo. Doppio fallimento/parità: informazioni precedenti; nessuna informazione valida => sorpreso.", synth=True),
 A("SYN-VI.2.2-GEN", "Attività generale semplice", "VI.2.2", None, 1, effect="Obiettivo e completamento materialmente coerenti; non abbrevia lavorazioni di minuti/ore.", synth=True),
 A("SYN-VI.2.5-ASSIST", "Assistenza ordinaria (contributo)", "VI.2.5", None, 1, note="1 AP solo se manca un costo più specifico del metodo",
   req=["contributo reale e pertinente", "accessi necessari", "nel turno dell'aiutante"],
   effect="Con almeno un aiutante idoneo la prova principale riceve +1 complessivo (non cumulabile con altri aiutanti).", synth=True),
 A("SYN-VI.3.4-BUY", "Acquistare metri aggiuntivi", "VI.3.4", None, 1, unit="per_2m",
   effect="1 AP = fino a 2 m; si pagano ceil(E/2) AP prima del passo, E=max(0,C-G-P); residuo acquistato scade a fine turno senza rimborso.", synth=True),
 A("ACT-M1-RUN-01", "Correre", "VI.3.6", "M-1 → Correre", 1, roll="if_uncertain", general_use=True,
   req=["proprio turno", "in piedi e cosciente", "appoggio, arti e percorso idonei", "fase continua rettilinea"],
   effect="Riuscita: credito R=4 m riservato alla corsa, consumato prima di G e P. Arrivo/arresto/azione distinta/cambio metodo/fine turno chiudono la fase (R residuo scade). Esito negativo: nessun R, AP spesi."),
 A("ACT-M30-FUR-01", "Tratto furtivo", "VI.3.7", "M-30 → Movimento furtivo", 1, roll="always", general_use=True,
   req=["proprio turno", "dichiarare percorso, destinazione e mezzi reali"],
   effect="Un solo risultato per il tratto; l'AP non concede metri; ogni passo costa base x2 poi fattori Prono/terreno/carico. Termina Occultamento precedente.",
   note="Il testo dice 'Si conserva un solo risultato per il tratto' senza clausola 'se incerto': si interpreta come prova sempre tirata."),
 A("ACT-M14-FUR-RES01", "Vigilanza contro tratto furtivo", "VI.3.7", "M-14 → Vigilanza", 0, window="imposed", kind="imposed_test",
   roll="opposed", vs="risultato del tratto ACT-M30-FUR-01", general_use=True,
   req=["osservatore con primo segnale accessibile e informazione incerta", "una sola prova per osservatore"], effect="Confronto e aggiornamenti come VI.8.3."),
 A("ACT-M1-CLIMB-01", "Arrampicarsi", "VI.3.8", "M-1 → Arrampicarsi", 1, unit="per_phase", roll="if_uncertain",
   req=["proprio turno", "cosciente", "entrambe le mani", "appigli, spazio e percorso validi"],
   effect="Ogni metro verticale consuma 2 m di G/P (x fattore carico). Riuscita: percorso dichiarato e finanziato. Fallimento: resta all'appoggio iniziale. Fumble: perde l'appiglio dalla quota iniziale reale (VI.8.4-5). Sostegno incluso fino all'inizio del proprio turno successivo."),
 A("ACT-M1-CLIMB-MNT", "Mantenere arrampicata da fermi", "VI.3.8", "M-1 → Arrampicarsi", 1, kind="maintenance",
   req=["dopo il rinnovo AP, prima delle altre azioni"], effect="Mantiene il sostegno senza nuovo tiro; una nuova fase immediata lo comprende. Mancato pagamento/incoscienza: sostegno termina (caduta)."),
 A("ACT-M1-JUMP-L01", "Salto in lungo", "VI.3.9", "M-1 → Saltare", 1, roll="if_uncertain", general_use=True,
   req=["stessa quota partenza/arrivo", "traiettoria rettilinea ortogonale o diagonale", "cosciente, eretto, libertà corporea", "volo interamente finanziato da G/P/acquisti prima dello stacco"],
   effect="Portata con rincorsa=floor(CAP_bio_M1/2) (rincorsa >=2 m reali stessa direzione e turno); da fermo=floor(rincorsa/2). Fallimento/Fumble: termina una casella prima dell'arrivo (salto di 1 casella: resta alla partenza), Prono se appoggio valido, altrimenti caduta. Fumble: +2 lordi Contundenti PEN 0 al primo impatto."),
 A("ACT-M1-JUMP-H01", "Salto al ripiano", "VI.3.10", "M-1 → Saltare", 1, roll="if_uncertain",
   req=["ripiano stabile adiacente", "dislivello intero h>0", "h <= floor(CAP_bio_M1/8)", "budget 2h + costo passo orizzontale (K corrente) disponibile prima dello stacco"],
   effect="Riuscita: arrivo in piedi. Fallimento: nessuno stacco/consumo di metri di volo. Fumble: Prono alla partenza e impatto unico 2 Contundente PEN 0 (PA una volta)."),
 A("ACT-M1-SWIM-01", "Nuotare", "VI.3.11", "M-1 → Nuotare", 1, unit="per_phase", roll="if_uncertain",
   req=["cosciente", "in superficie con aria accessibile", "almeno una mano libera"],
   effect="Passo orizzontale = costo base (K) x2, poi un solo fattore carico. Fallimento: nessun passo, resta galleggiamento precedente. Fumble: nessun passo e perde il galleggiamento attivo."),
 A("ACT-M1-SWIM-MNT", "Galleggiamento stazionario", "VI.3.11", "M-1 → Nuotare", 1, kind="maintenance",
   req=["dopo il rinnovo e prima di altre azioni"], effect="Mantiene/stabilisce galleggiamento fino al proprio turno successivo; metodo certo senza dadi."),
 A("SYN-VI.4.1-ATK", "Attacco normale", "VI.4.1", "Macro dell'arma/tecnica", 1, offensive=True, roll="attack",
   effect="Prova di Attacco vs eventuale Difesa (VI.4.3).", synth=True),
 A("SYN-VI.4.1-ATK-HEAVY", "Attacco modalità impegnativa o pesante", "VI.4.1", "Macro dell'arma/tecnica", 2, offensive=True, roll="attack",
   note="Salvo costo specifico del profilo; il maggior costo non dà bonus.", synth=True),
 A("SYN-VI.4.2-PARATA", "Parata ordinaria", "VI.4.2", "M-6 → Parata", 1, window="reaction", kind="reaction", roll="opposed", vs="prova di Attacco", general_use=True,
   req=["dichiarata e pagata dopo l'Attacco, prima dei suoi dadi", "mezzo ammesso e pronto, impugnatura e mani", "max una Difesa ordinaria per attacco", "consapevolezza tempestiva, corpo utilizzabile, AP sufficienti"],
   effect="Arma da mischia: para colpi diretti di mischia. Scudo: anche frecce, dardi, armi da lancio. Mai proiettili di armi da fuoco. Mani nude vs lame/proiettili: serve tecnica.", synth=True),
 A("SYN-VI.4.2-SCHIVATA", "Schivata ordinaria", "VI.4.2", "M-31 → Schivata ravvicinata o a distanza", 1, window="reaction", kind="reaction", roll="opposed", vs="prova di Attacco", general_use=True,
   req=["attacco diretto percepibile", "spazio per movimento corporeo", "max una Difesa ordinaria per attacco", "dichiarata e pagata prima dei dadi dell'Attacco"],
   effect="Non cambia casella. Contro esplosioni: prova propria non contrapposta (VI.6.4).", synth=True),
 A("REF-NU", "Colpo non marziale a mani nude", "VI.5.1", "M-5 → Mani nude non marziali", 1, offensive=True, roll="attack", general_use=True,
   req=["corpo e mano compatibili", "portata 1 m"], effect="Danno 2 Contundente, PEN 0.", note="AP: 'attacco normale' = 1"),
 A("SYN-VI.5.2-RAFFICA", "Raffica controllata", "VI.5.2", "M-27 → Armi automatiche", 2, offensive=True, roll="attack", consumes="3 cartucce caricate",
   effect="Una prova, un bersaglio, una sola Difesa ammessa, un unico evento di danno con il pool raffica di VIII e PEN invariata; dadi sommati prima della singola PA. Conta 1 azione offensiva.", synth=True),
 A("SYN-VI.5.3-ARCO", "Arco: incocco e trazione", "VI.5.3", None, 0, unit="included", effect="Incluso nell'attacco; nessuna carica pronta conservata.", synth=True),
 A("SYN-VI.5.3-BAL-L", "Ricarica balestra leggera (CAT-D07)", "VI.5.3", None, 1, effect="Posiziona dardo e arma il meccanismo; tiro successivo. Interrotta: riprendere paga costo completo.", synth=True),
 A("SYN-VI.5.3-BAL-H", "Ricarica balestra pesante (CAT-D08)", "VI.5.3", None, 2, effect="Come leggera.", synth=True),
 A("SYN-VI.5.3-MAG", "Sostituire caricatore staccabile preparato", "VI.5.3", None, 2, effect="Sostituzione e messa in funzione ordinaria.", synth=True),
 A("SYN-VI.5.3-FILL", "Riempire caricatore staccato", "VI.5.3", None, 1, unit="per_cartridge", effect="Una sede libera; non comprende installazione.", synth=True),
 A("SYN-VI.5.3-REV", "Ricarica revolver", "VI.5.3", None, 1, unit="per_cartridge", effect="Comprende espulsione del bossolo interessato.", synth=True),
 A("SYN-VI.5.3-TUBE", "Ricarica serbatoio integrato canna liscia", "VI.5.3", None, 1, unit="per_cartridge", synth=True),
 A("VI-E-EXT-01", "Estrarre", "VI.5.4", None, 1, req=["un solo oggetto", "mani e spazio"], effect="Oggetto accessibile passa in disponibilità d'uso."),
 A("VI-E-STO-01", "Riporre", "VI.5.4", None, 1, req=["un solo oggetto"], effect="Oggetto collocato in posizione accessibile."),
 A("VI-E-TAK-01", "Raccogliere", "VI.5.4", None, 1, req=["un solo oggetto a portata"], effect="Oggetto raccolto."),
 A("VI-E-GRIP-01", "Cambiare impugnatura", "VI.5.4", None, 1, effect="Assume presa/assetto lecito (cambio assetto arma = una manipolazione)."),
 A("SYN-VI.7.1-PRONE", "Assumere Prono", "VI.7.1", "M-26 → Controllo posturale", 1, effect="Applica COND-006; senza prova o Possesso.", synth=True),
 A("SYN-VI.7.1-STAND", "Rialzarsi", "VI.7.1", "M-26 → Controllo posturale", 1, req=["cosciente", "capacità corporea, spazio e appoggio"], effect="Rimuove COND-006 volontario.", synth=True),
 A("ACT-M8-ATT-01", "Atterramento", "VI.7.2", "M-8 → Atterramento", 2, offensive=True, roll="opposed",
   vs="prova imposta del bersaglio M-8 → Resistenza all'atterramento (0 AP, sostitutiva della Difesa)",
   req=["proprio turno", "attore cosciente, una mano libera", "bersaglio cosciente, in piedi (non già Prono), compatibile, entro 1 m"],
   effect="Riuscita individuale + prevalenza: Prono al bersaglio, senza danno/spostamento/Presa. Parità: postura conservata."),
 A("ACT-M8-SPINTA-01", "Spintone", "VI.7.2", "M-8 → Spintone offensivo", 2, offensive=True, roll="opposed",
   vs="prova imposta del bersaglio M-8 → Resistenza all'atterramento (0 AP)",
   req=["proprio turno", "una mano libera", "bersaglio cosciente in piedi entro 1 m", "destinazione lecita entro una casella, libera, con appoggio (altrimenti l'azione non inizia)"],
   effect="Riuscita prevalente: sposta il bersaglio fino a 1 casella (movimento forzato, non consuma G/K del bersaglio). Interrompe Presa se rompe contatto. Niente vuoto/danno/Prono."),
 A("SYN-VI.7.2-RES", "Resistenza all'atterramento", "VI.7.2", "M-8 → Resistenza all'atterramento e stabilità muscolare", 0, window="imposed", kind="imposed_test", roll="opposed", vs="Atterramento/Spintone", general_use=True, synth=True),
 A("ACT-M8-PRESA-01", "Presa", "VI.7.3", "M-8 → Presa", 2, offensive=True, roll="attack", vs="Difesa ordinaria lecita del bersaglio (VI.4.3)",
   req=["proprio turno", "una mano libera", "bersaglio fisicamente compatibile entro 1 m", "un solo bersaglio mantenuto"],
   effect="Riuscita: COND-005 Trattenuto a entrambi; nessun danno/Prono/disarmo impliciti. Copre fino al successivo turno del controllore."),
 A("ACT-M8-PRESA-MNT", "Mantenere Presa", "VI.7.4", "M-8 → Presa", 1, kind="maintenance", offensive="ambiguous",
   req=["dal turno successivo del controllore, dopo il rinnovo e prima di altre azioni volontarie", "requisiti ancora validi"],
   effect="Senza nuova prova. Mancato pagamento: la Presa termina prima delle altre azioni.", note="Conteggio nella quota offensiva non specificato (vedi issues)."),
 A("ACT-M8-SVIN-01", "Svincolamento", "VI.7.4", "M-8 → Svincolamento", 1, offensive="ambiguous", roll="opposed", vs="ACT-M8-PRESA-OPP",
   req=["proprio turno"], effect="Riuscita individuale + prevalenza: Presa cessa. Parità: Presa conservata. Nessun attacco/spostamento/rinnovo."),
 A("ACT-M8-PRESA-OPP", "Opposizione del controllore", "VI.7.4", "M-8 → Presa", 0, window="imposed", kind="imposed_test", roll="opposed", vs="ACT-M8-SVIN-01"),
 A("ACT-M8-PRESA-REL", "Rilascio volontario", "VI.7.4", "M-8 → Presa", 0, note="eccezione espressa a 0 AP", effect="Nel proprio turno libera soggetto e mano."),
 A("ACT-M30-OCC-01", "Occultamento", "VI.8.3", "M-30 → Occultamento", 1, roll="always", general_use=True,
   req=["proprio turno", "mezzo reale compatibile (riparo, postura, ombra)", "non in piena osservazione continua"],
   effect="Una prova per nuovo episodio stazionario; risultato conservato senza costo periodico finché posizione/metodo/segnali compatibili."),
 A("ACT-M14-OCC-RES01", "Vigilanza sul nuovo episodio", "VI.8.3", "M-14 → Vigilanza", 0, window="imposed", kind="imposed_test", roll="opposed", vs="risultato conservato di ACT-M30-OCC-01", general_use=True,
   req=["una sola prova per osservatore al primo segnale pertinente incerto"]),
 A("ACT-M14-CERCA-01", "Ricerca ordinaria", "VI.8.3", "M-14 → Vigilanza", 1, roll="opposed", vs="episodi validi nella casella (Occultamento o tratto furtivo)", general_use=True,
   req=["proprio turno", "una casella 1x1 m e un metodo dichiarati"]),
 A("ACT-M26-LAND-01", "Atterraggio controllato", "VI.8.4", "M-26 → Acrobazia", 1, window="reaction", kind="reaction", roll="always",
   req=["una volta per episodio prima dell'impatto", "cosciente, consapevole, corpo idoneo", "H > 0"],
   effect="Riuscita: usa max(0,H-2) per il solo danno da altezza; evita Prono dell'impatto solo se H reale <= 2. Malus carico VI.3.5 (M-26)."),
 A("REG-ASSIC-01", "Catena dinamica di assicurazione", "VI.8.5", None, 0, window="automatic", kind="automatic",
   req=["OGG-063 + OGG-064 + OGG-065 montati, ciascuno >=3 IP", "TAG <= 18", "ancoraggio superiore, stessa colonna, tratta coperta"],
   effect="Arresta a 1 m sotto la posizione iniziale senza AP né tiro, anche in Incoscienza; impatto a <=1 m non evitato. Ogni arresto: -1 IP a ciascun componente."),
 A("ACT-M1-SURFACE-REC", "Riassetto per recuperare aria", "VI.8.6", "M-1 → Nuotare", 1, roll="if_uncertain",
   req=["proprio turno", "cosciente, una mano libera", "corpo già nello strato superficiale"], effect="Riuscita: accesso all'aria e galleggiamento possibile; non cambia casella."),
 A("SYN-VI.8.7-TENUTA", "Tenuta dell'appoggio", "VI.8.7", "M-26 → Equilibrio", 0, window="imposed", kind="imposed_test", roll="always", general_use=True,
   req=["perturbazione effettiva dell'appoggio (sella/appoggio mobile)", "cosciente e consapevole", "una volta per episodio"],
   effect="Riuscita (anche Equal): conserva posizione. Esito negativo: perdita del posto e separazione (VI.8.8).", synth=True),
 A("SYN-VI.9.1-CONF", "Configurare dispositivo", "VI.9.1", "M-34", None, window="out_of_scan", ooc="minuti del record", effect="Dispositivo configurato ma inerte.", synth=True),
 A("SYN-VI.9.1-POSA", "Posare dispositivo", "VI.9.1", "M-34", 2, roll="always", req=["entro 1 m"], effect="Riuscita: posa valida; fallimento: inerte.", synth=True),
 A("SYN-VI.9.1-ARMA", "Armare dispositivo", "VI.9.1", "M-34", 1, req=["dispositivo configurato"], synth=True),
 A("SYN-VI.9.1-RICERCA", "Ricerca specialistica (trappole)", "VI.9.1", "M-34 → Individuazione di trappole", 2, ooc="30 s", req=["una casella entro 1 m", "Gate della scheda"], synth=True),
 A("SYN-VI.9.1-DISINN", "Disinnescare", "VI.9.1", "M-34 → Disinnesco", 2, roll="always", ooc="30 s", req=["dispositivo identificato entro 1 m"], effect="Riuscita: inerte. Fumble: lo attiva una volta.", synth=True),
 A("SYN-VI.9.1-RIPR", "Ripristinare riutilizzabile", "VI.9.1", "M-34", 2, roll="always", req=["dispositivo inerte"], synth=True),
 A("DEV-TRX-04/05", "Lanciare un dispositivo previsto", "VI.9.1", "M-29 → Armi da lancio", 2, offensive=True, roll="attack",
   req=["Gate: Possesso e CAP 11", "portate 5/10 m", "centro e percorso dichiarati prima del pagamento"],
   effect="Riuscita: effetto senza secondo Attacco. Fallimento/Fumble: dispositivo consumato senza effetto. Difese ammesse dichiarate prima dei dadi; area VI.6.4."),
 A("SYN-VI.9.1-INCIAMPO", "Resistenza a Inciampo", "VI.9.1", "M-26 → Equilibrio", 0, window="imposed", kind="imposed_test", roll="always", synth=True),
 A("SYN-VI.9.2-EMORR", "Arrestare Emorragia", "VI.9.2", "M-9 → Medicina d'emergenza", 2, roll="always", ooc="12 s",
   req=["contatto entro 1 m", "Possesso, accesso", "due mani", "OGG-029"], consumes="OGG-030 x1 all'avvio",
   effect="Riuscita (anche Equal): arresta tutte le pulsazioni; se Instabile lo stabilizza (VI.11.4) senza secondo costo. Non recupera PF.", synth=True),
 A("SYN-VI.9.4-PAURA-RES", "Resistenza alla Paura", "VI.9.4", "M-39 → Resistenza allo stress", 0, window="imposed", kind="imposed_test", roll="always", general_use=True,
   effect="All'applicazione e a fine di ogni proprio turno successivo (o ogni 6 s fuori scontro). Riuscita anche Equal: impedisce/termina; immunità 24 h alla stessa fonte.", synth=True),
 A("SYN-VI.9.5-VEN-RES", "Resistenza a VEN-ORD-01", "VI.9.5", "M-3 → Veleni", 0, window="imposed", kind="imposed_test", roll="always", general_use=True, synth=True),
 A("SYN-VI.9.5-ID", "Identificare tossina", "VI.9.5", "M-10 → Studio e analisi delle sostanze", None, window="out_of_scan", roll="always", ooc="10 minuti", req=["Possesso, accesso, campione, OGG-033"], synth=True),
 A("SYN-VI.9.6-STRESS", "Resistenza allo stress (PS)", "VI.9.6", "M-39 → Resistenza allo stress", 0, window="imposed", kind="imposed_test", roll="always", general_use=True, synth=True),
 A("SYN-VI.11.4-STAB", "Stabilizzazione d'emergenza", "VI.11.4", "M-9 → Medicina d'emergenza", 2, roll="always",
   req=["proprio turno", "bersaglio vivente Instabile a 0 PF entro 1 m raggiungibile", "strumenti sanitari idonei", "requisiti di IV"], consumes="OGG-030 x1 all'avvio",
   effect="Riuscita anche Equal: COND-003 Stabilizzato (PF 0, Incosciente permane). Fallimento/Fumble: Instabilità invariata.",
   note="VI.11.4 non indica un tempo fuori combattimento; lo Schermo della Guida indica 12 s (vedi issues).", synth=True),
 A("SYN-VI.13.3-MOUNT", "Montare", "VI.13.3", None, 1, req=["cavalcatura ferma e disponibile", "accesso/appoggi", "almeno una mano libera"], synth=True),
 A("SYN-VI.13.3-DISMOUNT", "Smontare", "VI.13.3", None, 1, req=["cavalcatura ferma", "spazio adiacente libero con appoggio"], synth=True),
 A("SYN-VI.13.3-INSTR", "Istruzione semplice", "VI.13.3", None, 0, effect="Nessun AP aggiuntivo alla dichiarazione lecita.", synth=True),
 A("SYN-VI.13.3-MANEUVER", "Manovra di conduzione incerta", "VI.13.3", "M-43", 1, roll="always", req=["proprio turno"], synth=True),
 A("SYN-VI.14.2-BOARD", "Salire o scendere (mezzo)", "VI.14.2", None, 1, unit="per_person", req=["mezzo terrestre fermo o imbarcazione ormeggiata"], synth=True),
 A("SYN-VI.14.2-START", "Preparare e avviare mezzo a motore", "VI.14.2", None, 2, req=["conducente ai comandi"], synth=True),
 A("SYN-VI.14.2-OARS", "Preparare remi o bicicletta", "VI.14.2", None, 1, synth=True),
 A("SYN-VI.14.2-DRIVE", "Condurre o mantenere la marcia", "VI.14.2", "M-35", 1, unit="per_round", req=["turno del conducente", "comandi e due mani"], synth=True),
 A("SYN-VI.14.2-STOP", "Arrestare in manovra o ormeggiare", "VI.14.2", "M-35", 1, roll="if_uncertain", synth=True),
 A("SYN-VI.14.2-HARD", "Svolta difficile, strettoia, frenata d'emergenza", "VI.14.2", "M-35", 1, roll="always", note="comprende la conduzione del round per quella procedura", synth=True),
 A("SYN-VI.14.3-CRUISE-STOP", "Arrestare in crociera / crociera->manovra", "VI.14.3", "M-35", None, roll="always", req=["spazio libero >= precedente budget di crociera"], effect="Difficoltà -2; riuscita anche Equal completa la transizione.", note="Costo AP non specificato", synth=True),
 A("SYN-VI.14.6-AVOID", "Evitare l'incidente", "VI.14.6", "M-35", 0, window="imposed", kind="imposed_test", roll="always", req=["operatore cosciente ai comandi"], effect="Difficoltà -2.", synth=True),
]

presence_methods = [
 {"method": "Attacco del profilo", "ap": 1, "conditions": "Comando valido, percorso e bersaglio percepito; M-5 e danno della presenza; usa quota offensiva condivisa"},
 {"method": "Movimento gratuito", "ap": 0, "conditions": "Una quota del profilo per ciclo AP del controllore; consuma i metri della creatura"},
 {"method": "Movimento aggiuntivo", "ap": 1, "conditions": "1 AP per fino a 2 m"},
 {"method": "Schivata", "ap": 1, "conditions": "reazione; finestra autorizzata, collegamento valido, residui sufficienti"},
 {"method": "Parata dell'evocazione", "ap": 1, "conditions": "reazione; M-6, appendice idonea; non intercetta dardi immateriali"},
 {"method": "Resistenza imposta", "ap": 0, "conditions": "M-39 o M-3 secondo minaccia"},
 {"method": "Sorveglianza attiva", "ap": 1, "conditions": "M-14; solo informazioni percepibili dal corpo"},
 {"method": "Trasporto o interazione", "ap": 1, "conditions": "dove previsto da VI; arti, accesso, Carico utile"},
]

dump("actions.json", {
 "_meta": {"source": SRC, "sections": "VI.1-VI.14, VI.12.5", "count_actions": len(actions), "count_presence_methods": len(presence_methods),
   "notes": ["Il manuale non dichiara un conteggio di azioni: nessun confronto di conteggio possibile.",
             "ap_unit: per_action|per_phase|per_round|per_cartridge|per_2m|per_person|included.",
             "window: own_turn|reaction|imposed|automatic|out_of_scan. offensive_quota: true/false/'ambiguous' (VI.2.4).",
             "roll: none|if_uncertain|always|attack|opposed. 'if_uncertain' = la Guida decide se tirare (non deterministico)."]},
 "actions": actions, "controlled_presence_methods_VI_12_5": presence_methods})

# ---------------------------------------------------------------- combat tables
falls = [(1,0,0,"evitabile"),(2,2,0,"evitabile"),(3,4,0,"rimane"),(4,6,2,"rimane"),(5,8,4,"rimane"),(10,18,14,"rimane")]
jumps = [(7,1,3,0),(8,2,4,1),(11,2,5,1),(15,3,7,1),(16,4,8,2),(18,4,9,2)]
hit = {6:[9.26,8.67,7.48,4.45,1.70,0.60], 9:[37.50,35.81,28.93,21.02,8.90,2.25], 12:[74.07,72.02,62.78,42.87,27.36,9.77],
       15:[95.37,94.10,88.21,71.44,45.30,27.96], 18:[99.54,98.98,97.46,90.11,72.02,45.36]}
ext = [("Svantaggio III",-3,8.79,8.79,8.79,0.00),("Svantaggio II",-2,14.87,14.87,14.88,0.01),("Svantaggio I",-1,25.31,25.31,25.34,0.08),
       ("Ordinario",0,42.87,42.89,43.00,0.46),("Vantaggio I",1,61.08,61.14,61.44,1.62),("Vantaggio II",2,72.77,72.88,73.38,3.55),("Vantaggio III",3,80.32,80.49,81.16,6.23)]
dmg = [("WM-PUG-18","1D4",[[1,4]],0,1,"1",1.500,1.500),("WM-MAZ-18","2D3",[[2,3]],0,1,"1",2.222,2.222),("WD-ARL-18","1D8",[[1,8]],0,1,"1",2.625,2.625),
       ("WD-BAL-18","2D4",[[2,4]],1,1,"2",3.188,1.594),("WD-BAH-18","2D5",[[2,5]],2,1,"3",5.000,1.667),("WF-PRE-18","1D12",[[1,12]],2,2,"12/5",5.583,2.326),
       ("WF-FAS-18","1D10",[[1,10]],2,1,"11/10",4.600,4.182),("WF-FAS-18 raffica","3D4",[[3,4]],2,2,"7/3",6.500,2.786)]
weapon_ref = {  # dati di VIII usati per ricostruire 'AP medi ciclo' (Sezione_04 VIII.2.x)
 "WM-PUG-18": {"attack_ap": 1, "reload": None, "src": "VIII riga WM-PUG-18"},
 "WM-MAZ-18": {"attack_ap": 1, "reload": None},
 "WD-ARL-18": {"attack_ap": 1, "reload": "incluso (VI.5.3 Arco)"},
 "WD-BAL-18": {"attack_ap": 1, "reload_ap_per_shot": 1, "src": "VI.5.3 CAT-D07"},
 "WD-BAH-18": {"attack_ap": 1, "reload_ap_per_shot": 2, "src": "VI.5.3 CAT-D08"},
 "WF-PRE-18": {"attack_ap": 2, "capacity": 5, "mag_swap_ap": 2, "src": "VIII.2.25 CAT-F06: 2 mani; 2 AP; Capacità 5; caricatore 2 AP"},
 "WF-FAS-18": {"attack_ap": 1, "capacity": 20, "mag_swap_ap": 2, "burst_ap": 2, "burst_rounds": 3, "src": "VIII.2.27 CAT-F08: 1 AP; Capacità 20; caricatore 2 AP; VI.5.2 raffica 2 AP/3 cartucce"},
}
cyc = [ (2,0,"Singoli",2,0.00,8.774),(2,0,"Raffiche",1,0.00,6.199),(2,2,"Singoli",2,0.00,4.168),(2,2,"Raffiche",1,0.00,2.944),
        (2,9,"Singoli",2,0.00,4.168),(2,9,"Raffiche",1,0.00,2.944),(9,0,"Singoli",3,0.00,13.161),(9,0,"Raffiche",3,0.07,18.597),
        (9,2,"Singoli",3,0.00,8.555),(9,2,"Raffiche",3,0.02,12.088),(9,9,"Singoli",3,0.00,6.251),(9,9,"Raffiche",3,0.01,8.833)]

tables = {
 "_meta": {"source": SRC, "notes": ["Valori trascritti; le percentuali sono quelle stampate (2 decimali, virgola convertita in punto).",
   "weapon_ref_VIII contiene dati di VIII (Sezione_04) necessari a ricostruire VI.15.3: non sono regole del Cap. VI."],
   "counts": {}},
 "time": {"round_seconds": 6, "turns_per_round": 1, "section": "VI.1.1"},
 "grid": {"cell_m": 1, "diagonal_rule": "lecita se almeno una laterale (x+sx,y),(x,y+sy) attraversabile; due laterali bloccate la vietano", "section": "VI.3.1"},
 "diagonal_cost": {"formula_cumulative": "floor(3*N/2)", "formula_incremental": "floor(3*(K+N)/2) - floor(3*K/2)", "sequence": "1,2,1,2,... per round (K azzerato a inizio round)", "section": "VI.3.2"},
 "distance": {"formula": "max(dx,dy) + floor(min(dx,dy)/2)", "uses_K": False, "section": "VI.3.3"},
 "terrain_step_costs": {"section": "VI.3.3", "rows": [
     {"step": "ortogonale", "ordinary_m": 1, "difficult_m": 2}, {"step": "diagonale_dispari", "ordinary_m": 1, "difficult_m": 2}, {"step": "diagonale_pari", "ordinary_m": 2, "difficult_m": 4}]},
 "movement_purchase": {"section": "VI.3.4", "formula": "E = max(0, C - G - P); AP = ceil(E/2); 1 AP = fino a 2 m", "rows": [
     {"E_min": 0, "E_max": 0, "ap": 0, "quota_m": 0}, {"E_min": 1, "E_max": 2, "ap": 1, "quota_m": 2}, {"E_min": 3, "E_max": 4, "ap": 2, "quota_m": 4}, {"E_min": 5, "E_max": 6, "ap": 3, "quota_m": 6}]},
 "movement_factors": {"section": "VI.3.5-VI.3.11, VI.14.3", "rows": [
     {"factor": "Prono (terrestre)", "mult": 2}, {"factor": "Terreno difficile (passo d'ingresso)", "mult": 2}, {"factor": "Prono + terreno difficile", "mult": 4},
     {"factor": "Movimento furtivo (costo base)", "mult": 2}, {"factor": "Sovraccarico moderato COND-007", "mult": 2},
     {"factor": "Nuoto (costo base)", "mult": 2}, {"factor": "Arrampicata: per metro verticale", "m_per_m": 2},
     {"factor": "Carretto a mano (movimento personale)", "mult": 2}, {"factor": "COND-008", "mult": None, "effect": "movimento volontario ordinario indisponibile"}],
     "order": "costo diagonale (K) prima dei fattori; ciascun fattore una sola volta"},
 "run": {"section": "VI.3.6", "R_m": 4},
 "jump": {"section": "VI.3.9-10", "formulas": {"long_run": "floor(CAP_bio_M1/2)", "long_standing": "floor(long_run/2)", "ledge_max": "floor(CAP_bio_M1/8)", "ledge_budget": "2*h + costo passo orizzontale"},
     "min_runup_m": 2, "fumble_extra_gross": 2,
     "rows": [{"cap_bio_m1": c, "long_standing_m": a, "long_run_m": b, "ledge_m": h} for c,a,b,h in jumps]},
 "range": {"section": "VI.5.2", "rows": [{"band": "<= R", "penalty": 0}, {"band": "> R e <= M", "penalty": -2}, {"band": "> M", "penalty": None, "available": False}]},
 "cover": {"section": "VI.8.1", "rows": [
     {"id": "COV-000", "covered_pct": 0, "target": 0}, {"id": "COV-003", "covered_pct": 25, "target": -1}, {"id": "COV-001", "covered_pct": 50, "target": -2},
     {"id": "COV-004", "covered_pct": 75, "target": -3}, {"id": "COV-002", "covered_pct": 100, "target": None, "available": False}]},
 "distance_cover": {"section": "VI.8.2", "formula": "p = r + c (poi Anti-Stacking con le altre penalità)", "rows": [
     {"id": "COV-000", "within_R": 0, "R_to_M": -2}, {"id": "COV-003", "within_R": -1, "R_to_M": -3}, {"id": "COV-001", "within_R": -2, "R_to_M": -4},
     {"id": "COV-004", "within_R": -3, "R_to_M": -5}, {"id": "COV-002", "within_R": None, "R_to_M": None}]},
 "damage": {"section": "VI.6.1-2", "formulas": ["PA_eff = max(0, PA - PEN)", "Abs = min(PA_eff, floor(lordo/2))", "dopo_PA = max(0, lordo - Abs)", "PF_persi = min(PF_correnti, netto)"],
     "fixed_damage_values": [1, 2],
     "grid": [{"gross": 2, "PA": 3, "PEN": 0, "PA_eff": 3, "abs": 1, "after": 1}, {"gross": 5, "PA": 3, "PEN": 1, "PA_eff": 2, "abs": 2, "after": 3},
              {"gross": 5, "PA": 3, "PEN": 3, "PA_eff": 0, "abs": 0, "after": 5}, {"gross": 5, "PA": 3, "PEN": 5, "PA_eff": 0, "abs": 0, "after": 5}]},
 "structural": {"section": "VI.6.5", "formulas": ["netto = max(0, lordo - max(0, PA_strutt - PEN))", "IP_persi = min(IP_correnti, floor(netto/2))"]},
 "explosion": {"section": "VI.6.4", "rule": "Schivata riuscita (anche Critico): lordo personale = floor(lordo/2), poi PEN/PA individuali con limite sul lordo ridotto"},
 "falls": {"section": "VI.8.4", "formula": "lordo = 2*max(0, H-1); controllato riuscito: H' = max(0, H-2)", "pen": 0, "type": "Contundente",
     "rows": [{"H_m": h, "gross": g, "gross_controlled": gc, "prone_from_impact": p} for h,g,gc,p in falls]},
 "belay_chain": {"section": "VI.8.5", "arrest_below_m": 1, "min_ip_new_arrest": 3, "ip_loss_per_arrest": 1, "static_only_ip": [1, 2], "max_TAG": 18},
 "apnea": {"section": "VI.8.6", "capacity": "max(1, floor(VIT_corrente/2))", "unit_seconds": 6, "damage_event": "REF-RESP-01: 2 PF diretti per intervallo completo non protetto", "recharge": "6 s continui di aria utile"},
 "instability": {"section": "VI.11", "initial": 3, "periodic": "-1 a fine di ogni round completo successivo (fuori scontro ogni 6 s)", "new_positive_event": -1, "stabilized_hit": "riparte da 3 e -1 => 2"},
 "mounted": {"section": "VI.13.4", "ranged_after_mount_moved": -1},
 "vehicle_cruise": {"section": "VI.14.3", "formula": "B_crociera = floor(5*v/3)  (v in km/h, round 6 s)"},
 "vehicle_conduction_mods": {"section": "VI.14.3", "rows": [{"situation": "Strettoia praticabile o fondo difficile", "target": -1}, {"situation": "Emergenza", "target": -2}, {"situation": "Condizioni estreme ancora possibili", "target": -3}],
     "cruise_stop_target": -2, "avoid_accident_target": -2},
 "vehicle_fire_stability": {"section": "VI.14.4", "rows": [{"state": "Fermato e stabile", "target": 0}, {"state": "In manovra", "target": -1}, {"state": "In crociera", "target": -2}]},
 "vehicle_integrity": {"section": "VI.14.5", "rows": [{"cond": "I > floor(Imax/3)", "effect": "prestazioni registrate"},
     {"cond": "1 <= I <= floor(Imax/3)", "effect": "velocità e budget di manovra x1/2; -1 alle prove di conduzione"}, {"cond": "I = 0", "effect": "fuori servizio"}]},
 "vehicle_incidents": {"section": "VI.14.6", "fumble": "+1 grado (max III)", "rows": [
     {"grade": 0, "gross_per_occupant": 0, "ip_lost": 0, "ref": "Operazione fallita su spazio libero, arresto sicuro possibile"},
     {"grade": 1, "gross_per_occupant": 2, "ip_lost": 1, "ref": "Urto in manovra contro ostacolo ordinario"},
     {"grade": 2, "gross_per_occupant": 4, "ip_lost": 2, "ref": "Urto in crociera o rovesciamento terrestre"},
     {"grade": 3, "gross_per_occupant": 8, "ip_lost": 4, "ref": "Urto grave o traiettoria senza arresto sicuro"}]},
 "regimes_VI_12_2": [{"regime": "Soggetto autonomo", "trait": "bilancio d'azione indipendente", "consequence": "proprie capacità e risorse"},
     {"regime": "Presenza controllata", "trait": "usa il bilancio del controllore entro limiti nominali", "consequence": "nessun secondo bilancio"},
     {"regime": "Dispositivo autonomo", "trait": "innesco/procedura propria", "consequence": "solo funzioni previste, nessun turno completo"}],
 "budget_regimes_VI_15_5": [
     {"subject": "PG o PNG autonomo, compreso animale", "budget": "proprio budget e turno; reazioni autorizzate", "offensive": "max 3 per ciclo AP", "free_move": "per round"},
     {"subject": "Presenza controllata", "budget": "finestra del controllore; costi dedotti da AP controllore e residuo nominale", "offensive": "max 3 condivise", "free_move": "per ciclo AP del controllore"},
     {"subject": "Cavalcatura autonoma", "budget": "budget e turno propri", "offensive": "quota propria", "free_move": "per round"},
     {"subject": "Mezzo", "budget": "operatori nelle proprie finestre con propri AP", "offensive": "quota dell'esecutore", "free_move": "una quota di distanza per round"}],
 "example_VI_15_5": {"A_budget": 2, "B_budget": 2, "A_attacks": 2, "B_defenses": 2, "B_first_turn_AP_expected": 0},
 "hit_single_VI_15_1": {"assumptions": "216 esiti, Critico solo 3, Fumble 18, nessun Dado Esteso", "defense_targets": [6, 9, 12, 15, 18],
     "rows": [{"attack_target": t, "no_defense": v[0], "vs_defense": v[1:]} for t, v in hit.items()]},
 "extended_VI_15_2": {"assumptions": "Target 12 vs 12; Difesa 3D6; dadi estesi solo all'Attacco; CR solo Attacco", "rows": [
     {"config": n, "G": g, "hit_cr3": a, "hit_cr3_4": b, "hit_cr3_5": c, "natural_3": d} for n,g,a,b,c,d in ext]},
 "damage_cycle_VI_15_3": {"assumptions": "PA 3; danno condizionato al colpo", "rows": [
     {"profile": p, "gross": g, "dice": dd, "PEN": pen, "ap_hit": aph, "ap_cycle": apc, "net_mean": nm, "net_per_ap": npa} for p,g,dd,pen,aph,apc,nm,npa in dmg]},
 "weapon_ref_VIII": weapon_ref,
 "cycle_VI_15_4": {"assumptions": "WF-FAS-18; Attacco 15 vs Schivata 15; PA 3; 30 PF; difensore difende i primi attacchi finché ha AP; stop a 0 PF",
     "rows": [{"ap_attacker": "9 o 15" if a == 9 else a, "ap_defender": d, "mode": m, "actions": n, "zero_pf_pct": z, "pf_lost_mean": l} for a,d,m,n,z,l in cyc]},
 "contribution_types_VI_10_4": ["Diretto", "Indiretto"],
 "info_states_VI_10_7": ["Indizio acquisito", "Ipotesi", "Informazione verificata", "Non determinata"],
}
tables["_meta"]["counts"] = {"falls_rows": len(falls), "jump_rows": len(jumps), "cover_rows": 5, "hit_rows": len(hit), "extended_rows": len(ext), "damage_rows": len(dmg), "cycle_rows": len(cyc)}
dump("combat_tables.json", tables)

# ---------------------------------------------------------------- conditions
C = lambda id, name, sec, **k: dict(id=id, name=name, section=sec, **k)
conds = [
 C("COND-001", "Incosciente", "VI.11.1", trigger="vivente portato a 0 PF dal danno", effects=["nessuna azione volontaria, movimento o Difesa ordinaria anche con AP residui", "prova imposta solo se il metodo ammette l'Incoscienza", "protezione d'apnea a 0 (VI.8.6)", "interrompe evocazioni; sospende azioni volontarie del famiglio (VI.12.6)"], ends="recupero legale ad almeno 1 PF"),
 C("COND-002", "Instabile", "VI.11.1-3", counter_initial=3, periodic="-1 a fine di ogni round completo successivo a quello dell'applicazione; fuori scontro ogni 6 s", on_positive_event=-1, at_zero="COND-004", ends="Stabilizzazione o >=1 PF"),
 C("COND-003", "Stabilizzato", "VI.11.4", effects=["contatore fermo", "PF 0 e Incoscienza permangono"], on_positive_event="torna Instabile: 3 poi -1 => 2"),
 C("COND-004", "Morto", "VI.11.2", trigger="Instabilità 0", effects=["non reversibile con mezzi ordinari"]),
 C("COND-005", "Trattenuto da Presa", "VI.7.3", effects=["sospende movimento volontario ordinario di entrambi", "controllore impegna la mano della Presa"], ends="Svincolamento, rilascio, mancato mantenimento, incoscienza/morte del controllore, separazione >1 m, perdita mano/contatto"),
 C("COND-006", "Prono", "VI.7.1", modifiers={"own_physical_attacks": -1, "melee_attacks_against": 1, "ranged_attacks_against": -1, "own_dodge": -1}, movement_mult=2, ends="Rialzarsi 1 AP"),
 C("COND-007", "Sovraccarico moderato", "VI.3.5", movement_mult=2, modifiers={"M-1, M-26, M-31, M-30 Movimento furtivo (metodi corporei)": -2}, note="esclusi attacchi, Parata, Occultamento stazionario, riparazioni; soglie in VIII (XIV.4.1: C < L <= 1,5C)"),
 C("COND-008", "Oltre il limite di spostamento", "VI.3.5", effects=["movimento volontario ordinario indisponibile prima del pagamento"], note="XIV.4.1: L > 1,5C"),
 C("COND-009", "Respirazione impedita", "VI.8.6", effects=["consuma riserva d'apnea a intervalli di 6 s"]),
 C("COND-010", "Apnea esaurita", "VI.8.6", effects=["REF-RESP-01 a ogni intervallo completo non protetto"]),
 C("COND-018", "Emorragia", "VI.9.2", pulses="1-3 (dalla fonte)", pulse_damage="1 PF diretto", first_pulse="fine del successivo turno del soggetto, poi ogni suo turno; fuori scontro ogni 6 s", merge="si conserva il maggior numero di pulsazioni residue", ignores=["PA", "PEN", "rapporti elementari"]),
 C("COND-019", "Stordimento", "VI.9.3", modifiers={"voluntary_actions": -2}, free_move="dimezzato per difetto", duration="fine del prossimo turno del soggetto (se già cominciato, alla sua fine); fuori scontro 6 s", refractory="un proprio turno completo o 6 s", unchanged=["AP", "Iniziativa", "Difese", "prove imposte", "Gate"]),
 C("COND-020", "Paura", "VI.9.4", modifiers={"voluntary_actions_against_source": -2}, duration_max="1 minuto", resist="M-39 all'applicazione; riprova a fine di ogni proprio turno", immunity="24 h stessa fonte se superata", excluded=["Difese", "prove imposte", "fuga", "cure", "aiuto ad altri"]),
 C("COND-021", "Avvelenamento", "VI.9.5", requires="veleno identificato con via, dose, resistenza, latenza, effetto, durata, trattamento"),
 C("COND-022", "Sovraccarico psichico", "VI.9.7", trigger="PS correnti 0", modifiers={"M-12..M-24, M-37..M-53, Lanci (volontarie)": -2}, excluded=["Difese", "prove imposte", "M-9"], ends="PS >= 1 con recupero legale"),
]
hazards = [
 C("VEN-ORD-01", "Tossina debilitante", "VI.9.5", route="ingestione", resist="M-3 → Veleni, 0 AP", latency_min=1, pulses=5, pulse_damage="1 PF diretto ogni minuto", re_resist="non entro 1 ora per la stessa fonte"),
 C("STR-PS-01", "Minaccia letale senza uscita", "VI.9.6", ps_on_fail=1),
 C("STR-PS-02", "Perdita o prima manifestazione", "VI.9.6", ps_on_fail=2),
 C("STR-PS-03", "Manifestazione ostile intensa", "VI.9.6", ps_on_fail=3),
 C("LAC-01", "Passaggio lacerante", "VI.9.8", resist="M-26 → Equilibrio, 0 AP", on_fail="lordo 2 Taglio PEN 0 (PA valida); se netto > 0 Emorragia 3 pulsazioni"),
 C("STN-01", "Impulso disorientante", "VI.9.8", resist="M-20 → Concentrazione, 0 AP", on_fail="Stordimento", once=True),
 C("PAU-01", "Apparizione minacciosa", "VI.9.8", trigger="prima percezione diretta entro 10 m", on_fail="Paura (VI.9.4)"),
 C("REF-RESP-01", "Asfissia", "VI.8.6", damage="2 PF diretti, senza PA/PEN/Difesa"),
 C("REF-CAD-01", "Caduta (REG-CAD-01)", "VI.8.4", damage="2*max(0,H-1) Contundente PEN 0, PA una volta"),
]
stress_rules = {"fumble_extra": 1, "max_per_event": 4, "max_per_scene_person": 6, "same_source_cooldown_h": 24, "scene_end": "10 minuti consecutivi al riparo"}
dump("conditions_combat.json", {
 "_meta": {"source": SRC, "count_conditions": len(conds), "count_hazards": len(hazards),
   "declared": "VI.9.9: COND-001-004 (VI.11), 005-006 (VI.7), 007-008 (VI.3.5), 009-010 (VI.8.6), 018-022 (VI.9.2-7) => 15 condizioni",
   "notes": ["COND-011..017 sono in X; stati ulteriori in XIV (fuori ambito)."]},
 "conditions": conds, "hazards": hazards, "stress_rules_VI_9_6": stress_rules,
 "cross_refs_VI_9_9": {"COND-001..004": "VI.11", "COND-005..006": "VI.7", "COND-007..008": "VI.3.5", "COND-009..010": "VI.8.6", "COND-018..022": "VI.9.2-7", "COND-011..017": "X"}})

# ---------------------------------------------------------------- allies catalog
P = lambda s: [int(x) for x in s.split("/")]
fam = [
 dict(id="FAM-COR", name="Corvo", TAG=2, pillars=P("3/9/2/6/7/4/5/6/8"), PF=4, PS=5, ap_nominal=2, move_m=4, mass_kg=0.15, load_kg=0.0375, macro=P("4/4/5/6/6"), food_portions=0.25, water_L=0.25, locomotion="Cammina; volo ordinario gratuito di 5 m, alternativo alla quota terrestre", auto_ini=8, auto_pwr=72),
 dict(id="FAM-GAT", name="Gatto", TAG=3, pillars=P("4/10/3/7/7/4/6/6/8"), PF=5, PS=6, ap_nominal=2, move_m=5, mass_kg=0.8, load_kg=0.2, macro=P("5/5/5/6/6"), food_portions=0.25, water_L=0.25, locomotion="Cammina; nessuna visione al buio implicita", auto_ini=9, auto_pwr=96),
 dict(id="FAM-RAT", name="Ratto", TAG=1, pillars=P("2/9/1/6/7/3/4/5/8"), PF=4, PS=5, ap_nominal=2, move_m=4, mass_kg=0.1, load_kg=0.025, macro=P("4/4/4/6/5"), food_portions=0.25, water_L=0.25, locomotion="Cammina; passaggi larghi almeno 0,15 m", auto_ini=8, auto_pwr=72),
 dict(id="FAM-SER", name="Serpe", TAG=3, pillars=P("4/8/3/7/7/3/5/4/8"), PF=5, PS=5, ap_nominal=1, move_m=4, mass_kg=0.7, load_kg=0.175, macro=P("5/5/5/5/6"), food_portions=0.25, water_L=0.25, locomotion="Striscia; nessun veleno o strangolamento implicito", auto_ini=8, auto_pwr=90),
 dict(id="FAM-CAN", name="Cane", TAG=6, pillars=P("6/9/6/8/7/4/6/8/8"), PF=6, PS=7, ap_nominal=2, move_m=5, mass_kg=5, load_kg=1.25, macro=P("6/6/6/6/6"), food_portions=0.5, water_L=0.5, locomotion="Cammina; non da sella o da tiro", auto_ini=8, auto_pwr=120),
 dict(id="FAM-ROS", name="Rospo", TAG=1, pillars=P("2/7/1/6/7/3/4/5/7"), PF=4, PS=5, ap_nominal=1, move_m=4, mass_kg=0.1, load_kg=0.025, macro=P("4/4/4/5/5"), food_portions=0.25, water_L=0.25, locomotion="Cammina e nuota in superficie; nessuna respirazione subacquea", auto_ini=7, auto_pwr=63),
]
fam_common = {"PA": 0, "PEN": 0, "attack": {"ap": 1, "macro": "M-5", "gross": 1, "type": "Contundente", "reach_m": 1}, "macro_ids": ["M-1", "M-5", "M-14", "M-31", "M-39"],
              "load_rule": "Carico utile = massa/4; non trasporta PG o creature", "auto_ap_own": "come ap_nominal (VI.16.8)", "GDR": ["Rilevatore", "DPS fisico"]}
evo_fam = [
 dict(family="Custode celeste", ids="EVO-CEL-01..05", mother="INC-BIA-EVO", school="SCU-01 Bianca", damage="Luce", trait="Luce", GDR=["Summoner", "Guardian / Guardiano"], sinc_lines=["SINC-BIA-EVO-SC01-01..08", "SINC-BIA-EVO-SC02-01..08"],
      sc01="Custodia: seguire, sorvegliare, parare per sé; SINC: una Parata nativa M-6 per round, +1 locali I-III, +2 IV-VIII", sc02="Intervento: attaccare o soccorrere/trasportare; SINC: un Attacco nativo M-5 per round, +1 locali I-IV, +2 V-VIII"),
 dict(family="Ombra servitrice", ids="EVO-DEM-01..05", mother="INC-NER-EVO", school="SCU-02 Nera", damage="Oscurità", trait="Oscurità", GDR=["Summoner", "Controller"], sinc_lines=["SINC-NER-EVO-SC01-01..08", "SINC-NER-EVO-SC02-01..08"],
      sc01="Sorveglianza; SINC: una prova nativa M-14 per round o fase", sc02="Conflitto; SINC: un Attacco nativo M-5 per round", bonus="+1 locali I-III, +2 IV-VIII"),
 dict(family="Servo delle ossa", ids="EVO-OSS-01..05", mother="INC-NER-OSS", school="SCU-02 Nera", damage="Magico standard", trait="Nessuno", GDR=["Summoner", "Controller"], sinc_lines=["SINC-NER-OSS-SC01-01..08", "SINC-NER-OSS-SC02-01..08"],
      requires="corpo inerte reale TAG 5-11 entro 1 m", sc01="Trasporto", sc02="Conflitto; un Attacco nativo M-5 per round", bonus="+1 locali I-III, +2 IV-VIII"),
 dict(family="Forma elementare", ids="EVO-ELM-01..05", mother="INC-ELE-EVO", school="SCU-03 Elementare", damage="Primaria Elementare autorizzata", trait="Stessa primaria", GDR=["SupportoMagico", "GridController"], sinc_lines=["SINC-ELE-EVO-SC01-01..08", "SINC-ELE-EVO-SC02-01..08"],
      requires=">=0,1 m3 di materia primaria; focus Elementare", sc01="Trasporto", sc02="Conflitto", bonus="+1 locali I-III, +2 IV-VIII", immunity="primaria e tre sotto-elementi (VII.5.2)"),
]
evo_bodies = [
 dict(body=1, pillars=P("7/7/6/8/7/4/5/4/7"), PF=7, PS=5, ap_nominal=1, ini_nominal=7, move_m=5, load_kg=25, mass_kg=30, gross="1", dice=[], flat=1, macro=P("7/6/6/5/6")),
 dict(body=2, pillars=P("7/8/7/9/7/4/5/4/8"), PF=7, PS=5, ap_nominal=2, ini_nominal=8, move_m=5, load_kg=27, mass_kg=35, gross="1D3", dice=[[1,3]], flat=0, macro=P("8/7/6/6/6")),
 dict(body=3, pillars=P("7/8/8/10/7/4/5/4/8"), PF=8, PS=5, ap_nominal=2, ini_nominal=8, move_m=6, load_kg=29, mass_kg=40, gross="1D4", dice=[[1,4]], flat=0, macro=P("8/7/7/6/6")),
 dict(body=4, pillars=P("7/9/9/11/7/4/5/4/9"), PF=9, PS=5, ap_nominal=2, ini_nominal=9, move_m=6, load_kg=30, mass_kg=45, gross="1D4+1", dice=[[1,4]], flat=1, macro=P("9/8/7/6/6")),
 dict(body=5, pillars=P("7/9/10/12/7/4/5/4/9"), PF=9, PS=5, ap_nominal=2, ini_nominal=9, move_m=6, load_kg=32, mass_kg=50, gross="1D6", dice=[[1,6]], flat=0, macro=P("9/8/8/6/6")),
]
evo_common = {"PA": 0, "PEN": 0, "terrestrial": True, "macro_ids": ["M-5", "M-6", "M-14", "M-31", "M-39"], "attack_ap": 1, "ritual": "MAG-RIT 10 min fuori combattimento, CMP-RIT-01 x1; PM e componente all'avvio, prova al termine",
              "cessation": "a 0 PF, scadenza, congedo o cessazione del controllo: termina senza Instabilità né bottino", "no_rest": True}
recall = [(1,"Principale e locale",11,1,4,1),(2,"Principale e locale",12,1,5,2),(3,"Principale e locale",13,2,6,2),(4,"Principale e locale",14,2,7,3),
          (5,"Principale e locale",15,3,9,3),(6,"Solo locale",16,4,11,5),(7,"Solo locale",17,4,13,7),(8,"Solo locale",18,5,15,10)]
pact = [(1,"Principale e locale",11,3,3),(2,"Principale e locale",12,4,4),(3,"Principale e locale",13,5,5),(4,"Principale e locale",14,6,6),
        (5,"Principale e locale",15,7,8),(6,"Solo locale",16,7,10),(7,"Solo locale",17,8,12),(8,"Solo locale",18,8,14)]
def npc(id, name, pil, PF, PS, PM, AP, ini, mv, vs, vis, pp, spell, load, gdr, macros, kit, PA, pwr_p, pwr_m, I, E, tot, qi, qe, extra=None):
    d = dict(id=id, name=name, pillars=P(pil), PF=PF, PS=PS, PM=PM, AP=AP, initiative=ini, move_m=mv, vs_kmh=vs, vision_m=vis, PP=pp, SPELL=spell, load_kg=load, GDR=gdr,
             macros=macros, kit=kit, PA=PA, pwr={"pillars": pwr_p, "macro": pwr_m, "dev": 0, "I": I, "E": E, "total": tot, "quota_I_pct": qi, "quota_E_pct": qe})
    if extra: d.update(extra)
    return d
npcs = [
 npc("PNG-N01","Testimone locale","7/7/7/8/7/7/8/8/7",7,7,7,2,7,5,4,8,7,3,27,["Comunicatore"],{"M-14":7,"M-37":7,"M-38":7,"M-39":7,"M-47":7,"M-31":7},{"OGG-021":1,"OGG-022":1},0,198,42,240,1,241,99.59,0.41),
 npc("PNG-N02","Custode degli accessi","10/9/10/10/7/8/8/7/8",10,7,7,2,8,6,5,9,7,3,40,["Tank fisico","Rilevatore"],{"M-5":10,"M-6":10,"M-8":10,"M-14":9,"M-31":8,"M-39":7,"M-45":8},{"WM-01":1,"ARM-001":1,"OGG-021":1,"OGG-022":1},1,231,62,293,20,313,93.61,6.39,
     {"weapon": "WM-01 randello: M-5 10, 1 AP, 2 Contundente, PEN 0, portata 1 m; Parata M-6 10"}),
 npc("PNG-N03","Soccorritore di zona","7/8/7/10/7/9/8/8/10",7,7,7,2,9,5,5,10,8,4,27,["Curatore"],{"M-9":10,"M-10":9,"M-14":9,"M-20":10,"M-31":8,"M-39":7,"M-38":8},{"OGG-002":1,"OGG-029":1,"OGG-030":4,"OGG-021":1,"OGG-022":1},0,222,61,283,3,286,98.95,1.05),
 npc("PNG-N04","Archivista","7/7/7/7/8/10/10/8/11",7,8,7,2,9,5,4,11,9,4,27,["Archivista","Analista"],{"M-13":10,"M-16":10,"M-17":10,"M-21":9,"M-24":10,"M-31":8,"M-39":9},{"OGG-021":1,"OGG-022":1,"OGG-026":1},0,225,66,291,2,293,99.32,0.68),
 npc("PNG-N05","Tecnico di manutenzione","8/11/7/8/7/9/7/7/10",7,7,7,2,10,6,5,10,8,4,29,["Diagnosta","Riparatore"],{"M-25":9,"M-32":10,"M-33":10,"M-36":10,"M-23":9,"M-31":10,"M-39":7},{"OGG-035":1,"OGG-036":1,"OGG-038":1,"OGG-042":1,"OGG-037":2},0,222,65,287,3,290,98.97,1.03),
 npc("PNG-N06","Guida del territorio","8/9/8/9/8/10/8/7/9",8,7,7,2,9,6,5,10,8,4,31,["Navigatore","Scout"],{"M-1":8,"M-3":9,"M-11":9,"M-14":9,"M-30":9,"M-31":9,"M-39":8},{"OGG-023":1,"OGG-024":1,"OGG-021":1,"OGG-022":1},0,228,61,289,3,292,98.97,1.03),
 npc("PNG-N07","Mediatore indipendente","7/7/7/8/8/9/11/11/9",7,11,7,2,8,5,4,10,10,4,27,["Mediatore"],{"M-37":10,"M-38":10,"M-39":9,"M-40":11,"M-45":9,"M-47":10,"M-31":8},{"OGG-021":1,"OGG-022":1},0,231,67,298,1,299,99.67,0.33),
 npc("PNG-N08","Intermediario dei bassifondi","8/10/7/8/7/10/9/10/8",7,9,7,2,9,6,5,10,9,4,29,["Comunicatore","Negoziatore"],{"M-30":10,"M-31":10,"M-37":9,"M-39":8,"M-40":9,"M-42":9,"M-46":10},{"OGG-021":1,"OGG-022":1},0,231,65,296,1,297,99.66,0.34),
 npc("PNG-N09","Osservatore delle anomalie","7/8/7/8/11/11/10/9/10",7,9,9,2,9,5,5,11,10,5,27,["Rilevatore","Analista"],{"M-14":9,"M-39":10,"M-49":10,"M-50":10,"M-51":11,"M-52":9,"M-53":11,"M-31":9},{"OGG-026":1,"OGG-021":1,"OGG-022":1,"OGG-032":2},0,243,79,322,3,325,99.08,0.92),
 npc("PNG-N10","Sorvegliante itinerante","9/11/9/9/7/10/8/8/10",9,7,7,2,10,7,6,11,9,4,35,["Scout"],{"M-14":9,"M-22":9,"M-29":10,"M-30":10,"M-31":10,"M-39":7,"M-11":10},{"OGG-025":1,"OGG-023":1,"OGG-021":1,"OGG-022":1},0,243,65,308,3,311,99.04,0.96),
]
def cav(id, name, role, pil, PF, PS, PM, AP, ini, mv, vs, vis, pp, spell, macros, mass, sil, C, T, kick, kickd, kickf, food, water, waterhot, rec, pwr_p, pwr_m, I):
    return dict(id=id, name=name, role=role, pillars=P(pil), PF=PF, PS=PS, PM=PM, AP=AP, initiative=ini, move_m=mv, vs_kmh=vs, vision_m=vis, PP=pp, SPELL=spell,
                macros=macros, mass_kg=mass, silhouette_m=sil, C_kg=C, seats=1, T_kg=T, PA=0, kick={"macro": "M-5", "value": macros["M-5"], "ap": 1, "gross": kick, "dice": kickd, "flat": kickf, "type": "Contundente", "PEN": 0, "reach_m": 1},
                dodge={"macro": "M-31", "value": macros["M-31"], "ap": 1}, forage_kg_24h=food, water_L_24h=water, water_hot_L_24h=waterhot,
                recovery={"PF_per_4h": rec, "PS_per_h": 2, "PM_per_h": 2}, pwr={"pillars": pwr_p, "macro": pwr_m, "dev": 0, "I": I, "E": 0, "total": I})
cavs = [
 cav("CAV-001","Asino","Basto e monta leggera","12/9/10/12/7/4/8/6/8",12,7,7,2,8,6,6,7,6,3,{"M-1":10,"M-3":9,"M-5":6,"M-14":6,"M-26":9,"M-31":6,"M-39":7},250,[1.8,0.7,1.5],62.5,0,"2",[],2,5,20,30.0,4,198,35,233),
 cav("CAV-002","Pony","Monta leggera e piccoli carichi","11/11/10/11/7/4/7/6/8",11,6,7,2,9,7,6,7,6,3,{"M-1":9,"M-3":8,"M-5":6,"M-14":6,"M-26":10,"M-31":7,"M-39":7},300,[2,0.8,1.6],75,0,"2",[],2,6,25,37.5,3,195,41,236),
 cav("CAV-003","Mulo","Basto monta e traino leggero","14/10/12/14/7/4/8/6/8",16,7,7,2,9,7,7,7,6,3,{"M-1":11,"M-3":10,"M-5":7,"M-14":7,"M-26":10,"M-31":7,"M-39":7},400,[2.4,0.9,1.8],100,250,"1D3",[[1,3]],0,8,30,45.0,4,219,59,278),
 cav("CAV-004","Cavallo da sella","Monta e spostamento del cavaliere","13/14/13/14/7/4/7/7/9",16,7,7,2,11,8,8,7,6,3,{"M-1":10,"M-3":10,"M-5":7,"M-14":7,"M-26":13,"M-31":9,"M-39":7},500,[2.5,1,1.9],125,0,"1D3",[[1,3]],0,10,35,52.5,4,252,63,315),
 cav("CAV-005","Cavallo da tiro","Traino pesante basto e monta compatibile","16/10/15/15/7/4/8/6/8",21,7,7,2,9,8,7,7,6,3,{"M-1":12,"M-3":11,"M-5":8,"M-14":7,"M-26":11,"M-31":7,"M-39":7},700,[2.8,1.1,2.1],175,500,"1D4",[[1,4]],0,14,45,67.5,5,237,63,300),
]
setups = [
 dict(cav="CAV-001", mode="Monta", harness_kg=4.5, cap_kg=58, price_cr=46.00, E=2, total=235),
 dict(cav="CAV-001", mode="Basto", harness_kg=3, cap_kg=59.5, price_cr=38.00, E=1, total=234),
 dict(cav="CAV-002", mode="Monta", harness_kg=4.5, cap_kg=70.5, price_cr=76.00, E=2, total=238),
 dict(cav="CAV-002", mode="Basto", harness_kg=3, cap_kg=72, price_cr=68.00, E=1, total=237),
 dict(cav="CAV-003", mode="Monta", harness_kg=4.5, cap_kg=95.5, price_cr=106.00, E=2, total=280),
 dict(cav="CAV-003", mode="Basto", harness_kg=3, cap_kg=97, price_cr=98.00, E=1, total=279),
 dict(cav="CAV-003", mode="Tiro", harness_kg=5, vehicle="VCL-012", vehicle_kg=80, cargo_kg=170, vehicle_loaded_max_kg=250, price_cr=255.00, E_cav=1, E_vcl=5, total=284),
 dict(cav="CAV-004", mode="Monta", harness_kg=4.5, cap_kg=120.5, price_cr=136.00, E=2, total=317),
 dict(cav="CAV-004", mode="Basto", harness_kg=3, cap_kg=122, price_cr=128.00, E=1, total=316),
 dict(cav="CAV-005", mode="Monta", harness_kg=4.5, cap_kg=170.5, price_cr=196.00, E=2, total=302),
 dict(cav="CAV-005", mode="Basto", harness_kg=3, cap_kg=172, price_cr=188.00, E=1, total=301),
 dict(cav="CAV-005", mode="Tiro", harness_kg=5, vehicle="VCL-012", vehicle_kg=80, cargo_kg=250, vehicle_loaded_max_kg=330, price_cr=345.00, E_cav=1, E_vcl=5, total=306),
]
trailer = [
 dict(cav="CAV-003", ip_band_full="6-3", vs_full=5.25, move_full=5, ip_band_low="2-1", vs_low=2.625, move_low=2, low_mod_M43=-1, silhouette_m=[5.9,1.4,1.8], link_m=1),
 dict(cav="CAV-005", ip_band_full="6-3", vs_full=5.25, move_full=6, ip_band_low="2-1", vs_low=2.625, move_low=3, low_mod_M43=-1, silhouette_m=[6.3,1.4,2.1], link_m=1),
]
bard = {"BAR-001": {"mass_kg": 6, "pwr": 7}, "BAR-002": {"mass_kg": 12, "pwr": 10}}
bcombo = [
 dict(cav="CAV-001", bar="BAR-001", monta_cap=52, monta_cr=76.00, monta_pwr=242, basto_cap=53.5, basto_cr=68.00, basto_pwr=241),
 dict(cav="CAV-001", bar="BAR-002", monta_cap=46, monta_cr=106.00, monta_pwr=245, basto_cap=47.5, basto_cr=98.00, basto_pwr=244),
 dict(cav="CAV-002", bar="BAR-001", monta_cap=64.5, monta_cr=106.00, monta_pwr=245, basto_cap=66, basto_cr=98.00, basto_pwr=244),
 dict(cav="CAV-002", bar="BAR-002", monta_cap=58.5, monta_cr=136.00, monta_pwr=248, basto_cap=60, basto_cr=128.00, basto_pwr=247),
 dict(cav="CAV-003", bar="BAR-001", monta_cap=89.5, monta_cr=136.00, monta_pwr=287, basto_cap=91, basto_cr=128.00, basto_pwr=286, tiro_body_kg=11, tiro_cargo=170, tiro_cr=285.00, tiro_pwr=291),
 dict(cav="CAV-003", bar="BAR-002", monta_cap=83.5, monta_cr=166.00, monta_pwr=290, basto_cap=85, basto_cr=158.00, basto_pwr=289, tiro_body_kg=17, tiro_cargo=170, tiro_cr=315.00, tiro_pwr=294),
 dict(cav="CAV-004", bar="BAR-001", monta_cap=114.5, monta_cr=166.00, monta_pwr=324, basto_cap=116, basto_cr=158.00, basto_pwr=323),
 dict(cav="CAV-004", bar="BAR-002", monta_cap=108.5, monta_cr=196.00, monta_pwr=327, basto_cap=110, basto_cr=188.00, basto_pwr=326),
 dict(cav="CAV-005", bar="BAR-001", monta_cap=164.5, monta_cr=226.00, monta_pwr=309, basto_cap=166, basto_cr=218.00, basto_pwr=308, tiro_body_kg=11, tiro_cargo=250, tiro_cr=375.00, tiro_pwr=313),
 dict(cav="CAV-005", bar="BAR-002", monta_cap=158.5, monta_cr=256.00, monta_pwr=312, basto_cap=160, basto_cr=248.00, basto_pwr=311, tiro_body_kg=17, tiro_cargo=250, tiro_cr=405.00, tiro_pwr=316),
]
dump("allies_catalog.json", {
 "_meta": {"source": SRC, "section": "VI.16", "declared_counts": {"npc_civili": 10, "fam_models": 6, "evo_bodies": 20, "cav": 5, "mount_setups": 12, "barding_combos": 10},
   "counts": {"npc_civili": len(npcs), "fam_models": len(fam), "evo_bodies": len(evo_fam) * len(evo_bodies), "cav": len(cavs), "mount_setups": len(setups), "barding_combos": len(bcombo)},
   "pillar_order": "STR/COO/TAG/VIT/FAT/INT/EGO/CAR/COG", "notes": ["FAM: macro nell'ordine M-1/M-5/M-14/M-31/M-39; EVO: M-5/M-6/M-14/M-31/M-39.",
     "PWR intrinseco = 3*somma Pilastri>=7 + somma Macro>=7 (VI.16.7, VI.16.9.3).", "Prezzi e E delle dotazioni rinviano a VIII (non verificabili qui)."]},
 "controlled_common_VI_16_1": {"command_range_m": 5, "extended_range_m": {"CAP-SCU06-04-1": 10, "CAP-SCU06-04-2": 20}, "general_use_value": "min(6, CAP attuale) conservando i mezzi punti", "one_active_presence": True},
 "familiar_common": fam_common, "familiars": fam,
 "evo_common": evo_common, "evo_families": evo_fam, "evo_bodies": evo_bodies,
 "recall_grades_VI_16_4": [{"grade": g, "kind": k, "cap_magic_min": c, "body": b, "pm": pm, "duration_min": du, "pwr": 5, "buy": "1 G + 1 Conoscenza"} for g,k,c,b,pm,du in recall],
 "pact_grades_VI_16_5": [{"grade": g, "kind": k, "cap_scu06_min": c, "tag_max": t, "pm": pm, "ritual_min": 30, "consumes": "OGG-006 x1", "pwr": 5} for g,k,c,t,pm in pact],
 "pwr_lines_VI_16_6": {"principal_grades": 5, "local_grades": 8, "pwr_per_grade": 5, "declared_total": 65},
 "custom_familiar_VI_16_5": {"talent": "TAL-P-MAG-FAM", "req_mean_FAT_CAR_VIT": 13, "max_transfer_points": 2, "pillar_delta_max": 2, "pillar_range": [1, 11], "macro_rule": "min(6, floor(media Pilastri del nodo))", "pm_extra": 2, "ritual_min": 30},
 "npc_common": {"relation": "Neutra", "dodge_ap": 1, "REF-NU": {"ap": 1, "reach_m": 1, "gross": 2, "PEN": 0}, "PA": 0, "reward_pexp": 0, "ip_start": {"OGG": 3, "WM-01": 6, "ARM-001": 6}},
 "npcs": npcs,
 "mounts": cavs, "mount_setups_VI_16_9_4": setups, "trailer_performance": trailer, "trailer_rule": "Movimento = floor(Mov*3/4); a IP 2-1 floor(Mov*3/4*1/2); Vs = Vs*3/4 (o *3/8) esatta",
 "bardings": bard, "barding_combos_VI_16_9_5": bcombo})
print("JSON scritti in", D)
