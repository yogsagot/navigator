<!-- source: 9e5d10a7bc22 -->
# GroupBox

Een enkel kader met een titel rond bij elkaar horende besturingselementen, zoals *Systeeminformatie* van DOS Navigator zijn vakken tekende: de omkaderde view van Turbo Vision met een label op de bovenste regel. Hij neemt nooit het toetsenbord; de besturingselementen erin doen dat.

![Een groepsvak met de titel Options rond twee selectievakjes](../../en/widgets/shots/group-box.svg)

## In opmaak

De kinderen worden in de eigen coördinaten van het vak geplaatst; het kader neemt aan elke kant de buitenste rij en kolom, dus de eerste vrije cel is `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## In Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `title` | `""` | Het opschrift op de bovenrand, twee cellen naar binnen, met aan elke kant een spatie; een `~A~`-reeks wordt in de sneltoetskleur getekend. Leeg: geen opschrift. |

| Stijleigenschap | Standaard | Wat het is |
|---|---|---|
| `border` | `single` | De tekens van het kader: een van de kadertekensets (`single`, `double`...). |

Zijn delen zijn `title` en `shortcut`, zodat een stylesheet het opschrift en de gemarkeerde letter ervan kan kleuren.

## Zie ook

- [`GroupBox` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stylesheets](../06-stylesheets.md)
