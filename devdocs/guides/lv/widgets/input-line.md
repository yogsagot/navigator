<!-- source: c5da391243bf -->
# InputLine

Viena rediģējama teksta rinda ar kursoru: Turbo Vision `TInputLine`. Parasti tā atrodas dialogā, bieži
[Field](field.md) iekšpusē, kas pievieno parakstu un vēstures pogu.

![Ievades rinda dialogā ar "readme.txt"](../../en/widgets/shots/input-line.svg)

## Iezīmēšanā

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

`value` tiek iestatīts, nekad piesaistīts: logrīks to piešķir pie katra taustiņspiediena. Sākuma tekstu dodiet no
Python (`dialog.new_name.value = "readme.txt"`) vai kā konstruktora atslēgvārda argumentu.

## Python kodā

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

Tekstu nolasiet no `accept()` vai pēc tam, kad dialogs atbildējis: `name.value`.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `value` | `""` | Teksts. Iestatīts, nekad piesaistīts. |
| `max_length` | `0` | Garākais teksts, ko tā pieņem; `0` nozīmē bez ierobežojuma. |
| `password` | `False` | Rāda katru rakstzīmi kā `*` un neko no tā nekopē. |

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Left, Right, Home, End | Pārvieto kursoru; Ctrl+Left/Right pa vārdiem; ar Shift atlasa |
| Backspace, Delete | Dzēš rakstzīmi vai atlasīto |
| Ctrl+Insert, Ctrl+C | Kopē atlasīto |
| Shift+Insert, Ctrl+V | Ielīmē |
| Down | Nolaiž vēsturi, ja rindai tāda ir |

Nospiešana noliek kursoru zem rādītāja, vilkšana atlasa, un dubultklikšķis atlasa vārdu.

## Skatīt arī

- [`InputLine` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
