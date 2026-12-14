<!-- source: 4d80a046ef86 -->
# WindowList

Une liste dont les lignes sont des fenêtres : le `TWindowList` de DOS Navigator, la liste qui se trouve dans le
[Gestionnaire de fenêtres](window-manager-dialog.md). Chaque ligne est le numéro de la fenêtre et son `list_name()` ;
le curseur est sur la fenêtre sur laquelle agir, si bien qu'aucune liste parallèle n'est à tenir en phase.

![Une liste de trois fenêtres dans une boîte de dialogue, chacune avec son numéro](../../en/widgets/shots/window-list.svg)

## En balisage

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

La liste est remplie depuis Python : `dialog.windows.show(desktop.windows())`.

## En Python

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` les liste, en demandant une seule fois son `list_name()` à chaque nouvelle fenêtre ; une fenêtre dont
le nom est vide est laissée de côté. `selected` est la fenêtre sous le curseur.

## Propriétés

`WindowList` est un [ListViewer](list-viewer.md) ; ses `items` sont les fenêtres.

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `items` | `[]` | Les fenêtres listées ; affectées par `show()`. |
| `cursor` | `0` | La ligne sur laquelle est le curseur. |
| `selected` | | La fenêtre sous le curseur, ou None. |

## Événements et touches

| Touche | Ce qu'elle fait |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Déplacer le curseur |
| Enter, un double clic | Émettre `ChosenEvent`, son `node` étant la fenêtre |
| 1 .. 9 | Choisir directement la fenêtre portant ce numéro |

## Voir aussi

- [`WindowList` dans la référence de la bibliothèque](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Fenêtres et menus](../10-windows-and-menus.md)
