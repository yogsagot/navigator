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
