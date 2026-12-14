<!-- source: 3ba862d1356b -->
# HexLine

Bytene i en anden linjes tekst som hex-par, redigeret som hex: DOS Navigators `THexLine`, som fremviserens
*Søg*-boks sætter under *Søg efter*. Den viser og redigerer teksten i den [InputLine](input-line.md), som dens `link`
navngiver; at skrive i en af dem ændrer begge.

![En dialogboks med en tekstlinje og, under den, den samme tekst som hex-bytes](../../en/widgets/shots/hex-line.svg)

## I markup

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

`data` indeholder bytene. De er teksten i `encoding`, men en hex-redigering kan lave bytes, der ikke er tekst i den
(`FF` i UTF-8): `data` beholder dem, og tekstlinjen viser `U+FFFD` for det, der ikke kan afkodes. Læs `data`, ikke
teksten, når det er bytene, du vil have.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `link` | `None` | Den `InputLine`, hvis tekst denne viser; i markup et `id` fra samme dokument. |
| `encoding` | `"utf-8"` | Hvad teksten er i bytes. |
| `data` | `b""` | Bytene, udskiftet helt ved hver redigering. |
| `cursor` | `0` | Den byte, markøren står på. |
| `low` | `False` | Om markøren står på bytens lave nibble. |

## Taster

| Tast | Hvad den gør |
|---|---|
| `0`-`9`, `A`-`F` | Sæt den høje nibble, så den lave, og gå så videre; efter slutningen tilføjes først en `00`-byte |
| Left, Right | Gå en nibble |
| Backspace | Slet byten før (den under markøren, når den står på dens lave nibble) |
| Delete | Slet byten under markøren |
| Up | Det forrige kontrolelement, som Shift+Tab |

Enhver anden skrivbar tast sluges. Tab, Enter og Esc tilhører dialogboksen. De to markører følger hinanden, og linjen
forbliver venstre mod højre på en spejlvendt skærm.

## Se også

- [`HexLine` i biblioteksreferencen](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
