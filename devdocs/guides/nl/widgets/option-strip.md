<!-- source: 0c7682ce2495 -->
# OptionStrip

Een rij opties van een venster, elk een kort label tussen haken, opgelicht zolang de optie aan staat en omgezet met
een klik, zoals die van de editor en de viewer op hun onderste kaderrand: `═[↩]═[¶]═`. Elk item is een opdracht: of
het opgelicht is, is het antwoord van `checks` voor die opdracht, of het grijs is dat van `enables`, zodat de strook
en de menu's het nooit oneens kunnen zijn.

![Een venster met een optiestrook op zijn onderste kaderrand, Wrap opgelicht en Hidden niet](../../en/widgets/shots/option-strip.svg)

## In opmaak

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

De items zijn `OptionItem`s, waarvan de labels callables zijn, dus ze worden vanuit de handgeschreven helft gegeven,
na de constructor: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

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

De strook tekent alleen haar items, niets ertussen, dus op een kader schijnt de eigen lijn van het kader erdoorheen.
Ze neemt de kleuren over van waar ze in staat; de stylesheet van de bibliotheek heeft geen regel die een opgelicht
item van de rest onderscheidt, dus geef haar er een waar ze staat:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (de toets van het venster) en een klik op `[Wrap]` voeren dezelfde opdracht uit, en de strook licht op uit
hetzelfde antwoord; niemand hoeft het haar te vertellen.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `items` | `()` | De `OptionItem`s, van links naar rechts. Vervangen, nooit ter plekke gewijzigd. |
| `target` | `None` | Van wie de opties zijn: de widget van waaruit de opdracht van een klik vertrekt, en wiens `checks` en `enables` antwoorden. |
| `room` | `0` | De kolommen die er zijn; items die erbuiten zouden vallen worden weggelaten, de laatste eerst. |
| `used_width` | berekend | Wat de getoonde items innemen, om `width` aan te binden. |

Een `OptionItem(command, label, lit=None, tooltip=None)`:

| Veld | Wat het is |
|---|---|
| `command` | De opdracht die een klik uitvoert, een klasse of een instantie. |
| `label` | Een callable die de tekst tussen de haken geeft; `""` laat het item voorlopig weg. |
| `lit` | Een callable die `checks` van de opdracht overschrijft: opgelicht bij een waarde in plaats van een schakelaar. |
| `tooltip` | Een callable die zegt wat het item is; de toets die aan zijn opdracht gebonden is, wordt erachter gezet. |

`option_label(word, (unicode, nerd), glyphs)` kiest een symbool dat het glyphniveau van de terminal kan tekenen,
anders het woord. Het deel `::item` neemt de toestanden `:checked` (aan) en `:disabled` (zijn opdracht kan niet
worden uitgevoerd).

## Zie ook

- [`OptionStrip` in de bibliotheekreferentie](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), op wiens kader hij meestal staat
- [Events, opdrachten en toetsen](../05-events-commands-keys.md) voor `checks` en `enables`
