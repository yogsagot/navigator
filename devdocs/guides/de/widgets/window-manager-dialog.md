<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Fenster > Liste* (Alt+0): die *Fensterverwaltung* von DOS Navigator. Sie listet die Fenster eines [Desktop](desktop.md) auf, das oberste zuerst, in einer [WindowList](window-list.md); OK antwortet mit dem Fenster unter dem Cursor, *Schließen* schließt dieses Fenster und bleibt offen, solange noch welche übrig sind.

![Die Fensterverwaltung mit drei aufgelisteten Fenstern](../../en/widgets/shots/window-manager-dialog.svg)

Der Desktop öffnet sie für den Befehl `WindowManager` (Alt+0, Win+0) selbst und holt das gewählte Fenster nach vorn, sodass eine Anwendung meist nichts weiter braucht als die Taste.

## In Markup

Ein Dokument leitet von ihr ab, um zu ändern, was sie anzeigt oder welche Hilfeseite ihre Schaltfläche Hilfe anfordert; in der handgeschriebenen Hälfte heißt die Liste `windows` und die Schaltflächen `pick`, `shut`, `abandon` und `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## In Python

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

Führen Sie sie wie jeden Dialog aus, in einer Task, die der Handler startet, nie mit await innerhalb des Handlers:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Eigenschaften

| Name | Bedeutung |
|---|---|
| `desktop` | Der Desktop, dessen Fenster aufgelistet werden; das Argument des Konstruktors. |
| `windows` | Die [WindowList](window-list.md). |
| `refresh()` | Die sichtbaren Fenster des Desktops neu auflisten, das oberste zuerst. |
| `accept()` | Das Fenster unter dem Cursor: die Antwort des Dialogs. |
| `close_selected()` | Das Fenster unter dem Cursor schließen und vorher fragen, falls es muss. |

Sie ist ein [Dialog](dialog.md) von 70 mal 14, jedes Rechteck wie im Original. *Schließen* ist ausgegraut, solange das Fenster unter dem Cursor nicht `closable` ist, und der Dialog schließt sich, wenn das letzte Fenster geschlossen wird.

## Tasten

| Taste | Wirkung |
|---|---|
| Enter, Alt+K | Mit dem Fenster unter dem Cursor antworten |
| Alt+L | Dieses Fenster schließen |
| 1 .. 9 | Mit dem Fenster dieser Nummer antworten |
| Esc | Abbrechen |
| Alt+H | Hilfe: der Befehl `Help` der Anwendung |

## Siehe auch

- [`WindowManagerDialog` in der Bibliotheksreferenz](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Fenster und Menüs](../10-windows-and-menus.md)
