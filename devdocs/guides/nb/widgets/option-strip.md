<!-- source: 0c7682ce2495 -->
# OptionStrip

En rad med et vindus valg, hvert en kort etikett i hakeparenteser, opplyst mens det er på og slått av og på med et
klikk, slik redigereren og visningen har dem på den nederste rammen: `═[↩]═[¶]═`. Hvert element er en kommando: om
det er opplyst, er kommandoens `checks`-svar, om det er grået ut, dens `enables`, så stripen og menyene kan aldri være
uenige.

![Et vindu med en valgstripe på den nederste rammen, Wrap opplyst og Hidden ikke](../../en/widgets/shots/option-strip.svg)

## I markering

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

Elementene er `OptionItem`-er, der etikettene er kallbare objekter, så de gis fra den håndskrevne halvdelen, etter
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

Stripen tegner bare elementene sine, ingenting mellom dem, så på en ramme vises rammens egen linje gjennom. Den tar
fargene fra det den står i; bibliotekets stilark har ingen regel som skiller et opplyst element fra resten, så gi den
en der den står:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (vinduets tast) og et klikk på `[Wrap]` kjører den samme kommandoen, og stripen lyser etter det samme svaret;
ingenting trenger å fortelle den det.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `items` | `()` | `OptionItem`-ene, fra venstre mot høyre. Erstattes, endres aldri på stedet. |
| `target` | `None` | Hvem valgene tilhører: widgeten kommandoen fra et klikk starter fra, og som svarer med `checks` og `enables`. |
| `room` | `0` | Kolonnene som finnes; elementer som ville gått forbi, utelates, det siste først. |
| `used_width` | beregnet | Det de viste elementene tar, for at `width` skal bindes til det. |

En `OptionItem(command, label, lit=None, tooltip=None)`:

| Felt | Hva det er |
|---|---|
| `command` | Kommandoen et klikk kjører, en klasse eller en instans. |
| `label` | Et kallbart objekt som gir teksten mellom hakeparentesene; `""` utelater elementet inntil videre. |
| `lit` | Et kallbart objekt som overstyrer kommandoens `checks`: opplyst for en verdi i stedet for en bryter. |
| `tooltip` | Et kallbart objekt som sier hva elementet er; tasten som er bundet til kommandoen, legges til etter det. |

`option_label(word, (unicode, nerd), glyphs)` velger et symbol terminalens glyfnivå kan tegne, ellers ordet. Delen
`::item` tar tilstandene `:checked` (på) og `:disabled` (kommandoen kan ikke kjøres).

## Se også

- [`OptionStrip` i bibliotekreferansen](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), der rammen den vanligvis står på
- [Hendelser, kommandoer og taster](../05-events-commands-keys.md) for `checks` og `enables`
