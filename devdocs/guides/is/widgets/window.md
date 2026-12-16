<!-- source: 7ab097e11283 -->
# Window

Innrammaður gluggi á [Desktop](desktop.md) sem notandinn getur dregið, breytt stærð á, stækkað og lokað: `TWindow`
úr Turbo Vision. Gluggar skarast; sá efsti er virkur og hefur lyklaborðið.

![Gluggi með titilinn „Bookmarks“ sem geymir lista](../../en/widgets/shots/window.svg)

## Í ívafi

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

Rétthyrningurinn er ástand: dráttur, stærðarbreyting og stækkun gefa `x`, `y`, `width` og `height` gildi, svo gefðu
þeim upphafsgildi með `=`, aldrei bindingu.

## Í Python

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

Gluggi er sýndur með því að opna hann á skjáborði, sem gefur honum númer, setur hann efst og gefur honum
lyklaborðið:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `title` | `""` | Sýndur miðjaður á efri brúninni. |
| `number` | `0` | Sæti hans í Win+1 .. Win+9 og á gluggastikunni; skjáborðið gefur það. |
| `closable` | `True` | Hvort táknið `[■]` er teiknað og lokar honum. |
| `zoomable` | `True` | Hvort táknið `[↑]` er teiknað og tvísmellur á titilinn stækkar gluggann. |
| `resizable` | `True` | Hvort neðra hægra hornið er grip. |
| `tileable` | `True` | Hvort *Gluggi > Flísa* og *Stalla* raða honum. |
| `min_width`, `min_height` | `16`, `6` | Það minnsta sem stærðarbreyting má gera hann. |
| `zoomed` | `False` | Fyllir allt skjáborðið; víxlað með `toggle_zoom()`, aldrei bundið. |
| `first_focus` | `None` | Stýringin sem lyklaborðið fer í í hvert sinn sem hann verður virkur. |
| `local_menu` | `None` | Valmyndin sem hægrismellur eða Shift+F10 opnar yfir honum; sjá [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Það sem F1 sýnir meðan hann er virkur. |

Gluggi sem hefur einhverju að tapa skilar `True` úr `must_ask()` og spyr í `ask_to_close()`; lokunartáknið, Ctrl+F4,
*Loka öllum* og það að hætta fara í gegnum þær.

## Lyklar

Lyklar skjáborðsins virka á virka gluggann:

| Lykill | Hvað hann gerir |
|---|---|
| Ctrl+F5 | Stærð og staðsetning: örvar færa, Shift+örvar breyta stærð, Enter heldur, Esc afturkallar |
| Alt+Z | Stækkar, eða fer til baka |
| F9, Shift+F9 | Næsti eða fyrri gluggi |
| Ctrl+F4 | Lokar |
| Alt+0 | Gluggalistinn ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Glugginn með því númeri |

Dráttur á titlinum færir hann, dráttur á gripinu breytir stærð hans, smellur á `[■]` lokar honum.

## Sjá einnig

- [`Window` í uppflettiriti forritasafns](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Gluggar og valmyndir](../10-windows-and-menus.md)
