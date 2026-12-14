<!-- source: c5da391243bf -->
# InputLine

Üks rida muudetavat teksti tekstikursoriga (caret): Turbo Visioni `TInputLine`. Tavaliselt asub see dialoogiaknas,
sageli vidinas [Field](field.md), mis lisab pealdise ja ajaloo nupu.

![Sisestusrida dialoogiaknas, milles on „readme.txt“](../../en/widgets/shots/input-line.svg)

## Märgistuses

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

`value` antakse algväärtusega, seda ei seota kunagi: vidin omistab selle igal klahvivajutusel. Andke algtekst
Pythonist (`dialog.new_name.value = "readme.txt"`) või konstruktori võtmesõnaargumendina.

## Pythonis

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

Lugege tekst tagasi meetodis `accept()` või pärast seda, kui dialoogiaken on vastanud: `name.value`.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `value` | `""` | Tekst. Antakse algväärtusega, ei seota kunagi. |
| `max_length` | `0` | Pikim tekst, mida see vastu võtab; `0` tähendab piiranguta. |
| `password` | `False` | Näitab iga märki kui `*` ja ei kopeeri sellest midagi. |

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Left, Right, Home, End | Liigutab tekstikursorit; Ctrl+Left/Right sõnade kaupa; koos Shiftiga valib |
| Backspace, Delete | Kustutab märgi või valiku |
| Ctrl+Insert, Ctrl+C | Kopeerib valiku |
| Shift+Insert, Ctrl+V | Kleebib |
| Down | Avab ajaloo, kui real see on |

Vajutus paneb tekstikursori hiirekursori alla, lohistamine valib ja topeltklõps valib sõna.

## Vaata ka

- [`InputLine` teegi teatmikus](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
