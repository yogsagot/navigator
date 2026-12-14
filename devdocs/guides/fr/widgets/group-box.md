<!-- source: 9e5d10a7bc22 -->
# GroupBox

Un cadre simple avec un titre autour de contrôles apparentés, comme DOS Navigator dessinait les cadres de ses *Informations système* : la vue encadrée de Turbo Vision, avec une légende sur sa ligne du haut. Il ne prend jamais le clavier ; ce sont les contrôles qu'il contient qui le prennent.

![Un cadre de groupe intitulé Options autour de deux cases à cocher](../../en/widgets/shots/group-box.svg)

## En balisage

Les enfants sont placés dans les coordonnées propres du cadre ; le cadre occupe la ligne et la colonne extérieures de chaque côté, si bien que la première cellule libre est `x: 1`, `y: 1`.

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

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `title` | `""` | La légende sur le bord supérieur, à deux cellules du coin, avec un blanc de chaque côté ; une séquence `~A~` est dessinée dans la couleur des raccourcis. Vide : pas de légende. |

| Propriété de style | Valeur par défaut | Ce que c'est |
|---|---|---|
| `border` | `single` | Les caractères du cadre : l'un des jeux de caractères de cadre (`single`, `double`...). |

Ses parties sont `title` et `shortcut`, pour qu'une feuille de style colore la légende et sa lettre marquée.

## Voir aussi

- [`GroupBox` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Feuilles de style](../06-stylesheets.md)
