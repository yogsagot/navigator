<!-- source: ae6b7e0dd26f -->
# ButtonRow

De eigen rij knoppen van een dialoogvenster: elke knop even breed, twee cellen uit elkaar, gecentreerd. Een
[HorizontalLayout](horizontal-layout.md) die de knoppen plaatst die een dialoogvenster anders met de hand zou plaatsen.

![Een dialoogvenster met zijn eigen rij van drie knoppen: Replace, Skip en Cancel](../../en/widgets/shots/button-row.svg)

## In opmaak

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` laat de eigen OK en Cancel van het dialoogvenster weg; `buttons_row` somt in plaats daarvan deze
op, zodat ze als laatste in de tabvolgorde komen, zoals de eigen knoppen van het dialoogvenster zouden doen.

## In Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `button_width` | `11` | De cellen die elke knop krijgt (negen voor het knopvlak en de markeringen, één voor de schaduw, één lucht); `0` maakt elke knop zo breed als zijn opschrift. |
| `spacing` | `2` | De cellen tussen twee knoppen. |
| `justify` | `"center"` | Waar de rij staat; niets groeit, dus de knoppen blijven gecentreerd. |

De rij is twee rijen hoog, tenzij anders opgegeven. De eigen `basis` (en `grow`) van een kind in zijn `style:` gaat
voor `button_width`, en een verborgen knop geeft zijn plek op zodat de rest gecentreerd blijft.

## Zie ook

- [`ButtonRow` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
