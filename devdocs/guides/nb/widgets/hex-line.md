<!-- source: 3ba862d1356b -->
# HexLine

Bytene i en annen linjes tekst som heksadesimale par, redigert som heksadesimalt: DOS Navigators `THexLine`, som visningens *Søk*-boks setter under *Søk etter*. Den viser og redigerer teksten i [InputLine](input-line.md) som dens `link` angir; skriving i den ene endrer begge.

![En dialogboks med en tekstlinje og, under den, den samme teksten som heksadesimale byte](../../en/widgets/shots/hex-line.svg)

## I markering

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

`data` holder bytene. De er teksten i `encoding`, men en heksadesimal redigering kan lage byte som ikke er tekst i den (`FF` i UTF-8): `data` beholder dem, og tekstlinjen viser `U+FFFD` for det som ikke kan dekodes. Les `data`, ikke teksten, når det er bytene du vil ha.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `link` | `None` | `InputLine` hvis tekst denne viser; i markering en `id` fra samme dokument. |
| `encoding` | `"utf-8"` | Hva teksten er i byte. |
| `data` | `b""` | Bytene, erstattet i sin helhet ved hver redigering. |
| `cursor` | `0` | Byten markøren står på. |
| `low` | `False` | Om markøren står på bytens lave halvbyte. |

## Taster

| Tast | Hva den gjør |
|---|---|
| `0`-`9`, `A`-`F` | Setter den høye halvbyten, så den lave, og går så videre; etter slutten legges først en `00`-byte til |
| Left, Right | Flytter en halvbyte |
| Backspace | Sletter byten foran (den under markøren, på dens lave halvbyte) |
| Delete | Sletter byten under markøren |
| Up | Forrige kontroll, som Shift+Tab |

Enhver annen skrivbar tast svelges. Tab, Enter og Esc tilhører dialogboksen. De to markørene følger hverandre, og linjen forblir venstre-til-høyre på en speilvendt skjerm.

## Se også

- [`HexLine` i bibliotekreferansen](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
