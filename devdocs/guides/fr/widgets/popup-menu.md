<!-- source: 2dc25dfcc489 -->
# PopupMenu

Une boîte de menu ouverte seule, n'importe où, qui répond par l'entrée choisie : le `TMenuPopup` de Turbo Vision, ce
que DOS Navigator exécutait pour proposer les lettres de lecteur au-dessus d'un panneau. Il s'exécute comme une boîte
de dialogue : `execute()` renvoie le `MenuItem` choisi, ou None pour Esc.

![Un menu surgissant intitulé « Go to », son sous-menu Recent ouvert à côté](../../en/widgets/shots/popup-menu.svg)

Ses entrées n'ont besoin d'aucune commande : le menu surgissant répond par l'entrée, et l'appelant agit en
conséquence. Une entrée qui nomme bel et bien une commande est grisée tant que rien ne peut l'exécuter.

## En balisage

Les entrées sont un `SubMenu`, déclaré comme n'importe quel menu ; le menu surgissant est créé et exécuté depuis
Python :

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## En Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

Exécutez-le depuis une tâche que le gestionnaire lance, jamais attendu dans le gestionnaire, et lisez la réponse :

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## Propriétés

Toutes sont celles du constructeur : `PopupMenu(menu, x, y, *, ...)`.

| Argument | Valeur par défaut | Ce que c'est |
|---|---|---|
| `menu` | un `SubMenu` vide | Les entrées. |
| `x`, `y` | `0`, `0` | Le coin supérieur gauche de la boîte à l'écran ; ramené dans l'écran s'il ne tenait pas. |
| `current` | `-1` | L'entrée sélectionnée à l'ouverture ; -1 pour la première qui peut l'être. |
| `title`, `footer` | `""` | Les légendes dans le cadre du haut et du bas de la boîte. |
| `behind` | `None` | Le widget dont le point de vue décide si la commande d'une entrée est activée. |
| `keys` | `()` | Les touches qui ferment la boîte sur l'entrée sélectionnée ; `pressed` dit laquelle, `selected` où. |
| `buttons` | `("left",)` | Les boutons de la souris qui choisissent ; un menu contextuel ajoute `"right"`. |
| `submenu` | `None` | `(index, current)` : un sous-menu de la première boîte à ouvrir aussitôt, et son entrée à sélectionner. |
| `hints` | `()` | Ce que dit la barre des touches tant qu'il est ouvert, sous forme de paires `(label, caption)`. |
| `help_topic` | `""` | Ce que F1 affiche quand l'entrée sélectionnée ne nomme aucune rubrique. |

Après sa fermeture, `selected` est l'indice de l'entrée qui était sélectionnée et `pressed` la touche de `keys` qui
l'a fermé, ou None. Une boîte plus haute que l'écran est coupée à sa taille et défile.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Up, Down, Home, End | Se déplacer, en sautant les séparateurs et en revenant au début |
| PgUp, PgDn | La hauteur d'une boîte, quand elle défile |
| Enter, la lettre marquée | Choisir ; un sous-menu s'ouvre à côté de son entrée |
| Right, Left | Ouvrir le sous-menu sélectionné ; fermer la boîte du dessus |
| Esc | Fermer la boîte du dessus ; la dernière répond None |
| F1 | Aide : le `help_topic` de l'entrée sélectionnée |

Un clic choisit ce sur quoi le bouton est relâché ; un appui en dehors de toutes les boîtes ferme le menu surgissant.

## Voir aussi

- [`PopupMenu` dans la référence de la bibliothèque](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Fenêtres et menus](../10-windows-and-menus.md)
