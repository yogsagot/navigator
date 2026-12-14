<!-- source: 0c7682ce2495 -->
# OptionStrip

En række af et vindues indstillinger, hver en kort etiket i klammer, tændt mens den er slået til og skiftet med et
klik, som editorens og fremviserens er på deres nederste ramme: `═[↩]═[¶]═`. Hvert punkt er en kommando: om det er
tændt, er kommandoens `checks`-svar, om det er gråt, dens `enables`, så strimlen og menuerne aldrig kan være uenige.

![Et vindue med en indstillingsstrimmel på sin nederste ramme, Wrap tændt og Hidden ikke](../../en/widgets/shots/option-strip.svg)

## I markup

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

Punkterne er `OptionItem`s, hvis etiketter er callables, så de gives fra den håndskrevne halvdel, efter
konstruktøren: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## I Python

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

Strimlen tegner kun sine punkter, intet mellem dem, så på en ramme skinner rammens egen linje igennem. Den tager
farverne fra det, den sidder i; bibliotekets stylesheet har ingen regel, der skelner et tændt punkt fra resten, så
giv den én der, hvor den sidder:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (vinduets tast) og et klik på `[Wrap]` kører den samme kommando, og strimlen tændes ud fra det samme svar;
intet behøver at fortælle den det.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `items` | `()` | `OptionItem`s, fra venstre mod højre. Erstattes, ændres aldrig på stedet. |
| `target` | `None` | Hvis indstillinger det er: den widget, et kliks kommando starter fra, og hvis `checks` og `enables` svarer. |
| `room` | `0` | De kolonner, der er; punkter, der ville gå ud over det, udelades, det sidste først. |
| `used_width` | beregnet | Hvad de viste punkter optager, til at binde `width` til. |

En `OptionItem(command, label, lit=None, tooltip=None)`:

| Felt | Hvad det er |
|---|---|
| `command` | Den kommando, et klik kører, en klasse eller en instans. |
| `label` | En callable, der giver teksten mellem klammerne; `""` udelader punktet indtil videre. |
| `lit` | En callable, der tilsidesætter kommandoens `checks`: tændt for en værdi frem for en kontakt. |
| `tooltip` | En callable, der giver, hvad punktet er; tasten, der er bundet til dets kommando, tilføjes efter den. |

`option_label(word, (unicode, nerd), glyphs)` vælger et symbol, terminalens glyftrin kan tegne, ellers ordet. Delen
`::item` tager tilstandene `:checked` (slået til) og `:disabled` (dens kommando kan ikke køre).

## Se også

- [`OptionStrip` i biblioteksreferencen](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), på hvis ramme den som regel sidder
- [Hændelser, kommandoer og taster](../05-events-commands-keys.md) for `checks` og `enables`
