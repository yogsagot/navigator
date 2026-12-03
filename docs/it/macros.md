# Macro

Navigator ha due tipi di macro: tasti che registri e riproduci ovunque, e macro scritte in un file per l'editor.

## Macro di tasti

Una macro di tasti è una registrazione di ciò che digiti. Sono nove, numerate da 1 a 9, e vengono conservate da una
sessione all'altra.

| Tasto | Cosa fa |
|---|---|
| `Ctrl+J` `R` da `1` a `9` | Avvia la registrazione in quella macro |
| `Ctrl+J` `R` e una cifra qualsiasi, durante la registrazione | Ferma la registrazione |
| `Ctrl+J` da `1` a `9` | Riproduce quella macro |

Premi i tasti uno dopo l'altro: `Ctrl+J`, poi `R`, poi la cifra. Mentre una macro viene registrata, accanto
all'orologio appare `>MACRO<`.

Viene registrato tutto ciò che digiti, e anche ciò che incolli, in qualunque finestra o finestra di dialogo. La
registrazione non si può avviare né fermare mentre è aperta una finestra di dialogo, quindi apri il riquadro dopo aver
avviato e chiudilo prima di fermare.

Mentre un programma è in esecuzione nella console o in una finestra di comando, `Ctrl+J` va al programma.

## Macro dell'editor

Una macro dell'editor è un elenco di comandi dell'editor con un nome. `Ctrl+J` `0` nell'[editor](editor.md) elenca
le macro per il file in modifica e riproduce quella che scegli.

Le macro stanno in `macros.ini`, che *Opzioni > Configurazione > Macro* apre. Una sezione indica i file a cui sono
destinate le sue macro, con maschere separate da `;`. La sezione `[*]` vale per ogni file.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Ogni riga di una macro è una di queste:

| Riga | Cosa fa |
|---|---|
| `PRINT 'text', n` | Digita il testo, `n` volte; `n` si può omettere |
| `GOTOXY x, y` | Porta il cursore alla colonna `x` della riga `y`, entrambe contate da 0 |
| `GOTOX x`, `GOTOY y` | Si sposta solo alla colonna, o solo alla riga |
| `MARK n`, `GOTO n` | Imposta il marcatore `n`, da 1 a 9, o ci va |
| `Command, n` | Esegue un comando dell'editor, `n` volte |

In `PRINT` il testo si scrive tra apici singoli, e `''` al loro interno è un apice. Fuori dagli apici `^M` è un
carattere di controllo, qui `Enter`, e `#13` è un carattere indicato dal suo codice.

Un comando si scrive con il nome che gli dà DOS Navigator, come `WordLeft`, `MoveUp` o `DelChar`, o con il suo nome in
`keybindings.ini`, come `word_left`. Un nome sconosciuto viene saltato, e ti viene detto quale.

Una riga che inizia con `;` è un commento.
