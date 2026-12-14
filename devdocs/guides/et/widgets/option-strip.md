<!-- source: 0c7682ce2495 -->
# OptionStrip

Rida akna valikuid, igaüks lühike silt nurksulgudes, mis põleb, kui valik on sees, ja mida lülitatakse klõpsuga,
nagu redaktori ja vaaturi omad nende alumisel raamil: `═[↩]═[¶]═`. Iga kirje on käsk: kas see põleb, on käsu
`checks` vastus, kas see on hall, selle `enables`, nii et riba ja menüüd ei saa kunagi lahku minna.

![Aken, mille alumisel raamil on valikuriba, Wrap põleb ja Hidden mitte](../../en/widgets/shots/option-strip.svg)

## Märgistuses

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

Kirjed on `OptionItem`-id, mille sildid on väljakutsutavad objektid, nii et need antakse käsitsi kirjutatud poolest,
pärast konstruktorit: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Pythonis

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

Riba joonistab ainult oma kirjed, mitte midagi nende vahel, nii et raamil paistab läbi raami enda joon. See võtab
selle värvid, milles see asub; teegi stiililehel pole reeglit, mis eristaks põlevat kirjet ülejäänutest, nii et andke
see sinna, kus riba asub:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (akna klahv) ja klõps kirjel `[Wrap]` käivitavad sama käsu ning riba süttib sama vastuse järgi; keegi ei pea
sellele midagi ütlema.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `items` | `()` | `OptionItem`-id vasakult paremale. Asendatakse, kohapeal ei muudeta kunagi. |
| `target` | `None` | Kelle valikud need on: vidin, millest klõpsu käsk alustab ja mille `checks` ja `enables` vastavad. |
| `room` | `0` | Olemasolevad veerud; kirjed, mis sellest üle läheksid, jäetakse välja, viimane esimesena. |
| `used_width` | arvutatud | Mida näidatud kirjed võtavad, `width`-ile sidumiseks. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Väli | Mis see on |
|---|---|
| `command` | Käsk, mille klõps käivitab, klass või isend. |
| `label` | Väljakutsutav objekt, mis annab nurksulgude vahelise teksti; `""` jätab kirje praegu välja. |
| `lit` | Väljakutsutav objekt, mis asendab käsu `checks`-i: põleb mingi väärtuse, mitte lüliti järgi. |
| `tooltip` | Väljakutsutav objekt, mis ütleb, mis kirje on; selle käsuga seotud klahv lisatakse järele. |

`option_label(word, (unicode, nerd), glyphs)` valib sümboli, mida terminali glüüfitase suudab joonistada, muidu sõna.
Osa `::item` võtab olekud `:checked` (sees) ja `:disabled` (selle käsku ei saa käivitada).

## Vaata ka

- [`OptionStrip` teegi teatmikus](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), mille raamil see tavaliselt asub
- [Sündmused, käsud ja klahvid](../05-events-commands-keys.md) `checks` ja `enables` kohta
