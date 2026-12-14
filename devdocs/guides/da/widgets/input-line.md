<!-- source: c5da391243bf -->
# InputLine

Én linje redigerbar tekst med en caret (tekstmarkøren): Turbo Visions `TInputLine`. Som regel står den i en
dialogboks, ofte inde i et [Field](field.md), som tilføjer en tekst og en historikknap.

![En inputlinje i en dialogboks, med "readme.txt"](../../en/widgets/shots/input-line.svg)

## I markup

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

`value` får en startværdi, men bindes aldrig: widgetten tildeler den ved hvert tastetryk. Giv en starttekst fra
Python (`dialog.new_name.value = "readme.txt"`) eller som konstruktørens nøgleordsargument.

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

Læs teksten tilbage fra `accept()` eller efter dialogboksen har svaret: `name.value`.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `value` | `""` | Teksten. Får en startværdi, bindes aldrig. |
| `max_length` | `0` | Den længste tekst, den tager imod; `0` for ingen grænse. |
| `password` | `False` | Viser hvert tegn som `*` og kopierer intet af det. |

## Taster

| Tast | Hvad den gør |
|---|---|
| Left, Right, Home, End | Flyt caret; Ctrl+Left/Right ord for ord; med Shift markeres |
| Backspace, Delete | Slet et tegn eller markeringen |
| Ctrl+Insert, Ctrl+C | Kopiér markeringen |
| Shift+Insert, Ctrl+V | Indsæt |
| Down | Fold historikken ud, når linjen har en |

Et tryk sætter caret under musemarkøren, et træk markerer, og et dobbeltklik markerer et ord.

## Se også

- [`InputLine` i biblioteksreferencen](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
