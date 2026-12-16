<!-- source: 3ba862d1356b -->
# HexLine

Bæti texta annarrar línu sem sextándarpör, breytt sem sextándartölum: `THexLine` úr DOS Navigator, sem leitarkassinn
*Finna* í skoðaranum setur undir *Leita að*. Hún sýnir og breytir texta þeirrar [InputLine](input-line.md) sem `link`
hennar nefnir; innsláttur í hvora sem er breytir báðum.

![Svargluggi með textalínu og, undir henni, sama texta sem sextándarbæti](../../en/widgets/shots/hex-line.svg)

## Í ívafi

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

## Í Python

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

`data` geymir bætin. Þau eru textinn í `encoding`, en sextándarbreyting getur búið til bæti sem eru enginn texti í
því (`FF` í UTF-8): `data` heldur þeim, og textalínan sýnir `U+FFFD` fyrir það sem ekki er hægt að afkóða. Lestu
`data`, ekki textann, þegar það eru bætin sem þú vilt.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `link` | `None` | `InputLine` sem þessi lína sýnir texta úr; í ívafi, `id` úr sama skjali. |
| `encoding` | `"utf-8"` | Hvernig textinn er táknaður sem bæti. |
| `data` | `b""` | Bætin, skipt út í heild við hverja breytingu. |
| `cursor` | `0` | Bætið sem bendillinn er á. |
| `low` | `False` | Hvort bendillinn er á lægri hálfbæti bætisins. |

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| `0`-`9`, `A`-`F` | Setur hærra hálfbætið, svo það lægra, og færir sig svo áfram; fyrir aftan endann er `00`-bæti bætt við fyrst |
| Left, Right | Færir um eitt hálfbæti |
| Backspace | Eyðir bætinu á undan (því sem er undir bendlinum, þegar hann er á lægra hálfbæti þess) |
| Delete | Eyðir bætinu undir bendlinum |
| Up | Fyrri stýringin, eins og Shift+Tab |

Allir aðrir prentanlegir lyklar eru gleyptir. Tab, Enter og Esc tilheyra svarglugganum. Bendlarnir tveir fylgja
hvor öðrum, og línan helst frá vinstri til hægri á speglaðum skjá.

## Sjá einnig

- [`HexLine` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
