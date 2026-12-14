<!-- source: 0c7682ce2495 -->
# OptionStrip

Egy ablak beállításainak sora, mindegyik egy rövid címke szögletes zárójelben, amely világít, amíg be van
kapcsolva, és kattintásra vált, ahogy a szerkesztő és a megjelenítő alsó keretén: `═[↩]═[¶]═`. Minden elem egy
parancs: hogy világít-e, azt a parancs `checks` válasza adja, hogy szürke-e, azt az `enables`, így a sáv és a
menük soha nem mondhatnak ellent egymásnak.

![Ablak, az alsó keretén beállítássávval, a Wrap világít, a Hidden nem](../../en/widgets/shots/option-strip.svg)

## A jelölőnyelvben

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

Az elemek `OptionItem`-ek, amelyeknek a címkéi hívható objektumok, ezért a kézzel írt fél adja meg őket, a
konstruktor után: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Pythonban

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

A sáv csak az elemeit rajzolja ki, semmit közöttük, így egy kereten átlátszik a keret saját vonala. Annak a
színeit veszi át, amiben ül; a könyvtár stíluslapján nincs szabály, amely megkülönböztetné a világító elemet a
többitől, ezért adjon neki egyet ott, ahol ül:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

A Ctrl+W (az ablak billentyűje) és egy kattintás a `[Wrap]` elemre ugyanazt a parancsot futtatja, és a sáv
ugyanabból a válaszból világít; semminek sem kell szólnia neki.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `items` | `()` | Az `OptionItem`-ek, balról jobbra. Lecserélendő, soha nem helyben módosítandó. |
| `target` | `None` | Kinek a beállításai: az a widget, amelytől egy kattintás parancsa indul, és amelynek a `checks` és az `enables` válaszol. |
| `room` | `0` | A rendelkezésre álló oszlopok; azok az elemek, amelyek túllépnék, kimaradnak, az utolsó elsőként. |
| `used_width` | számított | Amennyit a megjelenített elemek elfoglalnak, hogy a `width` hozzá köthető legyen. |

Egy `OptionItem(command, label, lit=None, tooltip=None)`:

| Mező | Mi ez |
|---|---|
| `command` | A parancs, amelyet egy kattintás futtat, osztály vagy példány. |
| `label` | Hívható objektum, amely a szögletes zárójelek közötti szöveget adja; a `""` egyelőre kihagyja az elemet. |
| `lit` | Hívható objektum, amely felülírja a parancs `checks` válaszát: egy értékre világít, nem kapcsolóra. |
| `tooltip` | Hívható objektum, amely megmondja, mi az elem; a parancsához kötött billentyű utána kerül. |

Az `option_label(word, (unicode, nerd), glyphs)` olyan szimbólumot választ, amelyet a terminál karakterkészlet-szintje
ki tud rajzolni, különben a szót. Az `::item` rész a `:checked` (bekapcsolva) és a `:disabled` (a parancsa nem
futhat) állapotokat veszi fel.

## Lásd még

- [`OptionStrip` a könyvtári referenciában](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), amelynek a keretén általában ül
- [Események, parancsok és billentyűk](../05-events-commands-keys.md) a `checks` és az `enables` témájához
