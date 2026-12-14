<!-- source: c47ab470ac06 -->
# DockLayout

Des enfants ancrés contre les bords, et ce qui reste au milieu rempli. Chaque enfant dit où avec son indication de
style `dock`, et quelle épaisseur avec sa `basis`. Elle ne dessine rien elle-même ; ici, elle contient deux listes et
deux lignes de texte dans une boîte de dialogue.

![Une boîte de dialogue avec une ligne ancrée en haut, une en bas, une liste à gauche et une liste remplissant le reste](../../en/widgets/shots/dock-layout.svg)

## En balisage

Les indications vont dans le bloc `style:` de l'enfant. Les enfants des bords découpent leurs bandes dans ce qui
reste, dans l'ordre où ils viennent : le premier `top` est donc le plus haut, et un `left` placé après lui commence
en dessous.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## En Python

Les mêmes indications se donnent avec `merge_style`, sous forme de dictionnaire ou de chaîne de déclarations :

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Les indications, lues sur chaque enfant

| Indication | Valeur par défaut | Ce que c'est |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` ou `none`. |
| `basis` | `0` | L'épaisseur de l'enfant contre son bord : des lignes pour `top` et `bottom`, des colonnes pour `left` et `right`. |

- Chaque enfant `fill` reçoit **le même** rectangle restant ; plusieurs d'entre eux sont donc des couches, les
  suivants dessinés par-dessus les précédents ; ils sont placés après tous les bords, où qu'ils se trouvent parmi les
  enfants.
- `none` laisse la géométrie de l'enfant telle quelle : pour quelque chose qui flotte au-dessus du reste.
- Un enfant caché ne reçoit pas de bande, et les autres prennent sa place.

La disposition n'a pas de propriétés propres.

## Voir aussi

- [`DockLayout` dans la référence de la bibliothèque](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md#dispositions)
