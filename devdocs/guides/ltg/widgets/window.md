<!-- source: 7ab097e11283 -->
# Window

Lūgs ar ruomi iz [Desktop](desktop.md), kū lītuotuojs var vylkt, maineit juo lelumu, palelynuot i aiztaiseit: Turbo Vision `TWindow`. Lūgi puorkluojās; viersejais ir aktivs i jam ir tastatura.

![Lūgs ar nūsaukumu „Bookmarks”, kurā ir saroksts](../../en/widgets/shots/window.svg)

## Īzeimēšonā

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

Taisnstyurs ir stuovūklis: vylkšona, leluma maiņa i palelynuošona pīškir `x`, `y`, `width` i `height`, tuodēļ dūdit jim suoku vierteibys ar `=`, nikod ar pīsaisti.

## Python kodā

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

Lūgu paruoda, attaisūt jū iz dorbavērsmys, kura jam dūd numuru, nūlik jū viersā i dūd jam tastaturu:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `title` | `""` | Ruodeits centrā iz viersejuos molys. |
| `number` | `0` | Juo vīta Win+1 .. Win+9 i lūgu jūslā; jū dūd dorbavērsma. |
| `closable` | `True` | Voi ikona `[■]` teik zeimāta i jū aiztaisa. |
| `zoomable` | `True` | Voi ikona `[↑]` teik zeimāta i dubultklikšķs iz nūsaukuma lūgu palelynoj. |
| `resizable` | `True` | Voi lobais apakšejais styurs ir rūkturs. |
| `tileable` | `True` | Voi *Lūgs > Blokus* i *Kaskade* jū izkuortoj. |
| `min_width`, `min_height` | `16`, `6` | Mozuokais lelums, kaidu jam var dūt leluma maiņa. |
| `zoomed` | `False` | Aizpylda vysu dorbavērsmu; puorslādz ar `toggle_zoom()`, nikod napīsaista. |
| `first_focus` | `None` | Vadeikla, iz kuru īt tastatura, kod lūgs palīk aktivs. |
| `local_menu` | `None` | Izvieļne, kuru viers juo attaisa lobuo klikšķs voi Shift+F10; verīs [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Kū F1 ruoda, kamār jis ir aktivs. |

Lūgs, kuram ir kū pazaudēt, nu `must_ask()` atgrīž `True` i vaicoj `ask_to_close()`; caur jim īt aiztaiseišonys ikona, Ctrl+F4, *Aiztaiseit vysus* i izīšona nu programys.

## Tausteni

Dorbavērsmys tausteni dorbojās ar aktivū lūgu:

| Tausteņs | Kū dora |
|---|---|
| Ctrl+F5 | Lelums i vīta: bultys puorvītoj, Shift+bultys maina lelumu, Enter patur, Esc atceļ |
| Alt+Z | Palelynuot, voi atsagrīzt atpakaļ |
| F9, Shift+F9 | Nuokamais voi īprīkšejais lūgs |
| Ctrl+F4 | Aiztaiseit |
| Alt+0 | Lūgu saroksts ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Lūgs ar itū numuru |

Vylkšona aiz nūsaukuma lūgu puorvītoj, vylkšona aiz rūktura maina juo lelumu, klikšķs iz `[■]` jū aiztaisa.

## Verīs ari

- [`Window` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Lūgi i izvieļnis](../10-windows-and-menus.md)
