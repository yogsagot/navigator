<!-- source: 3ba862d1356b -->
# HexLine

Başga setiriň tekstiniň baýtlary on altylyk jübütler hökmünde, on altylyk görnüşde redaktirlenýär: DOS Navigator-yň
`THexLine`-y, görüjiniň *Gözlemek* penjiresi ony *Gözlenýän* setiriniň aşagyna goýýar. Ol öz `link`-iniň atlandyrýan
[InputLine](input-line.md)-ynyň tekstini görkezýär we redaktirleýär; islendik birinde ýazmak ikisini hem üýtgedýär.

![Tekst setiri we onuň aşagynda şol tekst on altylyk baýtlar hökmünde bolan dialog penjiresi](../../en/widgets/shots/hex-line.svg)

## Belgilemede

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

## Python-da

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

`data` baýtlary saklaýar. Olar `encoding`-däki tekstdir, emma on altylyk redaktirleme onda tekst bolmadyk baýtlary
döredip biler (UTF-8-de `FF`): `data` olary saklaýar, tekst setiri bolsa dekodlanmaýan zat üçin `U+FFFD` görkezýär.
Size baýtlar gerek bolanda tekste däl-de, `data`-a serediň.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `link` | `None` | Tekstini bu setiriň görkezýän `InputLine`-y; belgilemede şol resminamadaky `id`. |
| `encoding` | `"utf-8"` | Tekstiň baýtlarda nämedigi. |
| `data` | `b""` | Baýtlar, her redaktirlemede tutuşlygyna çalşylýar. |
| `cursor` | `0` | Kursoryň duran baýty. |
| `low` | `False` | Kursoryň baýtyň kiçi ýarymynda (nibble) durandygy. |

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| `0`-`9`, `A`-`F` | Uly ýarymy, soňra kiçi ýarymy goýýar, soňra öňe geçýär; soňundan geçende ilki `00` baýt goşulýar |
| Left, Right | Bir ýarym baýt geçýär |
| Backspace | Öňki baýty pozýar (kiçi ýarymynda bolsa, kursoryň astyndakyny) |
| Delete | Kursoryň astyndaky baýty pozýar |
| Up | Öňki dolandyryş elementi, Shift+Tab ýaly |

Islendik başga çap edilýän düwme ýuwdulýar. Tab, Enter we Esc dialog penjiresine degişli. Iki kursor biri-birine
eýerýär, setir bolsa aýna görnüşli ekranda hem çepden saga galýar.

## Şeýle hem serediň

- [`HexLine` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
