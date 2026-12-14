<!-- source: 7ab097e11283 -->
# Window

Ett fönster med ram på ett [Desktop](desktop.md) som användaren kan dra, ändra storlek på, zooma och stänga: Turbo
Visions `TWindow`. Fönster överlappar varandra; det översta är aktivt och har tangentbordet.

![Ett fönster med titeln ”Bookmarks” som innehåller en lista](../../en/widgets/shots/window.svg)

## I märkspråket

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

Rektangeln är tillstånd: att dra, ändra storlek och zooma tilldelar `x`, `y`, `width` och `height`, så ge dem
startvärden med `=`, aldrig en bindning.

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

Ett fönster visas genom att det öppnas på ett skrivbord, som numrerar det, lägger det överst och ger det tangentbordet:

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

| Egenskap | Standard | Vad det är |
|---|---|---|
| `title` | `""` | Visas centrerad på överkanten. |
| `number` | `0` | Dess plats i Win+1 .. Win+9 och på fönsterlisten; skrivbordet ger det. |
| `closable` | `True` | Om ikonen `[■]` ritas och stänger det. |
| `zoomable` | `True` | Om ikonen `[↑]` ritas och ett dubbelklick på titeln zoomar. |
| `resizable` | `True` | Om det nedre högra hörnet är ett grepp. |
| `tileable` | `True` | Om *Fönster > Sida vid sida* och *Överlappande* ordnar det. |
| `min_width`, `min_height` | `16`, `6` | Det minsta som en storleksändring får göra det. |
| `zoomed` | `False` | Fyller hela skrivbordet; växlas med `toggle_zoom()`, binds aldrig. |
| `first_focus` | `None` | Kontrollen som tangentbordet går till varje gång det blir aktivt. |
| `local_menu` | `None` | Menyn som ett högerklick eller Shift+F10 öppnar över det; se [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Det som F1 visar medan det är aktivt. |

Ett fönster med något att förlora svarar `True` från `must_ask()` och frågar i `ask_to_close()`; stängningsikonen,
Ctrl+F4, *Stäng alla* och att avsluta går genom dem.

## Tangenter

Skrivbordets tangenter verkar på det aktiva fönstret:

| Tangent | Vad den gör |
|---|---|
| Ctrl+F5 | Storlek och flytt: pilar flyttar, Shift+pilar ändrar storlek, Enter behåller, Esc ångrar |
| Alt+Z | Zooma, eller återställ storleken |
| F9, Shift+F9 | Nästa eller föregående fönster |
| Ctrl+F4 | Stäng |
| Alt+0 | Fönsterlistan ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Fönstret med det numret |

Att dra i titeln flyttar det, att dra i greppet ändrar storleken, ett klick på `[■]` stänger det.

## Se även

- [`Window` i biblioteksreferensen](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Fönster och menyer](../10-windows-and-menus.md)
