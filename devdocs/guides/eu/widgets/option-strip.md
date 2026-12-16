<!-- source: 0c7682ce2495 -->
# OptionStrip

Leiho baten aukeren errenkada bat, bakoitza kortxete arteko etiketa labur bat, aktibo dagoen bitartean argiztatua eta
klik batez aldatua, editorearenak eta ikustailearenak beren beheko markoan diren bezala: `═[↩]═[¶]═`. Elementu
bakoitza komando bat da: argiztatuta dagoen ala ez komandoaren `checks` erantzuna da, eta grisez dagoen ala ez haren
`enables` erantzuna; beraz, aukera-barra eta menuak ezin dira inoiz bat ez etorri.

![Beheko markoan aukera-barra bat duen leihoa, Wrap argiztatuta eta Hidden ez](../../en/widgets/shots/option-strip.svg)

## Markaketan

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

Elementuak `OptionItem` motakoak dira, eta haien etiketak deigarriak dira (callable); beraz, eskuz idatzitako erditik
ematen dira, eraikitzailearen ondoren: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Pythonen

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

Aukera-barrak bere elementuak soilik margotzen ditu, ez haien artekoa; beraz, marko batean markoaren beraren lerroa
ikusten da. Bere edukiontziaren koloreak hartzen ditu; liburutegiaren orriak ez du elementu argiztatua gainerakoetatik
bereizten duen araurik; beraz, eman iezaiozu bat dagoen tokian:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W teklak (leihoaren tekla) eta `[Wrap]` gaineko klik batek komando bera exekutatzen dute, eta aukera-barra
erantzun beretik argiztatzen da; ez dio inork ezer esan behar.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `items` | `()` | `OptionItem` elementuak, ezkerretik eskuinera. Ordezkatu egiten dira, inoiz ez dira bere lekuan aldatzen. |
| `target` | `None` | Noren aukerak diren: klik baten komandoa abiatzen den widgeta, zeinaren `checks` eta `enables` metodoek erantzuten duten. |
| `room` | `0` | Dauden zutabeak; hura gaindituko luketen elementuak kanpoan uzten dira, azkena lehenik. |
| `used_width` | kalkulatua | Erakutsitako elementuek hartzen dutena, `width` propietatea harekin lotzeko. |

`OptionItem(command, label, lit=None, tooltip=None)` bat:

| Eremua | Zer den |
|---|---|
| `command` | Klik batek exekutatzen duen komandoa, klase bat edo instantzia bat. |
| `label` | Kortxeteen arteko testua ematen duen deigarria; `""` balioak elementua oraingoz kanpoan uzten du. |
| `lit` | Komandoaren `checks` gainidazten duen deigarria: balio baterako argiztatua, etengailu baterako beharrean. |
| `tooltip` | Elementua zer den ematen duen deigarria; haren komandoari lotutako tekla ondoren gehitzen da. |

`option_label(word, (unicode, nerd), glyphs)` funtzioak terminalaren glifo-mailak marraz dezakeen ikur bat aukeratzen
du, bestela hitza. `::item` zatiak `:checked` (aktibo) eta `:disabled` (haren komandoa ezin da exekutatu) egoerak
hartzen ditu.

## Ikusi hauek ere

- [`OptionStrip` liburutegiaren erreferentzian](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), zeinaren markoan egon ohi den
- [Gertaerak, komandoak eta teklak](../05-events-commands-keys.md), `checks` eta `enables` metodoetarako
