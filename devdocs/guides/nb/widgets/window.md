<!-- source: 7ab097e11283 -->
# Window

Et vindu med ramme på et [Desktop](desktop.md) som brukeren kan dra, endre størrelse på, zoome og lukke: Turbo Visions `TWindow`. Vinduer overlapper; det øverste er aktivt og har tastaturet.

![Et vindu med tittelen «Bookmarks» som inneholder en liste](../../en/widgets/shots/window.svg)

## I markering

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

Rektangelet er tilstand: en dra-operasjon, en størrelsesendring og en zoom tilordner `x`, `y`, `width` og `height`, så gi dem startverdier med `=`, aldri en binding.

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

Et vindu vises ved å åpne det på et skrivebord, som nummererer det, legger det øverst og gir det tastaturet:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `title` | `""` | Vises sentrert på øvre kant. |
| `number` | `0` | Plassen dets i Win+1 .. Win+9 og vindusstripen; skrivebordet gir det. |
| `closable` | `True` | Om `[■]`-ikonet tegnes og lukker det. |
| `zoomable` | `True` | Om `[↑]`-ikonet tegnes og et dobbeltklikk på tittelen zoomer. |
| `resizable` | `True` | Om nedre høyre hjørne er et grep for størrelsesendring. |
| `tileable` | `True` | Om *Vindu > Side ved side* og *Overlappende* ordner det. |
| `min_width`, `min_height` | `16`, `6` | Det minste en størrelsesendring kan gjøre det. |
| `zoomed` | `False` | Fyller hele skrivebordet; slås av og på med `toggle_zoom()`, aldri bundet. |
| `first_focus` | `None` | Kontrollen tastaturet går til hver gang det blir aktivt. |
| `local_menu` | `None` | Menyen et høyreklikk eller Shift+F10 åpner over det; se [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Det F1 viser mens det er aktivt. |

Et vindu med noe å miste returnerer `True` fra `must_ask()` og spør i `ask_to_close()`; lukkeikonet, Ctrl+F4, *Lukk alle* og avslutning går gjennom dem.

## Taster

Skrivebordets taster virker på det aktive vinduet:

| Tast | Hva den gjør |
|---|---|
| Ctrl+F5 | Størrelse og flytting: piltastene flytter, Shift+piltaster endrer størrelsen, Enter beholder, Esc angrer |
| Alt+Z | Zoomer, eller går tilbake |
| F9, Shift+F9 | Neste eller forrige vindu |
| Ctrl+F4 | Lukker |
| Alt+0 | Vinduslisten ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Vinduet med det nummeret |

Å dra i tittelen flytter det, å dra i grepet endrer størrelsen, et klikk på `[■]` lukker det.

## Se også

- [`Window` i bibliotekreferansen](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Vinduer og menyer](../10-windows-and-menus.md)
