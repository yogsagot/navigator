<!-- source: c5da391243bf -->
# InputLine

Eén regel bewerkbare tekst met een invoerpositie: de `TInputLine` van Turbo Vision. Meestal staat hij in een
dialoogvenster, vaak binnen een [Field](field.md), dat een opschrift en een geschiedenisknop toevoegt.

![Een invoerregel in een dialoogvenster, met "readme.txt"](../../en/widgets/shots/input-line.svg)

## In opmaak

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

`value` wordt gevuld, nooit gebonden: de widget wijst hem bij elke toetsaanslag toe. Geef een begintekst vanuit
Python (`dialog.new_name.value = "readme.txt"`) of als keywordargument van de constructor.

## In Python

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

Lees de tekst terug in `accept()` of nadat het dialoogvenster geantwoord heeft: `name.value`.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `value` | `""` | De tekst. Gevuld, nooit gebonden. |
| `max_length` | `0` | De langste tekst die hij aanneemt; `0` voor geen grens. |
| `password` | `False` | Toont elk teken als `*` en kopieert er niets van. |

## Toetsen

| Toets | Wat het doet |
|---|---|
| Left, Right, Home, End | Verplaatsen de invoerpositie; Ctrl+Left/Right per woord; met Shift selecteren ze |
| Backspace, Delete | Verwijderen een teken, of de selectie |
| Ctrl+Insert, Ctrl+C | Kopiëren de selectie |
| Shift+Insert, Ctrl+V | Plakken |
| Down | Klapt de geschiedenis open, als de regel er een heeft |

Een druk zet de invoerpositie onder de aanwijzer, slepen selecteert en een dubbelklik selecteert een woord.

## Zie ook

- [`InputLine` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
