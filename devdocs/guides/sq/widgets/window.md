<!-- source: 7ab097e11283 -->
# Window

Një dritare me kornizë mbi një [Desktop](desktop.md), që përdoruesi mund ta tërheqë, t'i ndryshojë madhësinë, ta zmadhojë dhe ta mbyllë: `TWindow` i Turbo Vision. Dritaret mbivendosen; ajo në krye është aktive dhe ka tastierën.

![Një dritare me titull "Bookmarks" që mban një listë](../../en/widgets/shots/window.svg)

## Në shënjim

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

Drejtkëndëshi është gjendje: tërheqja, ndryshimi i madhësisë dhe zmadhimi caktojnë `x`, `y`, `width` dhe `height`, prandaj jepuni vlera fillestare me `=`, kurrë me lidhje.

## Në Python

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

Një dritare tregohet duke e hapur në një desktop, i cili e numëron, e vendos në krye dhe i jep tastierën:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `title` | `""` | Tregohet në qendër të skajit të sipërm. |
| `number` | `0` | Vendi i saj në Win+1 .. Win+9 dhe në shiritin e dritareve; ia jep desktopi. |
| `closable` | `True` | Nëse vizatohet ikona `[■]` dhe e mbyll atë. |
| `zoomable` | `True` | Nëse vizatohet ikona `[↑]` dhe një klikim i dyfishtë mbi titull e zmadhon. |
| `resizable` | `True` | Nëse këndi i poshtëm djathtas është një dorezë. |
| `tileable` | `True` | Nëse *Dritarja > Pllaka* dhe *Kaskadë* e rregullojnë. |
| `min_width`, `min_height` | `16`, `6` | Më e vogla që mund ta bëjë një ndryshim madhësie. |
| `zoomed` | `False` | Mbush gjithë desktopin; ndërrohet me `toggle_zoom()`, nuk lidhet kurrë. |
| `first_focus` | `None` | Kontrolli ku shkon tastiera sa herë që ajo bëhet aktive. |
| `local_menu` | `None` | Menyja që hap mbi të një klikim i djathtë ose Shift+F10; shihni [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Çfarë tregon F1 ndërsa ajo është aktive. |

Një dritare që ka diçka për të humbur kthen `True` nga `must_ask()` dhe pyet në `ask_to_close()`; ikona e mbylljes, Ctrl+F4, *Mbyll të gjitha* dhe dalja kalojnë përmes tyre.

## Tastet

Tastet e desktopit veprojnë mbi dritaren aktive:

| Tasti | Çfarë bën |
|---|---|
| Ctrl+F5 | Madhësia dhe zhvendosja: shigjetat zhvendosin, Shift+shigjetat ndryshojnë madhësinë, Enter e ruan, Esc e zhbën |
| Alt+Z | Zmadhon, ose kthehet mbrapsht |
| F9, Shift+F9 | Dritarja e radhës ose e mëparshme |
| Ctrl+F4 | Mbyll |
| Alt+0 | Lista e dritareve ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Dritarja me atë numër |

Tërheqja e titullit e zhvendos, tërheqja e dorezës i ndryshon madhësinë, një klikim mbi `[■]` e mbyll.

## Shihni edhe

- [`Window` në referencën e bibliotekës](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Dritaret dhe menytë](../10-windows-and-menus.md)
