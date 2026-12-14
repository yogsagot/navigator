<!-- source: 3ba862d1356b -->
# HexLine

Bajty textu iného riadku ako šestnástkové dvojice, upravované v šestnástkovej sústave: `THexLine` z DOS Navigatora,
ktorý okno *Hľadať* prehliadača umiestňuje pod *Hľadať*. Ukazuje a upravuje text [InputLine](input-line.md), ktorý
menuje jeho `link`; písanie v ktoromkoľvek z nich mení oba.

![Dialógové okno s textovým riadkom a pod ním ten istý text ako šestnástkové bajty](../../en/widgets/shots/hex-line.svg)

## V značkovaní

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## V Pythone

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` obsahuje bajty. Sú to bajty textu v kódovaní `encoding`, ale šestnástková úprava môže vytvoriť bajty, ktoré
v ňom nie sú textom (`FF` v UTF-8): `data` si ich ponechá a textový riadok ukáže `U+FFFD` za to, čo sa nedá dekódovať.
Keď chcete bajty, čítajte `data`, nie text.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `link` | `None` | `InputLine`, ktorého text sa tu ukazuje; v značkovaní `id` z toho istého dokumentu. |
| `encoding` | `"utf-8"` | V čom je text v bajtoch. |
| `data` | `b""` | Bajty, pri každej úprave nahradené celé. |
| `cursor` | `0` | Bajt, na ktorom je kurzor. |
| `low` | `False` | Či je kurzor na nižšej polovici bajtu (nibble). |

## Klávesy

| Kláves | Čo robí |
|---|---|
| `0`-`9`, `A`-`F` | Nastaví vyššiu polovicu bajtu, potom nižšiu, potom posunie ďalej; za koncom sa najprv pridá bajt `00` |
| Left, Right | Posun o polovicu bajtu |
| Backspace | Zmaže predchádzajúci bajt (na jeho nižšej polovici ten pod kurzorom) |
| Delete | Zmaže bajt pod kurzorom |
| Up | Predchádzajúci ovládací prvok, ako Shift+Tab |

Každý iný tlačiteľný kláves sa pohltí. Tab, Enter a Esc patria dialógovému oknu. Oba kurzory sa navzájom sledujú
a riadok zostáva zľava doprava aj na zrkadlovo otočenej obrazovke.

## Pozri tiež

- [`HexLine` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
