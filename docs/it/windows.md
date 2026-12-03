# Finestre

Gestori di file, visori, editor e strumenti si aprono ciascuno in una propria finestra sul desktop. Il menu
*Finestra* le dispone.

## Lavorare con le finestre

| Tasto | Che cosa fa |
|---|---|
| `F9` | Va alla finestra successiva |
| `Shift+F9` | Va alla finestra precedente |
| `Alt+0` | Elenca le finestre |
| `Alt+Z` | Ingrandisce la finestra a tutto il desktop, e la riporta indietro |
| `Ctrl+F5` | Sposta la finestra con le frecce, o la ridimensiona con `Shift` e le frecce; `Enter` la lascia così, `Esc` la rimette com'era |
| `Ctrl+F4` | Chiude la finestra |

*Finestra > Affianca* e *Cascata* dispongono tutte le finestre in una volta, e *Chiudi tutte* le chiude tutte. Con
il mouse, trascina una finestra per il bordo superiore, ridimensionala dall'angolo in basso a destra, e fai clic su
una finestra per portarla in primo piano.

Ogni finestra ha un numero, mostrato nell'elenco delle finestre.

## Due viste dello stesso testo

*Finestra > Nuova vista*, o *Editor > File > Nuova vista*, apre una seconda finestra sul testo dell'editor in primo
piano. Entrambe mostrano lo stesso testo: quello che digiti in una compare nell'altra, e condividono una sola
cronologia di annullamento e un solo salvataggio. Ognuna ha il proprio cursore, il proprio scorrimento e il proprio
blocco, così puoi lavorare in due punti di un file lungo contemporaneamente.

## Operazioni in background

Una copia, uno spostamento o un'eliminazione si possono mandare in background con *In background* nella relativa
finestra di avanzamento. Una percentuale sulla barra dei menu mostra allora a che punto è, e un `?` che attende una
risposta. *Finestra > Operazione in background*, o un clic sulla percentuale, riporta in primo piano la finestra di
avanzamento; con più di un'operazione in corso, prima le elenca, dalla più vecchia, con il cursore su una che
attende una risposta.

## Salvare il desktop

*Opzioni > Salva desktop* conserva le finestre aperte: ogni gestore di file con le directory, le viste e
l'ordinamento dei suoi pannelli, ogni editor sul suo file e nella sua posizione, ogni visore sul suo file e nella
sua posizione, ogni tabella sul suo record, la finestra dell'albero, la finestra Volumi, la calcolatrice, il
calendario, e dove si trova ogni finestra. *Opzioni > Carica desktop* chiude le finestre aperte ora e rimette
quelle conservate; il pannello attivo resta nella directory in cui si trova ora, a meno che *Conserva directory*
non sia spuntata nella pagina [Avvio](settings.md#avvio) delle impostazioni. Con *Salva desktop automaticamente*
spuntata lì, il desktop viene salvato quando esci e rimesso all'avvio successivo; le directory indicate sulla
[riga di comando](command-line.md) prevalgono su quelle salvate.

## Elenco delle finestre

`Alt+0`, o *Finestra > Elenco*, elenca le finestre aperte, a partire da quella in primo piano.

![La finestra Gestione finestre con quattro finestre: un editor, un visore, la calcolatrice e il gestore di file](shots/window-list.svg)

- *OK*, o `Enter`, va alla finestra sotto il cursore.
- Una cifra va direttamente alla finestra con quel numero.
- *Chiudi* chiude la finestra sotto il cursore. L'elenco resta aperto, così puoi chiuderne diverse.
- *Annulla* lascia tutto com'è.

## Tavolozza dei comandi

`Alt+Shift+P`, o *Tavolozza comandi* nel menu `≡`, elenca ogni comando valido dove ti trovi: le voci dei menu, tra
cui quelle della finestra attiva, e i comandi eseguibili solo con un tasto. Ognuno è mostrato con il suo tasto, e
quello che ora non può essere eseguito è in grigio.

![La tavolozza dei comandi con 'copy' digitato e i tre comandi corrispondenti](shots/command-palette.svg)

Digita alcune lettere di un comando, nell'ordine, per restringere l'elenco. `Enter` esegue il comando sotto il
cursore, ed `Esc` chiude l'elenco.
