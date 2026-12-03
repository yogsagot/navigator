# L'editor

`F4` apre nell'editor il file sotto il cursore. Ogni comando si trova anche nel menu *Editor*, che è sulla barra dei
menu mentre un editor è aperto.

![L'editor su un file Python: il testo colorato, e la riga, la colonna, il fine riga e la codifica sulla cornice inferiore](shots/editor.svg)

## Tasti

| Tasto | Cosa fa |
|---|---|
| `F2` | Salva |
| `Shift+F2` | Salva con un altro nome |
| `Ctrl+F4` | Chiude l'editor; se il testo è stato modificato, prima chiede |
| `Alt+Backspace` | Annulla |
| `Alt+Shift+Backspace` | Ripete |
| `Ctrl+Y` | Elimina la riga |
| `Ctrl+Backspace` | Elimina la parola a sinistra |
| `Ctrl+N` | Inserisce una riga |
| `F7`, `Ctrl+F7` | [Trova e sostituisci](#trova-e-sostituisci) |
| `Alt+G` | [Vai a una riga](#vai-a-una-riga) |
| `Alt+PgUp` | Elenca i file modificati in precedenza |

## Aprire un file

| Tasto o voce | Cosa apre |
|---|---|
| `F4` | Il file sotto il cursore |
| `Alt+F4`, `Ctrl+K`, *File > Modifica > Editor alternativo* | Il file sotto il cursore nell'altro editor: vedi sotto |
| `Shift+F4`, *File > Modifica > Nuovo file* | Un file che indichi in una [finestra di selezione file](dialogs.md#scegliere-un-file). Un nome che ancora non esiste viene creato al salvataggio |
| *File > Modifica > Apri...* | Un file che scegli in una finestra di selezione file, senza bisogno del gestore di file. Un nome che ancora non esiste viene creato al salvataggio |
| `Alt+PgUp` | Un file dall'elenco dei file modificati in precedenza |

`F4` usa l'editor di Navigator, e *Editor alternativo* un altro programma: quello che `editors.ini` indica per il file
([associazioni dei file](user-menu.md#associazioni-dei-file)), altrimenti un elenco degli editor installati che funzionano
nel terminale, come `vim` o `nano`, e quello che scegli gira in una finestra tutta sua. Con *Editor interno* non
spuntato nella pagina [Sistema](settings.md#sistema) delle impostazioni i due tasti si scambiano i ruoli: `F4` esegue il
programma di `editors.ini`, altrimenti `$EDITOR`, e *Editor alternativo* usa l'editor di Navigator. `Ctrl+K` c'è
perché molti gestori di finestre chiudono il terminale con `Alt+F4`.

`F4` su una directory apre i suoi [attributi](file-operations.md#attributi-dei-file).

Un file modificato in precedenza si apre dove l'avevi lasciato.

## Blocchi e appunti

Tieni premuto `Shift` mentre sposti il cursore, o trascina con il mouse, per marcare un blocco.

| Tasto | Cosa fa |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Copia il blocco |
| `Shift+Del`, `Ctrl+X` | Taglia il blocco |
| `Shift+Ins`, `Ctrl+V` | Incolla |
| `Ctrl+Del` | Elimina il blocco |
| `Alt+Shift+I`, `Alt+Shift+O` | Aumenta e riduce il rientro del blocco |
| `Alt+Shift+U`, `Alt+Shift+L` | Mette il blocco in maiuscolo, in minuscolo |
| `Alt+T` | Ordina le righe del blocco |
| `Alt+H` | Nasconde o mostra il blocco |

[Copiare e incollare](clipboard.md) spiega quali tasti per copiare e incollare funzionano in quale terminale.

Il sottomenu *Opzioni* cambia il comportamento di questa finestra, come il rientro automatico, i numeri di riga e
l'evidenziazione della sintassi. Le impostazioni con cui parte un nuovo editor si scelgono nella pagina
[Editor/Visore](settings.md#editorvisore) delle impostazioni.

## Trova e sostituisci

`F7` trova un testo e `Ctrl+F7` lo sostituisce. `Shift+F7` ripete l'ultima ricerca, sostituzione compresa.

Il riquadro si apre con un'ipotesi su ciò che cerchi: il testo marcato se sta su una riga, altrimenti la parola sotto
il cursore.

![Il riquadro Sostituisci dell'editor: il testo da trovare, il nuovo testo, le opzioni, la direzione, l'ambito e l'origine](shots/editor-replace.svg)

- *Testo cercato* è il testo da cercare. `Down` sulla riga apre la cronologia delle ricerche precedenti.
- *Nuovo testo*, quando si sostituisce, è ciò che va messo al suo posto.

### Opzioni

- *Maiuscole/minuscole* distingue le lettere maiuscole dalle minuscole.
- *Solo parole intere* salta una corrispondenza che fa parte di una parola più lunga.
- *Conferma sostituzioni* chiede prima di ogni sostituzione: *Sì*, *No*, *Tutti* per questa e tutte le successive,
  o *Annulla*.

### Dove cercare

- *Direzione*: *Avanti* verso la fine del testo, o *Indietro* verso il suo inizio.
- *Ambito*: *Globale* cerca in tutto il testo, *Testo selezionato* solo nel blocco marcato.
- *Origine*: *Dall'inizio* parte dall'inizio dell'ambito, *Dal cursore* dal cursore.

### Sostituire

*OK* sostituisce la prima corrispondenza. *Sostit. tutto* le sostituisce tutte, e dice quante ne ha sostituite. Ogni
sostituzione si può annullare singolarmente.

### La barra di ricerca

`Ctrl+F` e `Ctrl+R` aprono una barra dentro la finestra dell'editor invece di un riquadro. Trova mentre digiti,
evidenzia ogni corrispondenza sullo schermo, e può cercare con un'espressione regolare.

## Vai a una riga

![Il riquadro Vai alla riga con 120, il numero digitato l'ultima volta, nella sua riga](shots/go-to-line.svg)

`Alt+G` chiede un numero di riga e mette il cursore su quella riga. Le righe si contano da 1. Il riquadro si apre con
il numero digitato l'ultima volta.

## Margini

![Il riquadro Margini: il margine sinistro 0, il margine destro 72 e il rientro del paragrafo 4](shots/margins.svg)

*Editor > Paragrafo > Margini* imposta i tre numeri tra cui lavora la formattazione dei paragrafi. Valgono solo per
questa finestra dell'editor; i valori di partenza vengono dalla configurazione dell'editor.

- *Marg. sinistro* è la colonna da cui parte ogni riga.
- *Margine destro* è l'ultima colonna che una riga può raggiungere.
- *Paragrafo* è la colonna da cui parte la prima riga di un paragrafo.

Per formattare un paragrafo, marcalo come blocco e premi `Alt+J` per giustificarlo, `Alt+L` per allinearlo al margine
sinistro, `Alt+R` a quello destro, o `Alt+C` per centrarlo. L'intero blocco è trattato come un solo paragrafo.

## Evidenziazione della sintassi

L'editor e il visore colorano il testo di un programma, di una pagina web, di un file di configurazione e di molti
altri secondo ciò che ogni parte è. Quale colorazione riceve un file lo decide il suo nome, in `highlight.ini`, e per
uno script senza un'estensione nota la sua prima riga, come `#!/bin/sh`: *Opzioni > Evidenziazione* apre quel file
nell'editor.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Ogni sezione è una [maschera di file](panels.md#maschere-di-file). La prima sezione che corrisponde al file e indica un
  `lexer` sceglie il linguaggio; un file che nessuna sezione prende è lasciato all'ipotesi di Pygments.
- `lexer` indica il linguaggio, con il nome che gli dà Pygments (`python3 -m pygments -L lexers` li elenca). `none`
  non colora nulla; `auto` lascia che Pygments indovini dal nome e dal contenuto.
- Una sezione può anche impostare le opzioni dell'editor per quei file, con i nomi che hanno nella sezione `[editor]`
  di `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` e altre. Ognuna viene dalla prima sezione corrispondente che la imposta. I commenti del file stesso le
  elencano tutte. Un file modificato in precedenza mantiene le opzioni con cui era stato lasciato.

Per una sola finestra, *Editor > Tipo di file* (`Ctrl+Shift+H`) sceglie un altro linguaggio, e *Editor > Opzioni >
Evidenzia sintassi* spegne e riaccende la colorazione. I colori sono quelli del tema.

## Anteprima affiancata

*Editor > Opzioni > Anteprima affiancata* (`Ctrl+Shift+P`, o `‖` sulla cornice inferiore) mostra un file Markdown o HTML reso a destra del suo testo,
come lo mostra la [vista markup](viewer.md#cosa-mostra-in-modo-speciale) di `F3`, e lo tiene al passo con ciò che digiti. Il lato reso segue il testo:
la sua cima è la parte in cui si trova la prima riga del testo sullo schermo. Trascina la linea tra i due per allargare
l'uno o l'altro lato; un doppio clic li divide di nuovo a metà. Per gli altri file la voce è in grigio. Un file si
riapre con la divisione come l'avevi lasciata.

![L'editor su un file Markdown: il testo a sinistra, le stesse note rese a destra](shots/editor-preview.svg)

## Language server

Un language server è un programma che capisce un linguaggio -- Python, C, Rust, Go, TypeScript e altri -- e dice che
cosa non va in un testo mentre lo si scrive. Con *Editor > Opzioni > Language server* attivato, l'editor apre il testo
sul server per il suo tipo di file, gli invia ciò che digiti, e sottolinea ciò che il server segnala. Con *Numeri di
riga* attivato, un segno accanto al numero indica la riga: un errore, un avviso o una nota.

Il server conosce anche i nomi nel testo: dove ciascuno è definito, dove è usato, e che cos'è.

| Tasto | Cosa fa |
|---|---|
| `Alt+Down` | Va al problema successivo, ripartendo dal primo; il suo messaggio appare di passaggio |
| `Alt+Up` | Va a quello precedente |
| `F12` | Va dove è definito il nome sotto il cursore, aprendone il file se è un altro -- in un progetto, in una scheda della finestra del progetto; più punti vengono proposti in un riquadro |
| `Shift+F12` | Ogni punto in cui è usato il nome sotto il cursore, in un riquadro; scegline uno per andarci |
| `Ctrl+Alt+Left` | Torna al punto da cui si è partiti con l'ultimo `F12` o riferimento; di nuovo per quello prima |
| `Ctrl+Shift+I` | Ciò che il server dice del nome sotto il cursore -- il suo tipo, la sua documentazione -- accanto a esso, fino al tasto successivo |
| `Ctrl+Space` | I nomi che possono andare al cursore, in un riquadro sotto di esso; digitando si restringe l'elenco, `Enter` mette quello scelto al posto del nome iniziato. Se ce n'è uno solo, entra subito |
| `Ctrl+Shift+Space` | La chiamata in cui si trova il cursore: i suoi parametri, con quello che si sta digitando messo in risalto |
| `Ctrl+Alt+L` | Impagina il testo come fa il server: rientri, spazi, a capo. Con un blocco marcato, solo le sue righe, se il server lo sa fare |
| `Shift+F6` | Rinomina il nome sotto il cursore: chiede il nuovo nome, poi lo cambia ovunque sia usato |
| `Alt+Enter` | Ciò che il server propone di fare qui -- correggere il problema sotto il cursore, mettere in ordine gli import -- in un riquadro; scegline uno per farlo |

Ciò che questi comandi cambiano viene cambiato nell'editor, mai direttamente sul disco: un file raggiunto dalla
modifica che non è aperto viene aperto in una finestra tutta sua, con il testo cambiato e non salvato, così puoi
guardarlo e salvarlo -- o annullare lì, un passo per ogni file. Un completamento che richiede un import lo porta con
sé, nello stesso passo di annullamento.

Una parte arriva da sola mentre digiti: dopo un `.` si apre il riquadro dei nomi, e dopo una `(` i parametri della
chiamata compaiono accanto al cursore e ti seguono dall'uno all'altro mentre digiti le virgole -- quali caratteri lo
facciano è una scelta del server.

Sono tutti in *Editor > Language server* e, con un clic destro nel testo, in *Strumenti del language server*, insieme a
*Problemi* (`Ctrl+Alt+P`), che elenca ogni problema in un riquadro da cui sceglierne uno. Anche fermare il mouse su una parola sottolineata ne mostra il messaggio. `Ctrl+Shift+I` e
`Ctrl+Shift+Space` arrivano a Navigator solo in un terminale che parla il protocollo di tastiera di kitty; altrove usa
il menu.

L'opzione è disattivata per un nuovo editor; *Language server* in *Opzioni > Configurazione > Editor/Visore* la attiva
per tutti. Quale server gira per quale file è scritto in `lsp.ini`, accanto a `navigator.ini`, che *Opzioni > Language
server* apre:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Ogni sezione è una [maschera di file](panels.md#maschere-di-file); la prima che corrisponde al file sceglie il server.
- `command` è la riga di comando del server. Vuota, o `none`, significa nessun server per quei file.
- `language` è il nome del linguaggio come lo conoscono i server.
- `roots` indica i file o le cartelle che segnano la cartella principale di un progetto, cercati a partire dalla
  cartella del file verso l'alto. Un server viene avviato una volta per ogni progetto e condiviso da tutti i suoi file,
  e fermato un minuto dopo la chiusura del suo ultimo file.

Il file elenca i server più comuni: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` e `jdtls`. Non fanno parte di Navigator: installa quelli che vuoi. Se
uno non è installato, lo si dice una volta sola, quando un file lo chiede per la prima volta. Solo i file sul disco
vengono aperti su un server; un file su un'unità remota o in un archivio si modifica come prima.

## Progetti

![Un progetto: l'albero della sua cartella a sinistra, due file in schede, e il testo del secondo](shots/project.svg)

*File > Gestione progetti > Apri* sceglie una cartella da un [albero](trees.md#cambiare-directory) e la apre come
progetto: una finestra dell'editor con i file della cartella in un albero a sinistra e una scheda per ogni file aperto
sopra il testo. La cartella può essere sul disco o in qualunque posto raggiunga un pannello, come un server SFTP, un
archivio o un container; un file di un'altra unità viene prelevato e rimesso al suo posto quando lo salvi, come fa lì
`F4`.

| Tasto o mouse | Cosa fa |
|---|---|
| `Enter` o un doppio clic su un file nell'albero | Lo apre in una scheda, o porta avanti la sua scheda |
| `Enter` su una directory, `+`, `-` | Apre o chiude il ramo |
| `Alt+F1` | Passa tra l'albero e il testo |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | La scheda successiva, quella precedente |
| Un clic su una scheda | Mostra il suo file |
| Un clic sulla `×` di una scheda | La chiude; se il testo è stato modificato, prima chiede |
| Trascinare una scheda | La sposta lungo la striscia |
| Un clic destro su una scheda | *Chiudi*, *Chiudi tutte*, *Chiudi le altre* |
| Trascinare la linea tra l'albero e il testo | Allarga o restringe l'albero; un doppio clic lo riporta com'era |
| `Ctrl+R`, `Ctrl+H` nell'albero | Rilegge l'albero; mostra o nasconde i file che iniziano con un punto |

Ogni scheda tiene il proprio cursore, il proprio blocco, i propri marcatori e il proprio annullamento, e `F2`, la
ricerca e il menu *Editor* agiscono sulla scheda mostrata. `Ctrl+F2` salva ogni scheda modificata. Chiudere la
finestra chiede a turno di ogni file modificato.

*File > Gestione progetti > Elenco* elenca i progetti aperti in precedenza, i più recenti prima, come fa l'elenco dei
file modificati in precedenza (`Space` ne fissa uno, `Delete` lo dimentica). Un progetto si riapre come l'avevi
lasciato: le sue schede, quella mostrata, la posizione in ogni file, la larghezza dell'albero e i suoi rami aperti. Gli ultimi cinque progetti aperti sono elencati anche in fondo al menu *Gestione progetti* stesso, numerati da `1` a `5`.
