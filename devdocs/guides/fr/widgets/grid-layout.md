<!-- source: 579f523063ca -->
# GridLayout

Des enfants dans des cellules égales, sur un nombre fixe de colonnes, remplies ligne par ligne. Elle ne dessine rien
elle-même : elle ne fait que placer ses enfants, c'est pourquoi elle est montrée ici tenant un pavé de boutons dans une
boîte de dialogue.

![Une boîte de dialogue avec neuf boutons dans une grille de trois sur trois](../../en/widgets/shots/grid-layout.svg)

## En balisage

Les enfants ne prennent ni `x`, ni `y`, ni taille : la disposition donne une cellule à chacun. La disposition
elle-même se place comme n'importe quel autre enfant de la boîte de dialogue.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## En Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Un enfant ajouté plus tard (`keys.add(...)`) ou masqué (`button.visible = False`) réarrange les autres : un enfant
masqué n'a pas de cellule.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `columns` | `1` | Le nombre de cellules par ligne. Il y a autant de lignes qu'il en faut aux enfants visibles. |
| `spacing` | `0` | Les cellules vides entre deux colonnes, et entre deux lignes. |

Chaque colonne est aussi large que les autres et chaque ligne aussi haute ; les cellules que la division laisse de
reste vont aux dernières colonnes et lignes. Il n'y a ni fusion de cellules ni taille par colonne, et les indications
`basis` et `grow` des enfants sont ignorées.

## Voir aussi

- [`GridLayout` dans la référence de la bibliothèque](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md#dispositions)
