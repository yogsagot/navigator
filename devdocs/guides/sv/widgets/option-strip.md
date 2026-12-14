<!-- source: 0c7682ce2495 -->
# OptionStrip

En rad med ett fönsters alternativ, vart och ett en kort etikett inom hakparenteser, upplyst medan det är på och
växlat med ett klick, som redigerarens och visarens på deras nedre ram: `═[↩]═[¶]═`. Varje post är ett kommando: om
den lyser är kommandots svar från `checks`, om den är gråad dess svar från `enables`, så att listen och menyerna
aldrig kan vara oense.

![Ett fönster med en alternativlist på sin nedre ram, Wrap upplyst och Hidden inte](../../en/widgets/shots/option-strip.svg)

## I märkspråket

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

Posterna är `OptionItem`, vars etiketter är anropbara objekt, så de ges från den handskrivna halvan, efter
konstruktorn: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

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

Listen ritar bara sina poster, ingenting mellan dem, så på en ram syns ramens egen linje igenom. Den tar färgerna från
det den sitter i; bibliotekets formatmall har ingen regel som skiljer en upplyst post från resten, så ge den en där den
sitter:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (fönstrets tangent) och ett klick på `[Wrap]` kör samma kommando, och listen lyser utifrån samma svar;
ingenting behöver tala om det för den.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `items` | `()` | `OptionItem`-posterna, från vänster till höger. Ersätts, ändras aldrig på plats. |
| `target` | `None` | Vems alternativ de är: widgeten som ett klicks kommando utgår från, och vars `checks` och `enables` svarar. |
| `room` | `0` | Kolumnerna som finns; poster som skulle gå utöver dem utelämnas, den sista först. |
| `used_width` | beräknad | Det som de visade posterna tar, för att binda `width` till. |

En `OptionItem(command, label, lit=None, tooltip=None)`:

| Fält | Vad det är |
|---|---|
| `command` | Kommandot som ett klick kör, en klass eller en instans. |
| `label` | Ett anropbart objekt som ger texten mellan hakparenteserna; `""` utelämnar posten tills vidare. |
| `lit` | Ett anropbart objekt som åsidosätter kommandots `checks`: upplyst för ett värde snarare än en omkopplare. |
| `tooltip` | Ett anropbart objekt som säger vad posten är; tangenten som är bunden till dess kommando läggs till efter det. |

`option_label(word, (unicode, nerd), glyphs)` väljer en symbol som terminalens glyfnivå kan rita, annars ordet.
Delen `::item` tar tillstånden `:checked` (på) och `:disabled` (dess kommando kan inte köras).

## Se även

- [`OptionStrip` i biblioteksreferensen](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), vars ram den oftast sitter på
- [Händelser, kommandon och tangenter](../05-events-commands-keys.md) för `checks` och `enables`
