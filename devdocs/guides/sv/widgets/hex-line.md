<!-- source: 3ba862d1356b -->
# HexLine

Byten i en annan rads text som hexpar, redigerade som hex: DOS Navigators `THexLine`, som visarens ruta *Sök* lägger
under *Sök efter*. Den visar och redigerar texten i den [InputLine](input-line.md) som dess `link` anger; att skriva i
någon av dem ändrar båda.

![En dialogruta med en textrad och, under den, samma text som hexbyte](../../en/widgets/shots/hex-line.svg)

## I märkspråket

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

## I Python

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

`data` innehåller byten. De är texten i `encoding`, men en hexredigering kan skapa byte som inte är någon text i den
kodningen (`FF` i UTF-8): `data` behåller dem, och textraden visar `U+FFFD` för det som inte går att avkoda. Läs `data`,
inte texten, när det är byten du vill ha.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `link` | `None` | Den `InputLine` vars text den här visar; i märkspråket ett `id` från samma dokument. |
| `encoding` | `"utf-8"` | Vad texten är i byte. |
| `data` | `b""` | Byten, ersatta i sin helhet vid varje redigering. |
| `cursor` | `0` | Byten som markören står på. |
| `low` | `False` | Om markören står på bytens låga halvbyte. |

## Tangenter

| Tangent | Vad den gör |
|---|---|
| `0`-`9`, `A`-`F` | Sätt det höga halvbytet, sedan det låga, och gå vidare; efter slutet läggs först en byte `00` till |
| Left, Right | Stega ett halvbyte |
| Backspace | Ta bort byten före (den under markören, när den står på dess låga halvbyte) |
| Delete | Ta bort byten under markören |
| Up | Föregående kontroll, som Shift+Tab |

Alla andra skrivbara tangenter sväljs. Tab, Enter och Esc hör till dialogrutan. De två markörerna följer varandra, och
raden förblir vänster till höger på en speglad skärm.

## Se även

- [`HexLine` i biblioteksreferensen](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
