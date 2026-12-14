<!-- source: 61af99a2ba22 -->
# VerticalLayout

Des enfants les uns sous les autres, de haut en bas, chacun aussi large que la disposition. La disposition calcule la hauteur de chaque enfant, si bien que ses enfants ne prennent ni `y`, ni `height`, ni `anchors` : chacun demande de la place avec les indications de style `basis` et `grow`. Une disposition ne dessine rien elle-même.

![Une colonne de lignes de saisie avec leurs légendes et une rangée de boutons en bas](../../en/widgets/shots/vertical-layout.svg)

## En balisage

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

Chaque enfant a une base fixe et `grow: 0`, sauf le libellé vide, qui prend ce qui reste : agrandissez la boîte de dialogue en hauteur et les boutons restent en bas. Une disposition dans une disposition, c'est ainsi qu'on construit une boîte à partir de lignes et de colonnes.

## En Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `spacing` | `0` | Les lignes vides entre deux enfants visibles. |
| `justify` | `"start"` | `start`, `center` ou `end` : où se placent les enfants quand aucun ne s'agrandit et qu'ils ne remplissent pas la colonne. |

Chaque enfant porte deux indications de style, lues par la disposition :

| Indication | Valeur par défaut | Ce que c'est |
|---|---|---|
| `basis` | `0` | Les lignes que l'enfant demande, accordées en premier, dans l'ordre. |
| `grow` | `1` | Son poids dans ce qui reste une fois chaque base accordée ; `0` le garde à sa base. |

Un enfant caché ne reçoit ni place ni espacement : en cacher un referme donc le vide. Un enfant à qui il ne reste aucune ligne est ramené à zéro plutôt que d'écraser ceux qui le précèdent.

## Voir aussi

- [`VerticalLayout` dans la référence de la bibliothèque](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md#dispositions)
