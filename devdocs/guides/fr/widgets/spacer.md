<!-- source: 150e2eb92d86 -->
# Spacer

De l'espace vide : un widget qui remplit sa zone avec son fond et rien d'autre. Dans une disposition, il prend
l'espace qui reste et écarte ses voisins. Ici, il garde *Help* à gauche d'une rangée de boutons, et *OK* et *Cancel*
à droite.

![Une boîte de dialogue dont les boutons sont écartés : Help à gauche, OK et Cancel à droite](../../en/widgets/shots/spacer.svg)

## En balisage

Les boutons demandent leur largeur (`basis`) et aucune part du reste (`grow: 0`) ; l'espaceur ne dit rien, il
s'agrandit donc.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## En Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Propriétés

Aucune qui lui soit propre. Il est dessiné dans le fond de son style résolu, si bien qu'une règle de feuille de style
ou un `inline_style` peut le colorer ; dans une disposition, il prend les indications `basis` et `grow` que prend
n'importe quel enfant (`grow` vaut 1 sauf indication contraire).

`Spacer` est écrit en Python seul : une sous-classe ordinaire de `Widget` avec un `render`, sans moitié en balisage.
C'est le plus petit exemple de composant qui n'est que du Python.

## Voir aussi

- [`Spacer` dans la référence de la bibliothèque](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Composants](../08-components.md)
