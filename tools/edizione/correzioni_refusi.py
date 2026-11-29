"""Refusi verificati nel testo LB1 (Markdown). Formato: (chiave_file, testo_errato, testo_corretto, occorrenze_attese)."""
TYPOS = [
    # Voci già note
    ("05", "nelil catalogo", "nel catalogo", 1),
    ("05", "dalil catalogo", "dal catalogo", 1),
    ("05", "Negozziatore", "Negoziatore", 4),
    ("01", "Negozziatore", "Negoziatore", 1),
    ("07", "Q3 1 8 m", "Q3 18 m", 1),
    ("07", "Q3 3 6 m", "Q3 36 m", 1),
    # Accordo residuo della sostituzione «la tabella» -> «il catalogo»
    ("05", "catalogo qualitativa di IX.10.10", "catalogo qualitativo di IX.10.10", 1),
    # Ortografia
    ("07", "Portavoce interponde un diaframma", "Portavoce interpone un diaframma", 1),
    # Pedice perso: la formula immediatamente precedente usa C_comune
    ("07", "Ccomune comprende soltanto", "C_comune comprende soltanto", 1),
    # Accordo (record generati da modello in INC-ANI-SEN-SC02)
    ("03", "usa la udito effettiva", "usa l’udito effettivo", 8),
    ("03", "la udito personale è sostituita", "l’udito personale è sostituito", 8),
    # Accordo numero: altrove il manuale usa sempre «1 AP complessivo» / «1 AP totale»
    ("03", "1 AP complessivi", "1 AP complessivo", 53),
    ("03", "1 AP totali", "1 AP totale", 39),
    # Punteggiatura doppia «;.» nelle celle dei Sub-Incantesimi
    ("03", ";. \\| Limiti", ". \\| Limiti", 72),
    # Spazio prima della punteggiatura
    ("04", "P Caldo 0 ; nessuna PA", "P Caldo 0; nessuna PA", 1),
    ("05", "nel Capitolo V . Ogni", "nel Capitolo V. Ogni", 1),
    # Elenchi appiattiti con «; ;» e «: ;»
    (
        "07",
        "La PA nativa: ; si applica soltanto agli eventi che ammettono PA; ; non concede automaticamente Parata; ; non autorizza una seconda protezione non riportata nella scheda; ; non modifica",
        "La PA nativa: si applica soltanto agli eventi che ammettono PA; non concede automaticamente Parata; non autorizza una seconda protezione non riportata nella scheda; non modifica",
        1,
    ),
    (
        "07",
        "stesso ID: ; non si somma; ; non amplia la parte del corpo interessata; ; non prolunga la durata; ; non sposta la scadenza.",
        "stesso ID: non si somma; non amplia la parte del corpo interessata; non prolunga la durata; non sposta la scadenza.",
        1,
    ),
    (
        "07",
        "vengono sospesi: ; Fame; ; Sete; ; accumulo di Fatica; ; Veglia; ; esposizione termica del corpo; ; consumo della riserva d’apnea; ; pulsazioni residue di Emorragia; ; pulsazioni di VEN-ORD-01; ; pulsazioni di Bruciatura; ; recuperi naturali; ; maturazione del sonno utile.",
        "vengono sospesi: Fame; Sete; accumulo di Fatica; Veglia; esposizione termica del corpo; consumo della riserva d’apnea; pulsazioni residue di Emorragia; pulsazioni di VEN-ORD-01; pulsazioni di Bruciatura; recuperi naturali; maturazione del sonno utile.",
        1,
    ),
    ("02", "PWR: si applicano IX e IX e VI.15.6", "PWR: si applicano IX.3, IX.12 e VI.15.6", 1),
]
