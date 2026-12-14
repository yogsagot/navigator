<!-- source: 0c7682ce2495 -->
# OptionStrip

Eine Reihe der Optionen eines Fensters, jede eine kurze Beschriftung in Klammern, hervorgehoben, solange sie an ist,
und per Klick umgeschaltet, wie die des Editors und des Betrachters auf ihrem unteren Rahmen: `═[↩]═[¶]═`. Jeder
Eintrag ist ein Befehl: Ob er hervorgehoben ist, ist die Antwort von `checks` des Befehls, ob er ausgegraut ist, die
von `enables`, sodass die Leiste und die Menüs nie voneinander abweichen können.

![Ein Fenster mit einer Optionsleiste auf seinem unteren Rahmen, Wrap hervorgehoben und Hidden nicht](../../en/widgets/shots/option-strip.svg)

## In Markup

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

Die Einträge sind `OptionItem`s, deren Beschriftungen aufrufbar sind; sie werden daher aus der handgeschriebenen
Hälfte gesetzt, nach dem Konstruktor: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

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

Die Leiste zeichnet nur ihre Einträge, nichts dazwischen, sodass auf einem Rahmen dessen eigene Linie durchscheint. Sie
übernimmt die Farben dessen, worin sie sitzt; das Stylesheet der Bibliothek hat keine Regel, die einen hervorgehobenen
Eintrag von den übrigen unterscheidet, also geben Sie ihr dort eine, wo sie sitzt:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (die Taste des Fensters) und ein Klick auf `[Wrap]` führen denselben Befehl aus, und die Leiste leuchtet nach
derselben Antwort auf; niemand muss es ihr sagen.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `items` | `()` | Die `OptionItem`s, von links nach rechts. Ersetzt, nie an Ort und Stelle geändert. |
| `target` | `None` | Wessen Optionen es sind: das Widget, von dem der Befehl eines Klicks ausgeht und dessen `checks` und `enables` antworten. |
| `room` | `0` | Die verfügbaren Spalten; Einträge, die darüber hinausgingen, werden weggelassen, der letzte zuerst. |
| `used_width` | berechnet | Was die gezeigten Einträge einnehmen, um `width` daran zu binden. |

Ein `OptionItem(command, label, lit=None, tooltip=None)`:

| Feld | Bedeutung |
|---|---|
| `command` | Der Befehl, den ein Klick ausführt, eine Klasse oder eine Instanz. |
| `label` | Ein Callable, das den Text zwischen den Klammern liefert; `""` lässt den Eintrag vorerst weg. |
| `lit` | Ein Callable, das `checks` des Befehls übersteuert: hervorgehoben für einen Wert statt für einen Schalter. |
| `tooltip` | Ein Callable, das sagt, was der Eintrag ist; die an seinen Befehl gebundene Taste wird dahinter angefügt. |

`option_label(word, (unicode, nerd), glyphs)` wählt ein Symbol, das die Glyphenstufe des Terminals zeichnen kann,
sonst das Wort. Der Teil `::item` kennt die Zustände `:checked` (an) und `:disabled` (sein Befehl kann nicht laufen).

## Siehe auch

- [`OptionStrip` in der Bibliotheksreferenz](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), auf dessen Rahmen sie meist sitzt
- [Ereignisse, Befehle und Tasten](../05-events-commands-keys.md) zu `checks` und `enables`
