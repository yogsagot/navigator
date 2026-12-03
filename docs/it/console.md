# La riga di comando e la console

Sotto i pannelli c'è una riga di comando, e dietro le finestre c'è una console: un terminale in cui gira la tua
shell.

## La riga di comando

Tutto ciò che digiti mentre un pannello ha la tastiera va nella riga di comando. `Enter` lo esegue nella shell,
nella directory del pannello attivo, e l'output appare nella console.

![La riga di comando con 'cat s' digitato e l'elenco dei due nomi che lo completano](shots/completion.svg)

| Tasto | Cosa fa |
|---|---|
| `Enter` | Esegue il comando |
| `Ctrl+Enter` | Mette sulla riga il nome del file sotto il cursore |
| `Ctrl+E`, `Ctrl+X` | Richiamano il comando precedente e il successivo |
| `Tab` | Completa la parola che stai digitando, quando la riga contiene del testo |
| `Esc` | Svuota la riga |

Mentre la riga contiene del testo, `Left`, `Right`, `Home` ed `End` la modificano. `Enter` su un programma in un
pannello lo esegue.

Dopo un comando i pannelli rileggono le loro directory, e il pannello attivo segue la shell se il comando ha
cambiato directory.

## La console

`Ctrl+O` nasconde le finestre e mostra la console; `Ctrl+O` di nuovo le riporta. Mentre le finestre sono nascoste
i tasti vanno alla shell, o al programma che vi è in esecuzione.

![La console: due comandi digitati al prompt della shell, ls -l e git status --short, con il loro output, e la riga di comando in basso](shots/console.svg)

`Shift+PgUp` e `Shift+PgDn` scorrono all'indietro ciò che la console ha mostrato, e `Shift+Up` e `Shift+Down`
scorrono di una riga.

Mentre un programma è in esecuzione nella console riceve ogni tasto, `F1` e `F10` compresi; esci prima dal
programma nel modo che gli è proprio.

## Un comando in una finestra

Un comando può essere eseguito in una finestra tutta sua, accanto ai pannelli, invece che sulla console. Inizia la
riga di comando con `&`, oppure premi `Shift+Enter` al posto di `Enter`.

![Una shell remota in una finestra intitolata ssh backup@files.example.org: il messaggio di benvenuto del server e un comando df con il suo output](shots/command-window.svg)

Il programma nella finestra riceve ogni tasto tranne quelli che portano in primo piano un'altra finestra. Quando
termina, la finestra conserva il suo output e il titolo dice come è terminato; `Esc` o `Enter` la chiudono.
Chiudere la finestra mentre il programma è in esecuzione termina il programma.

*Utilità > Shell remota* apre in una finestra di questo tipo una shell su un server, in un container o su un
dispositivo.

## Eseguire un comando

*File > Esegui comando OS* chiede un comando su una riga che condivide la cronologia della riga di comando.

- *In una finestra* lo esegue in una finestra tutta sua, non sulla console.
- *Ingrandita* apre quella finestra su tutto il desktop.
- *Modale* tiene la tastiera in quella finestra finché non viene chiusa.

## Cronologia dei comandi

`Alt+F8`, o *Utilità > Cronologia comandi*, elenca i comandi che hai digitato, il più recente per ultimo.

![Il riquadro Cronologia comandi: sei comandi, il primo segnato come conservato, e i pulsanti Esegui, Inserisci, Modifica, Elimina e Annulla](shots/command-history.svg)

- *Esegui*, o `Enter`, esegue il comando sotto il cursore.
- *Inserisci* lo mette sulla riga di comando senza eseguirlo.
- *Modifica* lo cambia in un riquadro; il comando modificato diventa il più recente.
- *Elimina*, o `Del`, lo rimuove dalla cronologia.

Ciò che digiti sull'elenco va nella riga *Filtro* sopra di esso, e l'elenco mostra solo i comandi che contengono il
testo, senza distinguere maiuscole e minuscole; `Esc` la svuota, e così anche la *X* accanto.

*Utilità > Ricerca fuzzy cronologia*, `Alt+Shift+F8`, cerca con `fzf` tra i comandi digitati qui e nella shell.

## Cronologie dei file

`Alt+PgDn` elenca i file visti in precedenza e `Alt+PgUp` i file modificati in precedenza; nel menu *Utilità* sono
*Cronologia visore* e *Cronologia editor*. *Apri* riapre il file sotto il cursore, ed *Elimina voce* lo rimuove
dall'elenco.
