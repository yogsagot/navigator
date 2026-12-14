<!-- source: f217fd9d443a -->
# WindowStrip

Les fenêtres d'un [Desktop](desktop.md) sur une ligne, par numéro, celle du dessus marquée ; un clic sur l'une la fait passer au premier plan et la molette les parcourt. Navigator la place à l'extrémité droite de sa barre de menus. Elle ne dessine rien tant qu'il y a moins de deux fenêtres, puisqu'une seule n'est jamais hors de vue.

![Une barre de menus avec la bande des fenêtres à son extrémité droite, au-dessus de trois fenêtres](../../en/widgets/shots/window-strip.svg)

## En balisage

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

La bande vient après la barre, pour se dessiner par-dessus.

## En Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `desktop` | `None` | Le bureau dont les fenêtres sont listées. |
| `labels` | `False` | Si une puce porte le `short_name()` de la fenêtre après son numéro. |
| `align` | `"left"` | Le côté de sa largeur auquel les puces se tiennent : `"left"` ou `"right"`. |

Les noms trop longs pour la largeur sont raccourcis à parts égales, jusqu'aux seuls numéros ; ce qui ne tient toujours pas est compté à la fin sous la forme `+3`. L'infobulle d'une puce est le nom complet de sa fenêtre et la touche qui la fait passer au premier plan.

Ses parties pour une feuille de style : `WindowStrip::chip` et `WindowStrip::number`, chacune avec `:selected` pour la fenêtre du dessus.

## Événements et touches

Elle ne prend aucune touche. Un clic sur une puce active cette fenêtre ; la molette sur la bande fait passer au premier plan le numéro suivant ou précédent, en revenant du dernier au premier.

## Voir aussi

- [`WindowStrip` dans la référence de la bibliothèque](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Fenêtres et menus](../10-windows-and-menus.md)
