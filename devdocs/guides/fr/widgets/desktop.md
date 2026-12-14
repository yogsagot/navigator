<!-- source: 1c0cf3dcafd1 -->
# Desktop

La couche sur laquelle vivent les fenêtres : le `TDeskTop` de Turbo Vision, sans son fond. Il tient l'ordre des fenêtres (celle du dessus a le clavier), les numérote de 1 à 9 et exécute les commandes de fenêtre : zoom, suivante, fermer, mosaïque, cascade, la liste. Un bureau ne dessine rien lui-même, si bien que ce qui se trouve derrière lui apparaît entre les fenêtres ; ici, c'est le motif de bureau de DOS Navigator.

![Deux fenêtres qui se chevauchent sur un bureau, la seconde au-dessus et active](../../en/widgets/shots/desktop.svg)

## En balisage

Les fenêtres déclarées comme enfants d'un bureau s'y trouvent dès le départ, numérotées dans l'ordre ; la dernière est au-dessus. Leurs rectangles sont un état que l'utilisateur modifie : ils sont donc donnés avec `=`, jamais liés.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Placez le bureau là où les fenêtres peuvent aller, d'ordinaire en remplissant la bande entre une barre de menus et une barre des touches ; sa taille est liée par celui qui le place, et chaque fenêtre est ramenée dessus quand il rétrécit.

## En Python

`open()` ajoute une fenêtre au-dessus, la numérote et lui donne le clavier :

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Puis, l'application en marche :

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Propriétés et méthodes

| Nom | Ce que c'est |
|---|---|
| `active_window` | La fenêtre du dessus, qui a le clavier ; `None` sur un bureau vide. Réactive. |
| `open_windows` | Les fenêtres dans leur ordre d'arrivée, un tuple remplacé quand l'une s'ouvre ou se ferme. Réactive : liez-vous-y pour les lister. |
| `open(window)` | Mettre une fenêtre au-dessus, la numéroter et lui donner le clavier. |
| `activate(window)` | Faire passer une fenêtre au premier plan et rendre le clavier au contrôle qui l'avait en dernier. |
| `close_window(window)` | Retirer une fenêtre ; la suivante est activée et les numéros se resserrent. |
| `windows()` | Les fenêtres, de bas en haut. |
| `window_numbered(n)` | La fenêtre numéro *n*, s'il y en a une. |
| `next_window()`, `previous_window()` | Activer la fenêtre suivante ou précédente. |
| `tile()`, `cascade()`, `close_all()` | Les *Fenêtre > Mosaïque*, *Cascade* et *Tout fermer* de DOS Navigator. |

## Événements et touches

| Événement | Quand |
|---|---|
| `OpenedEvent` | Une fenêtre a été ouverte pendant que l'application tourne. |
| `EmptiedEvent` | La dernière fenêtre a été fermée. |

| Touche | Ce qu'elle fait |
|---|---|
| Ctrl+F5 | Redimensionner ou déplacer la fenêtre active |
| Alt+Z | Zoomer la fenêtre active |
| F9, Shift+F9 | La fenêtre suivante ou précédente |
| Ctrl+F4 | Fermer la fenêtre active |
| Alt+0, Win+0 | La liste des fenêtres |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | La fenêtre portant ce numéro |

Les touches parviennent au bureau après les propres enfants de la fenêtre active, si bien qu'une fenêtre peut en garder une pour elle.

## Voir aussi

- [`Desktop` dans la référence de la bibliothèque](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Fenêtres et menus](../10-windows-and-menus.md)
