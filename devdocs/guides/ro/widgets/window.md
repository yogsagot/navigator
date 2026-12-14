<!-- source: 7ab097e11283 -->
# Window

O fereastră încadrată pe un [Desktop](desktop.md), pe care utilizatorul o poate trage, redimensiona, mări și închide: `TWindow` din Turbo Vision. Ferestrele se suprapun; cea de deasupra este activă și are tastatura.

![O fereastră cu titlul „Bookmarks” care conține o listă](../../en/widgets/shots/window.svg)

## În marcaj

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

Dreptunghiul este stare: o tragere, o redimensionare și o mărire atribuie `x`, `y`, `width` și `height`, așa că dați-le valori inițiale cu `=`, niciodată o legare.

## În Python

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

O fereastră este afișată deschizând-o pe un desktop, care o numerotează, o pune deasupra și îi dă tastatura:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `title` | `""` | Arătat centrat pe marginea de sus. |
| `number` | `0` | Locul său în Win+1 .. Win+9 și în banda ferestrelor; i-l dă desktopul. |
| `closable` | `True` | Dacă pictograma `[■]` este desenată și o închide. |
| `zoomable` | `True` | Dacă pictograma `[↑]` este desenată și un dublu clic pe titlu o mărește. |
| `resizable` | `True` | Dacă colțul din dreapta jos este un mâner. |
| `tileable` | `True` | Dacă *Fereastră > Mozaic* și *Cascadă* o aranjează. |
| `min_width`, `min_height` | `16`, `6` | Cel mai mic format la care o poate aduce o redimensionare. |
| `zoomed` | `False` | Umple tot desktopul; comutat de `toggle_zoom()`, niciodată legat. |
| `first_focus` | `None` | Controlul la care ajunge tastatura ori de câte ori devine activă. |
| `local_menu` | `None` | Meniul pe care îl deschide deasupra ei un clic dreapta sau Shift+F10; vedeți [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Ce arată F1 cât timp este activă. |

O fereastră care are ceva de pierdut întoarce `True` din `must_ask()` și întreabă în `ask_to_close()`; pictograma de închidere, Ctrl+F4, *Închide toate* și ieșirea din aplicație trec prin ele.

## Taste

Tastele desktopului acționează asupra ferestrei active:

| Tastă | Ce face |
|---|---|
| Ctrl+F5 | Dimensionare și mutare: săgețile mută, Shift+săgeți dimensionează, Enter păstrează, Esc anulează |
| Alt+Z | Mărește, sau restaurează |
| F9, Shift+F9 | Fereastra următoare sau anterioară |
| Ctrl+F4 | Închide |
| Alt+0 | Lista ferestrelor ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Fereastra cu acel număr |

O tragere de titlu o mută, o tragere de mâner o redimensionează, un clic pe `[■]` o închide.

## Vedeți și

- [`Window` în referința bibliotecii](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Ferestre și meniuri](../10-windows-and-menus.md)
