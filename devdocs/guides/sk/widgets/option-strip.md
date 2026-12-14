<!-- source: 0c7682ce2495 -->
# OptionStrip

Rad možností okna, každá krátkou menovkou v hranatých zátvorkách, rozsvietená, kým je zapnutá, a prepínaná
kliknutím, ako sú tie editora a prehliadača na ich spodnom ráme: `═[↩]═[¶]═`. Každá položka je príkaz: či svieti,
je odpoveď `checks` príkazu, či je sivá, jeho `enables`, takže lišta a ponuky sa nikdy nemôžu rozchádzať.

![Okno s lištou možností na spodnom ráme, Wrap rozsvietené a Hidden nie](../../en/widgets/shots/option-strip.svg)

## V značkovaní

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

Položky sú `OptionItem`, ktorých menovky sú volateľné objekty, preto sa zadávajú z ručne písanej polovice, po
konštruktore: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## V Pythone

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

Lišta vykresľuje len svoje položky, nič medzi nimi, takže na ráme presvitá vlastná čiara rámu. Preberá farby toho,
v čom sedí; šablóna štýlov knižnice nemá pravidlo, ktoré by rozsvietenú položku odlíšilo od ostatných, preto jej ho
dajte tam, kde sedí:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (kláves okna) a kliknutie na `[Wrap]` spustia ten istý príkaz a lišta sa rozsvieti podľa tej istej odpovede;
nikto jej nič nemusí oznamovať.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `items` | `()` | Položky `OptionItem` zľava doprava. Nahrádzajú sa, nikdy sa nemenia na mieste. |
| `target` | `None` | Čie možnosti to sú: widget, od ktorého príkaz kliknutia začína a ktorého `checks` a `enables` odpovedajú. |
| `room` | `0` | Koľko stĺpcov je k dispozícii; položky, ktoré by ho prekročili, sa vynechajú, posledná ako prvá. |
| `used_width` | vypočítaná | Koľko zaberú zobrazené položky, na naviazanie `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Pole | Čo to je |
|---|---|
| `command` | Príkaz, ktorý kliknutie spustí, trieda alebo inštancia. |
| `label` | Volateľný objekt, ktorý dá text medzi zátvorkami; `""` položku zatiaľ vynechá. |
| `lit` | Volateľný objekt, ktorý prepíše `checks` príkazu: rozsvietenie pre hodnotu namiesto prepínača. |
| `tooltip` | Volateľný objekt, ktorý povie, čo položka je; za ním sa pridá kláves naviazaný na jej príkaz. |

`option_label(word, (unicode, nerd), glyphs)` vyberie symbol, ktorý vie nakresliť úroveň glyfov terminálu, inak
slovo. Časť `::item` preberá stavy `:checked` (zapnuté) a `:disabled` (jej príkaz nemožno spustiť).

## Pozri tiež

- [`OptionStrip` v referenčnej príručke knižnice](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), na ktorého ráme zvyčajne sedí
- [Udalosti, príkazy a klávesy](../05-events-commands-keys.md) pre `checks` a `enables`
