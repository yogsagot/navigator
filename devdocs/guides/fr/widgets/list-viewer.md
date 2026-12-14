<!-- source: 5b7e60cc24ee -->
# ListViewer

Une liste défilante avec un curseur, dans un cadre qui lui est propre : le `TListViewer` de Turbo Vision. Elle
dessine elle-même ses lignes, si bien qu'une ligne est une valeur quelconque, jamais un widget ; une barre de
défilement apparaît sur le cadre de droite dès que la liste est plus longue que ses lignes.
[TreeView](tree-view.md), [FileList](file-list.md) et [HistoryList](history-list.md) sont des listes de ce genre.

![Une liste de jeux de couleurs dans une boîte de dialogue, le curseur sur « nord »](../../en/widgets/shots/list-viewer.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

Dans une boîte de dialogue, une liste se passe de son propre cadre (`framed: False`), comme celles de DOS Navigator :
le cadre de la boîte de dialogue suffit, et la barre de défilement prend la dernière colonne. `items` et `cursor`
sont initialisés, jamais liés : la liste déplace elle-même le curseur, et une liste est remplacée, et non modifiée sur
place, pour compter comme changée (`schemes.items = [*schemes.items, "ember"]`).

## En Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` est l'élément sous le curseur (`schemes.selected == "nord"`), ou `None` dans une liste vide.

Ce que dit une ligne, les légendes du cadre et ce que signifie Enter sont des méthodes à surcharger :

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `items` | `[]` | Ce qui est listé. Initialisé, jamais lié ; remplacez-le pour le changer. |
| `cursor` | `0` | La ligne où se trouve le curseur. Initialisé, jamais lié. |
| `scroll` | `0` | La première ligne affichée ; elle suit le curseur d'elle-même. |
| `header` | `0` | Les lignes réservées sous le cadre du haut, pour les en-têtes de colonnes. |
| `framed` | `True` | Si la liste dessine son propre cadre ; sans lui, la barre de défilement prend la dernière colonne. |
| `tooltips` | `[]` | Une infobulle par élément, dans l'ordre des éléments. |
| `page_keys` | `True` | Si PgUp et PgDn font défiler la liste d'une page ; sinon, elles passent vers l'extérieur (à un TabView). |
| `error` | `None` | Un message affiché à la place des lignes. |

La ligne du curseur ne s'affiche que tant que la liste a le clavier.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Up, Down | La ligne précédente ou suivante |
| PgUp, PgDn | Une page vers le haut ou vers le bas |
| Home, End | La première ou la dernière ligne |
| Enter | `choose()` : rien, tant qu'une sous-classe ne dit pas quoi |

Un clic déplace le curseur et un bouton maintenu le fait glisser, en défilant au-delà des bords ; un double clic est
`choose()` ; la molette fait défiler de trois lignes.

## Voir aussi

- [`ListViewer` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
