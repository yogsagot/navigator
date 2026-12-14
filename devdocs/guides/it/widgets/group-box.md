<!-- source: 9e5d10a7bc22 -->
# GroupBox

Una cornice singola con titolo attorno a controlli correlati, come DOS Navigator disegnava i riquadri di
*Informazioni di sistema*: la vista con cornice di Turbo Vision con un'etichetta sulla riga superiore. Non prende mai
la tastiera; la prendono i controlli al suo interno.

![Un riquadro di gruppo intitolato Options attorno a due caselle di controllo](../../en/widgets/shots/group-box.svg)

## Nel markup

I figli si collocano nelle coordinate proprie del riquadro; la cornice occupa la riga e la colonna esterne su ogni
lato, quindi la prima cella libera è `x: 1`, `y: 1`.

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

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `title` | `""` | La didascalia sul bordo superiore, rientrata di due celle, con uno spazio su ciascun lato; una sequenza `~A~` viene disegnata nel colore delle scorciatoie. Vuota: nessuna didascalia. |

| Proprietà di stile | Predefinito | Che cos'è |
|---|---|---|
| `border` | `single` | I caratteri della cornice: uno degli insiemi di caratteri per riquadri (`single`, `double`...). |

Le sue parti sono `title` e `shortcut`, perché un foglio di stile possa colorare la didascalia e la sua lettera
evidenziata.

## Vedi anche

- [`GroupBox` nel riferimento della libreria](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Fogli di stile](../06-stylesheets.md)
