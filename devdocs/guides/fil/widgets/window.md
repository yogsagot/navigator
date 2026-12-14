<!-- source: 7ab097e11283 -->
# Window

Isang window na may frame sa isang [Desktop](desktop.md) na maaaring i-drag, baguhin ang laki, i-zoom at isara ng user: ang `TWindow` ng Turbo Vision. Nagpapatong-patong ang mga window; ang nasa itaas ang aktibo at may hawak ng keyboard.

![Isang window na may pamagat na "Bookmarks" na naglalaman ng isang listahan](../../en/widgets/shots/window.svg)

## Sa markup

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

Ang parihaba ay state: ang pag-drag, pagbabago ng laki at pag-zoom ay nag-a-assign sa `x`, `y`, `width` at `height`, kaya bigyan sila ng simulang value gamit ang `=`, hindi kailanman ng binding.

## Sa Python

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

Ipinapakita ang window sa pamamagitan ng pagbubukas nito sa isang desktop, na nagbibigay dito ng numero, naglalagay dito sa itaas at nagbibigay dito ng keyboard:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `title` | `""` | Ipinapakita sa gitna ng itaas na gilid. |
| `number` | `0` | Ang lugar nito sa Win+1 .. Win+9 at sa window strip; ang desktop ang nagbibigay nito. |
| `closable` | `True` | Kung ipinipinta ang icon na `[■]` at isinasara nito ang window. |
| `zoomable` | `True` | Kung ipinipinta ang icon na `[↑]` at nag-zo-zoom ang pag-double-click sa pamagat. |
| `resizable` | `True` | Kung isang hawakan (grip) ang sulok sa kanang ibaba. |
| `tileable` | `True` | Kung inaayos ito ng *Window > I-tile* at *I-cascade*. |
| `min_width`, `min_height` | `16`, `6` | Ang pinakamaliit na maaaring gawin dito ng pagbabago ng laki. |
| `zoomed` | `False` | Pinupuno ang buong desktop; tino-toggle ng `toggle_zoom()`, hindi kailanman naka-bind. |
| `first_focus` | `None` | Ang control na pinupuntahan ng keyboard tuwing nagiging aktibo ito. |
| `local_menu` | `None` | Ang menu na binubuksan ng right-click o Shift+F10 sa ibabaw nito; tingnan ang [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Ang ipinapakita ng F1 habang aktibo ito. |

Ang window na may mawawala ay sumasagot ng `True` mula sa `must_ask()` at nagtatanong sa `ask_to_close()`; dumadaan sa mga ito ang icon ng pagsasara, Ctrl+F4, *Isara lahat* at ang pag-quit.

## Mga key

Kumikilos ang mga key ng desktop sa aktibong window:

| Key | Ginagawa nito |
|---|---|
| Ctrl+F5 | Laki at paglipat: gumagalaw ang mga arrow, binabago ng Shift+arrow ang laki, pinananatili ng Enter, binabawi ng Esc |
| Alt+Z | I-zoom, o bumalik |
| F9, Shift+F9 | Ang susunod o naunang window |
| Ctrl+F4 | Isara |
| Alt+0 | Ang listahan ng mga window ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Ang window na may numerong iyon |

Inililipat ito ng pag-drag sa pamagat, binabago ang laki nito ng pag-drag sa hawakan, isinasara ito ng click sa `[■]`.

## Tingnan din

- [`Window` sa sanggunian ng library](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Mga window at menu](../10-windows-and-menus.md)
