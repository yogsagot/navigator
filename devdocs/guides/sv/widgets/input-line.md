<!-- source: c5da391243bf -->
# InputLine

En rad redigerbar text med en textmarkör: Turbo Visions `TInputLine`. Oftast sitter den i en dialogruta, ofta inuti
ett [Field](field.md), som lägger till en rubrik och en historikknapp.

![En inmatningsrad i en dialogruta, som håller ”readme.txt”](../../en/widgets/shots/input-line.svg)

## I märkspråket

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` får ett startvärde, binds aldrig: widgeten tilldelar det vid varje tangenttryckning. Ge en starttext från
Python (`dialog.new_name.value = "readme.txt"`) eller som ett nyckelordsargument till konstruktorn.

## I Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Läs tillbaka texten i `accept()` eller efter att dialogrutan har svarat: `name.value`.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `value` | `""` | Texten. Får ett startvärde, binds aldrig. |
| `max_length` | `0` | Den längsta text den tar emot; `0` för ingen gräns. |
| `password` | `False` | Visar varje tecken som `*` och kopierar ingenting av det. |

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Left, Right, Home, End | Flytta textmarkören; Ctrl+Left/Right ett ord i taget; med Shift markeras text |
| Backspace, Delete | Ta bort ett tecken, eller markeringen |
| Ctrl+Insert, Ctrl+C | Kopiera markeringen |
| Shift+Insert, Ctrl+V | Klistra in |
| Down | Fäll ut historiken, när raden har en |

Ett tryck placerar textmarkören under muspekaren, en dragning markerar och ett dubbelklick markerar ett ord.

## Se även

- [`InputLine` i biblioteksreferensen](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
