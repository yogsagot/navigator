<!-- source: 0c7682ce2495 -->
# OptionStrip

Penjiräniň parametrleriniň hatary, her biri ýaýyň içinde gysga ýazgy, açyk wagty ýagtylandyrylýar we basmak bilen geçirilýär, redaktoryň we görüjiniň aşaky çarçuwasyndaky ýaly: `═[↩]═[¶]═`. Her element buýrukdyr: onuň ýagtylandyrylandygy buýrugyň `checks` jogabydyr, çal bolandygy bolsa onuň `enables` jogabydyr, şonuň üçin zolak bilen menýular hiç haçan biri-birine gapma-garşy gelip bilmeýär.

![Aşaky çarçuwasynda parametrler zolagy bolan penjire, Wrap ýagtylandyrylan, Hidden bolsa ýok](../../en/widgets/shots/option-strip.svg)

## Belgilemede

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

Elementler `OptionItem`-lerdir, olaryň ýazgylary çagyrylýan obýektlerdir, şonuň üçin olar el bilen ýazylan ýarymdan, konstruktordan soň berilýär: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Python-da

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

Zolak diňe öz elementlerini çyzýar, olaryň arasyndaky hiç zady çyzmaýar, şonuň üçin çarçuwanyň üstünde çarçuwanyň öz çyzygy görünýär. Ol özüniň durýan ýeriniň reňklerini alýar; kitaphananyň stil tablisasynda ýagtylandyrylan elementi beýlekilerden tapawutlandyrýan düzgün ýok, şonuň üçin ony durýan ýerinde beriň:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (penjiräniň düwmesi) we `[Wrap]`-a basmak şol bir buýrugy işledýär, zolak hem şol bir jogapdan ýagtylanýar; oňa hiç zat aýtmak gerek däl.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `items` | `()` | `OptionItem`-ler, çepden saga. Çalşyrylýar, hiç haçan ýerinde üýtgedilmeýär. |
| `target` | `None` | Parametrleriň kimiňkidigi: basmagyň buýrugynyň başlaýan widjeti, onuň `checks` we `enables` jogap berýär. |
| `room` | `0` | Bar bolan sütünler; ondan geçjek elementler, iň soňkusyndan başlap, goýulmaýar. |
| `used_width` | hasaplanýan | Görkezilen elementleriň eýeleýän ýeri, `width`-iň baglanmagy üçin. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Meýdan | Näme |
|---|---|
| `command` | Basmagyň işledýän buýrugy, klas ýa-da nusga. |
| `label` | Ýaýyň içindäki teksti berýän çagyrylýan obýekt; `""` elementi häzirlikçe goýmaýar. |
| `lit` | Buýrugyň `checks`-ini çalyşýan çagyrylýan obýekt: geçiriji üçin däl-de, baha üçin ýagtylandyrmak. |
| `tooltip` | Elementiň nämedigini berýän çagyrylýan obýekt; onuň buýrugyna baglanan düwme onuň yzyndan goşulýar. |

`option_label(word, (unicode, nerd), glyphs)` terminalyň glif derejesiniň çyzyp bilýän nyşanyny, bolmasa sözi saýlaýar. `::item` bölegi `:checked` (açyk) we `:disabled` (buýrugy işläp bilmeýär) ýagdaýlaryny alýar.

## Şeýle hem serediň

- [`OptionStrip` kitaphana salgylanmasynda](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), onuň çarçuwasynda adatça durýar
- `checks` we `enables` üçin [Wakalar, buýruklar we düwmeler](../05-events-commands-keys.md)
