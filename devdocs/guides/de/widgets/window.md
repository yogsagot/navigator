<!-- source: 7ab097e11283 -->
# Window

Ein gerahmtes Fenster auf einem [Desktop](desktop.md), das der Benutzer ziehen, in der Größe ändern, zoomen und
schließen kann: Turbo Visions `TWindow`. Fenster überlappen sich; das oberste ist aktiv und hat die Tastatur.

![Ein Fenster mit dem Titel „Bookmarks“, das eine Liste enthält](../../en/widgets/shots/window.svg)

## In Markup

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

Das Rechteck ist Zustand: Ziehen, Größenänderung und Zoom weisen `x`, `y`, `width` und `height` zu; geben Sie ihnen
daher Startwerte mit `=`, nie eine Bindung.

## In Python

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

Ein Fenster wird angezeigt, indem man es auf einem Desktop öffnet, der es nummeriert, nach oben legt und ihm die
Tastatur gibt:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `title` | `""` | Zentriert auf der oberen Kante gezeigt. |
| `number` | `0` | Sein Platz in Win+1 .. Win+9 und in der Fensterleiste; der Desktop vergibt ihn. |
| `closable` | `True` | Ob das Symbol `[■]` gezeichnet wird und es schließt. |
| `zoomable` | `True` | Ob das Symbol `[↑]` gezeichnet wird und ein Doppelklick auf den Titel zoomt. |
| `resizable` | `True` | Ob die rechte untere Ecke ein Griff ist. |
| `tileable` | `True` | Ob *Fenster > Nebeneinander* und *Überlappend* es anordnen. |
| `min_width`, `min_height` | `16`, `6` | Das Kleinste, auf das eine Größenänderung es bringen darf. |
| `zoomed` | `False` | Füllt den ganzen Desktop; umgeschaltet mit `toggle_zoom()`, nie gebunden. |
| `first_focus` | `None` | Das Steuerelement, zu dem die Tastatur geht, sobald es aktiv wird. |
| `local_menu` | `None` | Das Menü, das ein Rechtsklick oder Shift+F10 darüber öffnet; siehe [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Was F1 zeigt, solange es aktiv ist. |

Ein Fenster, das etwas zu verlieren hat, gibt aus `must_ask()` `True` zurück und fragt in `ask_to_close()`; das
Schließsymbol, Ctrl+F4, *Alle schließen* und das Beenden gehen über sie.

## Tasten

Die Tasten des Desktops wirken auf das aktive Fenster:

| Taste | Wirkung |
|---|---|
| Ctrl+F5 | Größe und Position: Pfeile bewegen, Shift+Pfeile ändern die Größe, Enter behält, Esc macht rückgängig |
| Alt+Z | Zoomen oder zurück |
| F9, Shift+F9 | Das nächste oder vorige Fenster |
| Ctrl+F4 | Schließen |
| Alt+0 | Die Fensterliste ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Das Fenster mit dieser Nummer |

Ziehen am Titel bewegt es, Ziehen am Griff ändert seine Größe, ein Klick auf `[■]` schließt es.

## Siehe auch

- [`Window` in der Bibliotheksreferenz](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Fenster und Menüs](../10-windows-and-menus.md)
