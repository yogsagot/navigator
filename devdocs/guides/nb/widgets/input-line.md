<!-- source: c5da391243bf -->
# InputLine

Én linje med redigerbar tekst og et skrivemerke (caret): Turbo Visions `TInputLine`. Vanligvis står den i en
dialogboks, ofte inne i et [Field](field.md), som legger til en tekst og en historikknapp.

![En inndatalinje i en dialogboks, med «readme.txt»](../../en/widgets/shots/input-line.svg)

## I markering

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

`value` får en startverdi, men bindes aldri: widgeten tilordner den ved hvert tastetrykk. Gi en starttekst fra Python
(`dialog.new_name.value = "readme.txt"`) eller som konstruktørens nøkkelordargument.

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

Les teksten tilbake fra `accept()` eller etter at dialogboksen har svart: `name.value`.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `value` | `""` | Teksten. Får en startverdi, bindes aldri. |
| `max_length` | `0` | Den lengste teksten den godtar; `0` for ingen grense. |
| `password` | `False` | Viser hvert tegn som `*` og kopierer ingenting av det. |

## Taster

| Tast | Hva den gjør |
|---|---|
| Left, Right, Home, End | Flytter skrivemerket; Ctrl+Left/Right ord for ord; med Shift markeres |
| Backspace, Delete | Sletter et tegn, eller det markerte |
| Ctrl+Insert, Ctrl+C | Kopierer det markerte |
| Shift+Insert, Ctrl+V | Limer inn |
| Down | Folder ut historikken, når linjen har en |

Et trykk setter skrivemerket under pekeren, en dragning markerer og et dobbeltklikk markerer et ord.

## Se også

- [`InputLine` i bibliotekreferansen](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
