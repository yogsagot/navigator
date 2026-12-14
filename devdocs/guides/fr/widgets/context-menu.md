<!-- source: cb0792a55b81 -->
# ContextMenu

Le menu propre d'un widget, ouvert là où l'utilisateur le désigne : un clic droit, la touche Menu ou Shift+F10. Un
écart : DOS Navigator et Turbo Vision n'en avaient pas. Deux pièces : `ContextMenu`, un
[SubMenu](menu-bar.md#submenu-menuitem-et-menuline) déclaré comme enfant du widget auquel il appartient, qui ne
rejoint jamais la barre de menus ; et `ContextMenuHost`, le mixin qui l'ouvre dans un [PopupMenu](popup-menu.md) et
exécute la commande choisie depuis l'hôte.

![Une liste dans une fenêtre, son menu contextuel ouvert au-dessus d'une ligne](../../en/widgets/shots/context-menu.svg)

## En balisage

Une [Window](window.md) n'a besoin d'aucun mixin : son `local_menu` est le menu qu'elle ouvre. Désignez-y un enfant
`ContextMenu`, ou un `SubMenu` que la barre affiche aussi, pour que les deux ne fassent qu'une seule liste :

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Une [InputLine](input-line.md) a ses propres *Couper*, *Copier*, *Coller*, *Effacer* et *Tout sélectionner*.

## En Python

Tout autre widget intègre le mixin `ContextMenuHost` et possède un enfant `ContextMenu` :

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

La commande choisie s'exécute depuis l'hôte, et non depuis ce qui avait le clavier, si bien que les gestionnaires
`on_*` et les `commands:` de l'hôte y répondent.

## Les hooks

Un hôte peut redéfinir ceux-ci ; chacun a un comportement par défaut.

| Méthode | Valeur par défaut | Ce que c'est |
|---|---|---|
| `context_menu()` | le premier enfant `ContextMenu` visible | Le menu à montrer maintenant, ou None pour aucun. Redéfinissez-la pour en construire un qui dépend de ce qui se trouve sous le pointeur. |
| `prepare_context(x, y)` | rien | Amener le curseur propre de l'hôte sur un clic, avant que la boîte ne s'ouvre. |
| `context_point()` | sous le curseur de saisie, sinon `(1, 1)` | Où le clavier ouvre la boîte. |
| `context_focus` | `True` | Si l'ouverture du menu donne le clavier à l'hôte. |

Un hôte qui donne un autre sens au bouton droit renvoie None depuis `context_menu()` pour un clic.

D'autre code ajoute des entrées à tous les hôtes d'une classe avec `contribute(HostClass, add)`, où `add(host, menu)`
les ajoute ; elles sont retirées à nouveau quand la boîte se ferme, et `withdraw()` reprend la contribution.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Clic droit | Préparer au pointeur, puis y ouvrir le menu |
| Menu, Shift+F10 | La commande `ShowContextMenu` : l'ouvrir à `context_point()` |

Dans la boîte, les touches sont celles d'un [PopupMenu](popup-menu.md), et le bouton droit choisit aussi.

## Voir aussi

- [`ContextMenu` dans la référence de la bibliothèque](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Fenêtres et menus](../10-windows-and-menus.md)
