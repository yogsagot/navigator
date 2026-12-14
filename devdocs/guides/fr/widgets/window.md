<!-- source: 7ab097e11283 -->
# Window

Une fenêtre encadrée sur un [Desktop](desktop.md), que l'utilisateur peut déplacer, redimensionner, agrandir et
fermer : le `TWindow` de Turbo Vision. Les fenêtres se chevauchent ; celle du dessus est active et a le clavier.

![Une fenêtre intitulée « Bookmarks » contenant une liste](../../en/widgets/shots/window.svg)

## En balisage

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

Le rectangle est un état : un déplacement, un redimensionnement et un agrandissement affectent `x`, `y`, `width` et
`height` ; donnez-leur donc des valeurs de départ avec `=`, jamais une liaison.

## En Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Une fenêtre s'affiche en l'ouvrant sur un bureau, qui la numérote, la place au-dessus et lui donne le clavier :

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `title` | `""` | Affiché centré sur le bord supérieur. |
| `number` | `0` | Sa place dans Win+1 .. Win+9 et dans la bande des fenêtres ; c'est le bureau qui la donne. |
| `closable` | `True` | Si l'icône `[■]` est dessinée et la ferme. |
| `zoomable` | `True` | Si l'icône `[↑]` est dessinée et si un double clic sur le titre l'agrandit. |
| `resizable` | `True` | Si le coin inférieur droit est une poignée. |
| `tileable` | `True` | Si *Fenêtre > Mosaïque* et *Cascade* la disposent. |
| `min_width`, `min_height` | `16`, `6` | Le plus petit qu'un redimensionnement puisse la rendre. |
| `zoomed` | `False` | Elle remplit tout le bureau ; basculé par `toggle_zoom()`, jamais lié. |
| `first_focus` | `None` | Le contrôle où va le clavier chaque fois qu'elle devient active. |
| `local_menu` | `None` | Le menu qu'un clic droit ou Shift+F10 ouvre au-dessus d'elle ; voir [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Ce que montre F1 tant qu'elle est active. |

Une fenêtre qui a quelque chose à perdre répond `True` à `must_ask()` et pose la question dans `ask_to_close()` ;
l'icône de fermeture, Ctrl+F4, *Tout fermer* et la sortie passent par elles.

## Touches

Les touches du bureau agissent sur la fenêtre active :

| Touche | Ce qu'elle fait |
|---|---|
| Ctrl+F5 | Taille et position : les flèches déplacent, Shift+flèches redimensionnent, Enter garde, Esc annule |
| Alt+Z | Agrandir, ou revenir |
| F9, Shift+F9 | La fenêtre suivante ou précédente |
| Ctrl+F4 | Fermer |
| Alt+0 | La liste des fenêtres ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | La fenêtre portant ce numéro |

Un glisser sur le titre la déplace, un glisser sur la poignée la redimensionne, un clic sur `[■]` la ferme.

## Voir aussi

- [`Window` dans la référence de la bibliothèque](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Fenêtres et menus](../10-windows-and-menus.md)
