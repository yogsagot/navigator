<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Fenêtre > Liste* (Alt+0) : le *Gestionnaire de fenêtres* de DOS Navigator. Il liste les fenêtres d'un
[Desktop](desktop.md), celle du dessus en premier, dans une [WindowList](window-list.md) ; OK répond par la fenêtre
sous le curseur, Fermer ferme cette fenêtre et reste ouvert tant qu'il en reste.

![Le Windows Manager listant trois fenêtres](../../en/widgets/shots/window-manager-dialog.svg)

Le bureau l'ouvre lui-même pour la commande `WindowManager` (Alt+0, Win+0) et met au premier plan la fenêtre choisie,
si bien qu'une application n'a généralement besoin de rien de plus que la touche.

## En balisage

Un document en dérive pour changer ce qu'il dit ou la page d'aide que demande son bouton Aide ; dans la moitié écrite
à la main, la liste est `windows` et les boutons sont `pick`, `shut`, `abandon` et `helper` :

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## En Python

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

Exécutez-le comme n'importe quelle boîte de dialogue, depuis une tâche que le gestionnaire lance, jamais attendu dans
le gestionnaire :

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Propriétés

| Nom | Ce que c'est |
|---|---|
| `desktop` | Le bureau dont les fenêtres sont listées ; l'argument du constructeur. |
| `windows` | La [WindowList](window-list.md). |
| `refresh()` | Lister de nouveau les fenêtres visibles du bureau, celle du dessus en premier. |
| `accept()` | La fenêtre sous le curseur : la réponse de la boîte de dialogue. |
| `close_selected()` | Fermer la fenêtre sous le curseur, en demandant d'abord s'il le faut. |

C'est un [Dialog](dialog.md) de 70 sur 14, chaque rectangle étant celui de l'original. Fermer est grisé tant que la
fenêtre sous le curseur n'est pas `closable`, et la boîte de dialogue se ferme quand la dernière fenêtre se ferme.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Enter, Alt+K | Répondre par la fenêtre sous le curseur |
| Alt+L | Fermer cette fenêtre |
| 1 .. 9 | Répondre par la fenêtre portant ce numéro |
| Esc | Annuler |
| Alt+H | Aide : la commande `Help` de l'application |

## Voir aussi

- [`WindowManagerDialog` dans la référence de la bibliothèque](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Fenêtres et menus](../10-windows-and-menus.md)
