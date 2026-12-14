<!-- source: 3ba862d1356b -->
# HexLine

Ang mga byte ng teksto ng ibang linya bilang mga pares na hex, ine-edit bilang hex: ang `THexLine` ng DOS Navigator, na inilalagay ng kahong *Hanapin* ng viewer sa ilalim ng linyang *Hanapin*. Ipinapakita at ine-edit nito ang teksto ng [InputLine](input-line.md) na pinangangalanan ng `link` nito; binabago ng pag-type sa alinman sa dalawa ang pareho.

![Isang dialog box na may linya ng teksto at, sa ilalim nito, ang parehong teksto bilang mga hex byte](../../en/widgets/shots/hex-line.svg)

## Sa markup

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

## Sa Python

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

Hawak ng `data` ang mga byte. Sila ang teksto sa `encoding`, ngunit ang pag-edit sa hex ay maaaring gumawa ng mga byte na hindi teksto roon (`FF` sa UTF-8): iniingatan sila ng `data`, at ipinapakita ng linya ng teksto ang `U+FFFD` para sa hindi ma-decode. Basahin ang `data`, hindi ang teksto, kapag ang mga byte ang kailangan mo.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `link` | `None` | Ang `InputLine` na ang teksto ay ipinapakita nito; sa markup, isang `id` mula sa parehong dokumento. |
| `encoding` | `"utf-8"` | Kung ano ang teksto bilang mga byte. |
| `data` | `b""` | Ang mga byte, pinapalitan nang buo sa bawat pag-edit. |
| `cursor` | `0` | Ang byte na kinaroroonan ng cursor. |
| `low` | `False` | Kung nasa mababang nibble ng byte ang cursor. |

## Mga key

| Key | Ginagawa nito |
|---|---|
| `0`-`9`, `A`-`F` | Itakda ang mataas na nibble, pagkatapos ang mababa, pagkatapos ay umusad; lampas sa dulo, may idinadagdag munang byte na `00` |
| Left, Right | Umusad ng isang nibble |
| Backspace | Burahin ang byte bago nito (ang nasa ilalim ng cursor, kapag nasa mababang nibble nito) |
| Delete | Burahin ang byte sa ilalim ng cursor |
| Up | Ang naunang control, gaya ng Shift+Tab |

Nilalamon ang anumang ibang key na napi-print. Ang Tab, Enter at Esc ay sa dialog box. Sinusundan ng dalawang cursor ang isa't isa, at nananatiling kaliwa pakanan ang linya sa naka-mirror na screen.

## Tingnan din

- [`HexLine` sa sanggunian ng library](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
