<!-- source: 7ab097e11283 -->
# Window

Et vindue med ramme på et [Desktop](desktop.md), som brugeren kan trække, ændre størrelse på, zoome og lukke: Turbo
Visions `TWindow`. Vinduer overlapper hinanden; det øverste er aktivt og har tastaturet.

![Et vindue med titlen "Bookmarks", der indeholder en liste](../../en/widgets/shots/window.svg)

## I markup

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

Rektanglet er tilstand: et træk, en størrelsesændring og en zoom tildeler `x`, `y`, `width` og `height`, så giv dem
startværdier med `=`, aldrig en binding.

## I Python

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

Et vindue vises ved at åbne det på et skrivebord, som nummererer det, lægger det øverst og giver det tastaturet:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `title` | `""` | Vises centreret på den øverste kant. |
| `number` | `0` | Dets plads i Win+1 .. Win+9 og i vindueslisten; skrivebordet giver det. |
| `closable` | `True` | Om ikonet `[■]` tegnes og lukker det. |
| `zoomable` | `True` | Om ikonet `[↑]` tegnes, og et dobbeltklik på titlen zoomer. |
| `resizable` | `True` | Om det nederste højre hjørne er et greb. |
| `tileable` | `True` | Om *Vindue > Side om side* og *Overlappende* arrangerer det. |
| `min_width`, `min_height` | `16`, `6` | Det mindste, en størrelsesændring kan gøre det. |
| `zoomed` | `False` | Fylder hele skrivebordet; skiftes af `toggle_zoom()`, aldrig bundet. |
| `first_focus` | `None` | Det kontrolelement, tastaturet går til, hver gang det bliver aktivt. |
| `local_menu` | `None` | Den menu, et højreklik eller Shift+F10 åbner over det; se [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Hvad F1 viser, mens det er aktivt. |

Et vindue med noget at miste returnerer `True` fra `must_ask()` og spørger i `ask_to_close()`; lukkeikonet,
Ctrl+F4, *Luk alle* og afslutning går gennem dem.

## Taster

Skrivebordets taster virker på det aktive vindue:

| Tast | Hvad den gør |
|---|---|
| Ctrl+F5 | Størrelse og flytning: pilene flytter, Shift+pile ændrer størrelse, Enter beholder, Esc fortryder |
| Alt+Z | Zoom, eller gå tilbage |
| F9, Shift+F9 | Det næste eller forrige vindue |
| Ctrl+F4 | Luk |
| Alt+0 | Listen over vinduer ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Vinduet med det nummer |

Et træk i titlen flytter det, et træk i grebet ændrer størrelsen, et klik på `[■]` lukker det.

## Se også

- [`Window` i biblioteksreferencen](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Vinduer og menuer](../10-windows-and-menus.md)
