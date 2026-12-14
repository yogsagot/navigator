<!-- source: 9e5d10a7bc22 -->
# GroupBox

Un marc senzill amb títol al voltant de controls relacionats, com dibuixava els seus quadres la *Informació del
sistema* de DOS Navigator: la vista amb marc de Turbo Vision amb una etiqueta a la línia de dalt. No pren mai el
teclat; el prenen els controls de dins.

![Un quadre de grup titulat Options al voltant de dues caselles de selecció](../../en/widgets/shots/group-box.svg)

## En marcatge

Els fills es col·loquen en les coordenades pròpies del quadre; el marc ocupa la fila i la columna exteriors de cada
costat, de manera que la primera cel·la lliure és `x: 1`, `y: 1`.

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

## En Python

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

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `title` | `""` | El rètol de la vora de dalt, dues cel·les endins, amb un espai a cada costat; un tram `~A~` es dibuixa amb el color de drecera. Buit: sense rètol. |

| Propietat d'estil | Per defecte | Què és |
|---|---|---|
| `border` | `single` | Els caràcters del marc: un dels jocs de caràcters de quadre (`single`, `double`...). |

Les seves parts són `title` i `shortcut`, perquè un full d'estils pugui acolorir el rètol i la seva lletra marcada.

## Vegeu també

- [`GroupBox` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Fulls d'estils](../06-stylesheets.md)
