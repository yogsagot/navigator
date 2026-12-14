<!-- source: c5561b764015 -->
# HorizontalLayout

Des enfants côte à côte, de gauche à droite, chacun aussi haut que la disposition. La disposition calcule la largeur de chaque enfant, si bien que ses enfants ne prennent ni `x`, ni `width`, ni `anchors` : chacun demande de la place avec les indications de style `basis` et `grow`. Une disposition ne dessine rien elle-même.

![Une ligne de recherche : une légende, une ligne de saisie qui prend le reste, et un bouton](../../en/widgets/shots/horizontal-layout.svg)

## En balisage

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Étirez la boîte de dialogue et seule la ligne de saisie s'agrandit. Un enfant qui ne dit rien a `grow: 1` et partage à parts égales ce qui reste avec ses frères. Une règle de feuille de style le dit pour toute une classe à la fois : `Dialog Button { basis: 10; grow: 0 }`.

Chaque enfant est aussi haut que la disposition. La ligne fait une rangée de haut, le bouton est donc `flat`, car l'ombre d'un bouton a besoin d'une deuxième rangée.

## En Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Sur un widget déjà construit, `merge_style({"basis": 10, "grow": 0})` ajoute les indications à ce qu'il a.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `spacing` | `0` | Les cellules vides entre deux enfants visibles. |
| `justify` | `"start"` | `start`, `center` ou `end` : où se placent les enfants quand aucun ne s'agrandit et qu'ils ne remplissent pas la ligne. |

Chaque enfant porte deux indications de style, lues par la disposition :

| Indication | Valeur par défaut | Ce que c'est |
|---|---|---|
| `basis` | `0` | Les cellules que l'enfant demande, accordées en premier, dans l'ordre. |
| `grow` | `1` | Son poids dans ce qui reste une fois chaque base accordée ; `0` le garde à sa base. |

Un enfant caché ne reçoit ni place ni espacement. Changer le style d'un enfant ou le cacher réarrange les autres.

## Voir aussi

- [`HorizontalLayout` dans la référence de la bibliothèque](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md#dispositions)
