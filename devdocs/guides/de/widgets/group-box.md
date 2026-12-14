<!-- source: 9e5d10a7bc22 -->
# GroupBox

Ein betitelter einfacher Rahmen um zusammengehörige Steuerelemente, so wie *Systeminformationen* von DOS Navigator
seine Kästen zeichnete: Turbo Visions gerahmte Ansicht mit einer Beschriftung in der obersten Zeile. Sie nimmt nie
die Tastatur; das tun die Steuerelemente darin.

![Ein Gruppenrahmen mit dem Titel Options um zwei Kontrollkästchen](../../en/widgets/shots/group-box.svg)

## In Markup

Die Kinder werden in den eigenen Koordinaten des Rahmens platziert; der Rahmen belegt auf jeder Seite die äußere
Zeile und Spalte, sodass die erste freie Zelle `x: 1`, `y: 1` ist.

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

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `title` | `""` | Die Beschriftung auf der oberen Kante, zwei Zellen eingerückt, mit einem Leerzeichen auf jeder Seite; ein `~A~`-Abschnitt wird in der Kurztastenfarbe gezeichnet. Leer: keine Beschriftung. |

| Stileigenschaft | Standard | Bedeutung |
|---|---|---|
| `border` | `single` | Die Zeichen des Rahmens: einer der Rahmenzeichensätze (`single`, `double`...). |

Seine Teile sind `title` und `shortcut`, damit ein Stylesheet die Beschriftung und ihren markierten Buchstaben
einfärben kann.

## Siehe auch

- [`GroupBox` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stylesheets](../06-stylesheets.md)
