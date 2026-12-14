<!-- source: c5da391243bf -->
# InputLine

Ena vrstica besedila, ki ga je mogoče urejati, s kazalcem besedila (caret): `TInputLine` iz Turbo Visiona. Navadno
stoji v pogovornem oknu, pogosto znotraj [Field](field.md), ki doda napis in gumb zgodovine.

![Vnosna vrstica v pogovornem oknu z besedilom „readme.txt“](../../en/widgets/shots/input-line.svg)

## V oznakah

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

`value` dobi začetno vrednost, nikoli se ne veže: gradnik ga nastavi ob vsakem pritisku tipke. Začetno besedilo
podajte iz Pythona (`dialog.new_name.value = "readme.txt"`) ali kot ključni argument konstruktorja.

## V Pythonu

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

Besedilo preberite nazaj v `accept()` ali potem, ko pogovorno okno odgovori: `name.value`.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `value` | `""` | Besedilo. Dobi začetno vrednost, nikoli se ne veže. |
| `max_length` | `0` | Najdaljše besedilo, ki ga sprejme; `0` pomeni brez omejitve. |
| `password` | `False` | Vsak znak prikaže kot `*` in ničesar od njega ne kopira. |

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Left, Right, Home, End | Premik kazalca besedila; Ctrl+Left/Right po besedah; s Shift izbira |
| Backspace, Delete | Izbriše znak ali izbor |
| Ctrl+Insert, Ctrl+C | Kopira izbor |
| Shift+Insert, Ctrl+V | Prilepi |
| Down | Spusti zgodovino, kadar jo vrstica ima |

Pritisk miške postavi kazalec besedila pod kazalec miške, vlečenje izbira, dvoklik pa izbere besedo.

## Glejte tudi

- [`InputLine` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
