<!-- source: 0c7682ce2495 -->
# OptionStrip

Röð af valkostum glugga, hver þeirra stuttur merkimiði innan hornklofa, upplýstur meðan kveikt er á honum og skipt um stöðu með smelli, eins og valkostir ritilsins og skoðarans eru á neðri ramma þeirra: `═[↩]═[¶]═`. Hvert atriði er skipun: hvort það er upplýst er svar `checks` skipunarinnar, hvort það er grátt er svar `enables`, svo að stikan og valmyndirnar geta aldrei verið ósammála.

![Gluggi með valkostastiku á neðri ramma sínum, Wrap upplýst en Hidden ekki](../../en/widgets/shots/option-strip.svg)

## Í ívafi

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

Atriðin eru `OptionItem`-hlutir, og merkimiðar þeirra eru köllunarhæfir (callables), svo að þau eru gefin í handskrifaða helmingnum, á eftir smiðnum: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Í Python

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

Stikan teiknar aðeins atriðin sín, ekkert á milli þeirra, svo að á ramma sést eigin lína rammans í gegn. Hún tekur liti þess sem hún situr í; stílblað forritasafnsins hefur enga reglu sem greinir upplýst atriði frá hinum, svo að gefðu henni eina þar sem hún situr:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (lykill gluggans) og smellur á `[Wrap]` keyra sömu skipunina, og stikan lýsist út frá sama svarinu; ekkert þarf að láta hana vita.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `items` | `()` | `OptionItem`-atriðin, frá vinstri til hægri. Skipt út, aldrei breytt á staðnum. |
| `target` | `None` | Hvers valkostir þetta eru: viðmótshlutinn sem skipun smells byrjar frá, og sá sem `checks` og `enables` svara fyrir. |
| `room` | `0` | Dálkarnir sem til eru; atriðum sem færu fram yfir þá er sleppt, því síðasta fyrst. |
| `used_width` | reiknað | Það sem sýndu atriðin taka, til að binda `width` við. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Reitur | Hvað hann er |
|---|---|
| `command` | Skipunin sem smellur keyrir, klasi eða tilvik. |
| `label` | Köllunarhæfur hlutur sem gefur textann innan hornklofanna; `""` sleppir atriðinu í bili. |
| `lit` | Köllunarhæfur hlutur sem yfirskrifar `checks` skipunarinnar: upplýst fyrir gildi frekar en rofa. |
| `tooltip` | Köllunarhæfur hlutur sem segir hvað atriðið er; lyklinum sem bundinn er skipun þess er bætt aftan við. |

`option_label(word, (unicode, nerd), glyphs)` velur tákn sem táknastig útstöðvarinnar getur teiknað, annars orðið. Hlutinn `::item` tekur stöðurnar `:checked` (kveikt) og `:disabled` (skipun hans getur ekki keyrt).

## Sjá einnig

- [`OptionStrip` í uppflettiriti forritasafns](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), en á ramma hans situr hún yfirleitt
- [Atburðir, skipanir og lyklar](../05-events-commands-keys.md) um `checks` og `enables`
