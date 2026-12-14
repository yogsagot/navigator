<!-- source: c5da391243bf -->
# InputLine

Eine Zeile bearbeitbaren Texts mit Einfügemarke: `TInputLine` von Turbo Vision. Meist sitzt sie in einem Dialog, oft
in einem [Field](field.md), das eine Beschriftung und eine Verlaufsschaltfläche hinzufügt.

![Eine Eingabezeile in einem Dialog, die "readme.txt" enthält](../../en/widgets/shots/input-line.svg)

## In Markup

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

`value` wird vorbelegt, nie gebunden: Das Widget weist es bei jedem Tastendruck zu. Geben Sie einen Anfangstext aus
Python (`dialog.new_name.value = "readme.txt"`) oder als Schlüsselwortargument des Konstruktors.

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

Lesen Sie den Text in `accept()` oder nach der Antwort des Dialogs zurück: `name.value`.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `value` | `""` | Der Text. Vorbelegt, nie gebunden. |
| `max_length` | `0` | Der längste Text, den sie annimmt; `0` für keine Grenze. |
| `password` | `False` | Zeigt jedes Zeichen als `*` und kopiert nichts davon. |

## Tasten

| Taste | Wirkung |
|---|---|
| Left, Right, Home, End | Bewegen die Einfügemarke; Ctrl+Left/Right wortweise; mit Shift wird ausgewählt |
| Backspace, Delete | Löschen ein Zeichen oder die Auswahl |
| Ctrl+Insert, Ctrl+C | Kopieren die Auswahl |
| Shift+Insert, Ctrl+V | Einfügen |
| Down | Klappt den Verlauf auf, wenn die Zeile einen hat |

Ein Mausdruck setzt die Einfügemarke unter den Zeiger, Ziehen wählt aus, und ein Doppelklick wählt ein Wort aus.

## Siehe auch

- [`InputLine` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
