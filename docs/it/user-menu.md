# Il menu utente e le associazioni dei file

## Il menu utente

`F2` apre un menu di comandi tuoi. Navigator cerca un file chiamato `.navigator-menu.ini` nella directory del
pannello e in ogni directory al di sopra di essa; quello è il menu *locale*. Se non ce n'è nessuno usa quello
*globale*, `menu.ini` nella directory di configurazione di Navigator.

![Il menu utente fornito con Navigator: quattro comandi e cinque sottomenu](shots/user-menu.svg)

Nel menu, `F2` passa dal menu locale a quello globale e viceversa, e `F4` apre nell'editor quello mostrato.
Anche *Opzioni > Menu globale* e *Menu locale* li modificano.

### Scrivere un menu

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` è una voce. Le righe rientrate sotto di essa sono altri comandi della stessa voce.
- `[Name]` inizia un sottomenu, e `[Name/Inner]` uno al suo interno.
- Una riga con il solo `-` è un separatore.
- `~` prima di una lettera la rende il tasto di scelta rapida della voce. Una didascalia che inizia con un tasto da
  `F1` a `F12` seguito da uno spazio si sceglie con quel tasto.

Questi indicano il file sotto il cursore nel pannello attivo:

| Scrivi | Diventa |
|---|---|
| `!` | Il nome senza estensione |
| `.!` | L'estensione, con il punto |
| `!.!` | Il nome completo |
| `!\` | La directory, terminata da `/` |
| `!/` | La directory, senza la `/` finale |
| `!!` | Un `!` |

Gli stessi con `$` al posto di `!` indicano il file nell'altro pannello, quindi scrivi `$$` per un `$` tuo. `%1` è
un file che elenca i nomi marcati del pannello attivo, e `%2` quelli dell'altro pannello.

Da `%3` a `%9` sono parole che ti vengono chieste quando la voce viene eseguita. Una riga `<Title` dà un titolo
alla domanda, e `<=text` inserisce una risposta da cui partire.

I nomi vengono messi tra virgolette per la shell dove serve, quindi non racchiuderli tu tra virgolette. I comandi
vengono eseguiti nella shell della console, come se li avessi digitati tu.

## Associazioni dei file

Altri cinque file nella directory di configurazione dicono come viene trattato ciascun tipo di file. Ognuno ha una
sezione per ogni maschera di file.

| File | Cosa decide | Si modifica da |
|---|---|---|
| `extensions.ini` | Cosa esegue `Enter` per un file | *Opzioni > Estensioni* |
| `viewers.ini` | Cosa esegue `F3` al posto del visore | *Opzioni > Visori* |
| `editors.ini` | Cosa esegue `F4` al posto dell'editor | *Opzioni > Editor* |
| `quickrun.ini` | Cosa eseguono i tasti da `Ctrl+Shift+F1` a `Ctrl+Shift+F10` | *Opzioni > Esecuzione rapida* |
| `highlight.ini` | Come l'editor e il visore colorano un file, e le opzioni dell'editor per quel file | *Opzioni > Evidenziazione* |

`Alt+F3` usa sempre il visore di Navigator. `Alt+F4` usa il programma di `editors.ini` mentre `F4` usa l'editor di
Navigator, e viceversa; vedi [l'editor](editor.md#aprire-un-file). Ciascun file viene scritto con degli esempi la
prima volta che Navigator si avvia. `highlight.ini` è descritto in [Evidenziazione della
sintassi](editor.md#evidenziazione-della-sintassi).
