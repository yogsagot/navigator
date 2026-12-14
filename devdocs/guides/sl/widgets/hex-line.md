<!-- source: 3ba862d1356b -->
# HexLine

Bajti besedila druge vrstice kot šestnajstiški pari, urejani šestnajstiško: `THexLine` iz DOS Navigatorja, ki jo
pogovorno okno pregledovalnika *Išči* postavi pod polje *Išči*. Kaže in ureja besedilo vrstice
[InputLine](input-line.md), ki jo navede njen `link`; tipkanje v katero koli od njiju spremeni obe.

![Pogovorno okno z vrstico besedila in pod njo istim besedilom kot šestnajstiški bajti](../../en/widgets/shots/hex-line.svg)

## V oznakah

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

## V Pythonu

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

`data` hrani bajte. To je besedilo v kodiranju `encoding`, vendar lahko šestnajstiško urejanje ustvari bajte, ki v
njem niso besedilo (`FF` v UTF-8): `data` jih obdrži, vrstica besedila pa za tisto, česar ni mogoče dekodirati, kaže
`U+FFFD`. Ko potrebujete bajte, berite `data`, ne besedila.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `link` | `None` | `InputLine`, katere besedilo ta kaže; v oznakah `id` iz istega dokumenta. |
| `encoding` | `"utf-8"` | V kakšnih bajtih je besedilo. |
| `data` | `b""` | Bajti, ob vsakem urejanju zamenjani v celoti. |
| `cursor` | `0` | Bajt, na katerem je kazalec. |
| `low` | `False` | Ali je kazalec na spodnji polovici bajta (nibble). |

## Tipke

| Tipka | Kaj naredi |
|---|---|
| `0`-`9`, `A`-`F` | Nastavi zgornjo polovico bajta, nato spodnjo, nato gre naprej; za koncem se najprej doda bajt `00` |
| Left, Right | Premik za polovico bajta |
| Backspace | Izbriše bajt pred kazalcem (tistega pod kazalcem, ko je na njegovi spodnji polovici) |
| Delete | Izbriše bajt pod kazalcem |
| Up | Prejšnji kontrolnik, kot Shift+Tab |

Vsaka druga tipka z znakom se pogoltne. Tab, Enter in Esc pripadajo pogovornemu oknu. Kazalca sledita drug drugemu,
vrstica pa ostane od leve proti desni tudi na zrcaljenem zaslonu.

## Glejte tudi

- [`HexLine` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
