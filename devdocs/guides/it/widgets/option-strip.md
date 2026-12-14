<!-- source: 0c7682ce2495 -->
# OptionStrip

Una fila di opzioni di una finestra, ciascuna una breve etichetta tra parentesi quadre, accesa quando è attiva e
commutata da un clic, come quelle dell'editor e del visore sulla loro cornice inferiore: `═[↩]═[¶]═`. Ogni voce è un
comando: se è accesa è la risposta di `checks` per quel comando, se è in grigio quella di `enables`, così la striscia e
i menu non possono mai essere in disaccordo.

![Una finestra con una striscia di opzioni sulla cornice inferiore, Wrap accesa e Hidden no](../../en/widgets/shots/option-strip.svg)

## Nel markup

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

Le voci sono degli `OptionItem`, le cui etichette sono dei callable, quindi si danno dalla metà scritta a mano, dopo il
costruttore: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## In Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

La striscia disegna solo le sue voci, nulla tra di esse, quindi su una cornice si vede la linea della cornice stessa.
Prende i colori di ciò in cui si trova; il foglio di stile della libreria non ha alcuna regola che distingua una voce
accesa dalle altre, quindi dagliene una dove si trova:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (il tasto della finestra) e un clic su `[Wrap]` eseguono lo stesso comando, e la striscia si accende in base
alla stessa risposta; nessuno deve dirglielo.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `items` | `()` | Gli `OptionItem`, da sinistra a destra. Sostituiti, mai modificati sul posto. |
| `target` | `None` | Di chi sono le opzioni: il widget da cui parte il comando di un clic, e i cui `checks` ed `enables` rispondono. |
| `room` | `0` | Le colonne disponibili; le voci che le supererebbero vengono omesse, a partire dall'ultima. |
| `used_width` | calcolato | Ciò che occupano le voci mostrate, a cui collegare `width`. |

Un `OptionItem(command, label, lit=None, tooltip=None)`:

| Campo | Che cos'è |
|---|---|
| `command` | Il comando che un clic esegue, una classe o un'istanza. |
| `label` | Un callable che dà il testo tra le parentesi quadre; `""` omette per ora la voce. |
| `lit` | Un callable che sostituisce i `checks` del comando: accesa per un valore anziché per un interruttore. |
| `tooltip` | Un callable che dice che cos'è la voce; il tasto assegnato al suo comando viene aggiunto dopo. |

`option_label(word, (unicode, nerd), glyphs)` sceglie un simbolo che il livello di glifi del terminale sa disegnare,
altrimenti la parola. La parte `::item` accetta gli stati `:checked` (attiva) e `:disabled` (il suo comando non può
essere eseguito).

## Vedi anche

- [`OptionStrip` nel riferimento della libreria](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), sulla cui cornice di solito si trova
- [Eventi, comandi e tasti](../05-events-commands-keys.md) per `checks` ed `enables`
