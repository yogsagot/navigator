<!-- source: 7ab097e11283 -->
# Window

Een omkaderd venster op een [Desktop](desktop.md) dat de gebruiker kan verslepen, van grootte veranderen, zoomen en
sluiten: Turbo Vision's `TWindow`. Vensters overlappen; het bovenste is actief en heeft het toetsenbord.

![Een venster met de titel "Bookmarks" met een lijst erin](../../en/widgets/shots/window.svg)

## In opmaak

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

De rechthoek is toestand: slepen, van grootte veranderen en zoomen wijzen `x`, `y`, `width` en `height` toe, dus geef
ze beginwaarden met `=`, nooit een binding.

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

Een venster wordt getoond door het op een bureaublad te openen, dat het nummert, bovenop legt en het toetsenbord
geeft:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `title` | `""` | Gecentreerd getoond op de bovenrand. |
| `number` | `0` | Zijn plaats in Win+1 .. Win+9 en de vensterstrook; het bureaublad geeft het. |
| `closable` | `True` | Of het pictogram `[■]` getekend wordt en het venster sluit. |
| `zoomable` | `True` | Of het pictogram `[↑]` getekend wordt en een dubbelklik op de titel zoomt. |
| `resizable` | `True` | Of de hoek rechtsonder een greep is. |
| `tileable` | `True` | Of *Venster > Naast elkaar* en *Trapsgewijs* het schikken. |
| `min_width`, `min_height` | `16`, `6` | Het kleinste waartoe het van grootte veranderen het mag maken. |
| `zoomed` | `False` | Vult het hele bureaublad; omgeschakeld door `toggle_zoom()`, nooit gebonden. |
| `first_focus` | `None` | Het besturingselement waar het toetsenbord heen gaat telkens wanneer het actief wordt. |
| `local_menu` | `None` | Het menu dat een rechtsklik of Shift+F10 erboven opent; zie [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Wat F1 toont zolang het actief is. |

Een venster met iets te verliezen geeft `True` terug uit `must_ask()` en vraagt het in `ask_to_close()`; het
sluitpictogram, Ctrl+F4, *Alles sluiten* en afsluiten gaan erdoorheen.

## Toetsen

De toetsen van het bureaublad werken op het actieve venster:

| Toets | Wat het doet |
|---|---|
| Ctrl+F5 | Grootte en positie: pijltoetsen verplaatsen, Shift+pijltoetsen veranderen de grootte, Enter behoudt, Esc maakt ongedaan |
| Alt+Z | Zoomen, of terug |
| F9, Shift+F9 | Het volgende of vorige venster |
| Ctrl+F4 | Sluiten |
| Alt+0 | De vensterlijst ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Het venster met dat nummer |

Slepen aan de titel verplaatst het, slepen aan de greep verandert de grootte, een klik op `[■]` sluit het.

## Zie ook

- [`Window` in de bibliotheekreferentie](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Vensters en menu's](../10-windows-and-menus.md)
