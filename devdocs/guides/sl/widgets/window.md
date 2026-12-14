<!-- source: 7ab097e11283 -->
# Window

Okno z okvirjem na [Desktop](desktop.md), ki ga uporabnik lahko vleče, mu spreminja velikost, ga poveča in zapre:
`TWindow` iz Turbo Visiona. Okna se prekrivajo; zgornje je aktivno in ima tipkovnico.

![Okno z naslovom „Bookmarks“, ki vsebuje seznam](../../en/widgets/shots/window.svg)

## V oznakah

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

Pravokotnik je stanje: vlečenje, spreminjanje velikosti in povečava prirejajo `x`, `y`, `width` in `height`, zato
jim dajte začetne vrednosti z `=`, nikoli z vezavo.

## V Pythonu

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

Okno se prikaže tako, da ga odprete na namizju, ki ga oštevilči, postavi na vrh in mu da tipkovnico:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `title` | `""` | Prikazan na sredini zgornjega roba. |
| `number` | `0` | Njegovo mesto v Win+1 .. Win+9 in v vrstici oken; dodeli ga namizje. |
| `closable` | `True` | Ali je narisana ikona `[■]` in ali ga zapre. |
| `zoomable` | `True` | Ali je narisana ikona `[↑]` in ali dvoklik na naslov poveča okno. |
| `resizable` | `True` | Ali je spodnji desni kot ročaj za spreminjanje velikosti. |
| `tileable` | `True` | Ali ga razporedita *Okno > Tlakuj* in *Kaskadno*. |
| `min_width`, `min_height` | `16`, `6` | Najmanjša velikost, na katero ga sme zmanjšati spreminjanje velikosti. |
| `zoomed` | `False` | Zapolnjuje celotno namizje; preklaplja ga `toggle_zoom()`, nikoli ni vezano. |
| `first_focus` | `None` | Kontrolnik, ki dobi tipkovnico vsakič, ko okno postane aktivno. |
| `local_menu` | `None` | Meni, ki ga nad njim odpre desni klik ali Shift+F10; glejte [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Kaj kaže F1, dokler je okno aktivno. |

Okno, ki ima kaj izgubiti, iz `must_ask()` vrne `True` in vpraša v `ask_to_close()`; ikona za zapiranje, Ctrl+F4,
*Zapri vse* in izhod gredo skozi njiju.

## Tipke

Tipke namizja delujejo na aktivno okno:

| Tipka | Kaj naredi |
|---|---|
| Ctrl+F5 | Velikost in premik: puščice premikajo, Shift+puščice spreminjajo velikost, Enter obdrži, Esc razveljavi |
| Alt+Z | Poveča ali vrne velikost |
| F9, Shift+F9 | Naslednje ali prejšnje okno |
| Ctrl+F4 | Zapre |
| Alt+0 | Seznam oken ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Okno s to številko |

Vlečenje naslova ga premakne, vlečenje ročaja mu spremeni velikost, klik na `[■]` ga zapre.

## Glejte tudi

- [`Window` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Okna in meniji](../10-windows-and-menus.md)
