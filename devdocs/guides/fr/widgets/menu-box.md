<!-- source: ca7062c22550 -->
# MenuBox

Un menu ouvert : une colonne encadrée d'entrées dont l'une est sélectionnée, dessinée comme la dessine le
`TMenuBox.Draw` de Turbo Vision. Une [MenuBar](menu-bar.md) en fait descendre une sous sa légende et un
[PopupMenu](popup-menu.md) en ouvre une n'importe où ; une `MenuBox` est ce qu'ils dessinent, et elle ne prend aucune
touche à son compte.

![Une boîte de menu intitulée « Edit », la deuxième entrée sélectionnée et une autre grisée](../../en/widgets/shots/menu-box.svg)

Une application crée rarement une boîte elle-même : elle écrit le [SubMenu](menu-bar.md#submenu-menuitem-et-menuline)
et laisse une barre ou un menu surgissant l'ouvrir. Créez-en une directement pour dessiner un menu qui ne prend pas le
clavier, comme un aperçu.

## En balisage

Ce qu'affiche une boîte, ce sont les entrées d'un `SubMenu` ; la boîte elle-même est créée par celui qui l'ouvre :

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## En Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` est le `(width, height)` que prend une boîte pour *menu* : l'entrée la plus large plus six, sa
touche et deux espaces, jamais moins de dix ; une ligne par entrée et deux pour le cadre. Une boîte ouverte plus
courte que cela défile, avec `▲` et `▼` sur son cadre là où des entrées sont cachées.

## Propriétés

| Nom | Valeur par défaut | Ce que c'est |
|---|---|---|
| `menu` | `None` | Le `SubMenu` affiché ; le premier argument du constructeur. |
| `current` | `-1` | L'entrée sélectionnée, un indice dans `entries()` ; -1 pour aucune. |
| `title` | `""` | Une légende centrée dans le cadre du haut ; la boîte s'élargit pour la contenir. |
| `footer` | `""` | Une légende centrée dans le cadre du bas. |
| `behind` | `None` | Le widget dont le point de vue décide quelles entrées sont activées. |
| `shadow` | `True` | Elle projette l'ombre de Turbo Vision. |

Une entrée est grisée quand elle est `disabled` ou que rien ne peut exécuter sa commande depuis `behind` ; une bascule
active est cochée `√`. Ses parties pour une feuille de style : `MenuBox::item` et `MenuBox::hotkey`, chacune avec
`:selected` et `:disabled`.

## Touches

Aucune : la barre ou le menu surgissant qui l'a ouverte déplace `current` et choisit. `step(delta)`, `move(delta)` et
`page(delta)` sont leur moyen de la déplacer, en sautant les séparateurs.

## Voir aussi

- [`MenuBox` dans la référence de la bibliothèque](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Fenêtres et menus](../10-windows-and-menus.md)
