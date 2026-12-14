<!-- source: 0c7682ce2495 -->
# OptionStrip

Řada voleb okna, každá krátký popisek v hranatých závorkách, rozsvícený, dokud je zapnutá, a přepínaný kliknutím,
jako to mají editor a prohlížeč na spodním okraji rámečku: `═[↩]═[¶]═`. Každá položka je příkaz: zda svítí, je
odpověď `checks` příkazu, zda je šedá, jeho `enables`, takže pruh a nabídky se nikdy nemohou rozcházet.

![Okno s pruhem voleb na spodním okraji rámečku, Wrap rozsvícené a Hidden ne](../../en/widgets/shots/option-strip.svg)

## Ve značkování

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

Položky jsou `OptionItem`, jejichž popisky jsou volatelné objekty, proto se zadávají z ručně psané poloviny, až po
konstruktoru: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## V Pythonu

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

Pruh vykresluje jen své položky, nic mezi nimi, takže na rámečku prosvítá vlastní čára rámečku. Přebírá barvy toho,
v čem je; šablona stylů knihovny nemá pravidlo, které by rozsvícenou položku odlišilo od ostatních, proto jí ho dejte
tam, kde je:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (klávesa okna) a kliknutí na `[Wrap]` spustí tentýž příkaz a pruh se rozsvítí podle téže odpovědi; nic mu to
nemusí říkat.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `items` | `()` | `OptionItem` zleva doprava. Nahrazují se, nikdy se nemění na místě. |
| `target` | `None` | Čí jsou to volby: widget, od kterého začíná příkaz kliknutí a jehož `checks` a `enables` odpovídají. |
| `room` | `0` | Kolik je k dispozici sloupců; položky, které by je překročily, se vynechají, poslední nejdřív. |
| `used_width` | vypočítaná | Kolik zaberou zobrazené položky, aby se na to dala navázat `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Pole | Co to je |
|---|---|
| `command` | Příkaz, který kliknutí spustí, třída nebo instance. |
| `label` | Volatelný objekt, který dává text mezi závorkami; `""` položku zatím vynechá. |
| `lit` | Volatelný objekt, který přepisuje `checks` příkazu: rozsvícení pro hodnotu, ne pro přepínač. |
| `tooltip` | Volatelný objekt, který říká, co položka je; za něj se přidá klávesa navázaná na její příkaz. |

`option_label(word, (unicode, nerd), glyphs)` vybere symbol, který úroveň glyfů terminálu umí nakreslit, jinak slovo.
Část `::item` přijímá stavy `:checked` (zapnuto) a `:disabled` (její příkaz nelze spustit).

## Viz také

- [`OptionStrip` v referenční příručce knihovny](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), na jehož rámečku obvykle sedí
- [Události, příkazy a klávesy](../05-events-commands-keys.md) pro `checks` a `enables`
