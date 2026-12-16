<!-- source: 7ab097e11283 -->
# Window

[Desktop](desktop.md) bateko leiho markoduna, erabiltzaileak arrastatu, tamainaz aldatu, handitu eta itxi dezakeena: Turbo Vision-en `TWindow`. Leihoak gainjarri egiten dira; goikoa da aktiboa eta hark du teklatua.

![«Bookmarks» izenburuko leiho bat, zerrenda bat duena](../../en/widgets/shots/window.svg)

## Markaketan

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

Laukizuzena egoera da: arrastatze batek, tamaina-aldaketa batek eta handitze batek `x`, `y`, `width` eta `height` esleitzen dituzte, beraz eman hasierako balioak `=` bidez, inoiz ez lotura batez.

## Pythonen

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

Leiho bat mahaigain batean irekiz erakusten da; mahaigainak zenbaki bat ematen dio, gainean jartzen du eta teklatua ematen dio:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `title` | `""` | Goiko ertzean erdiratuta erakusten da. |
| `number` | `0` | Haren lekua Win+1 .. Win+9 tekletan eta leiho-barran; mahaigainak ematen dio. |
| `closable` | `True` | `[■]` ikonoa margotzen den eta hura ixten duen ala ez. |
| `zoomable` | `True` | `[↑]` ikonoa margotzen den eta izenburuaren gaineko klik bikoitzak handitzen duen ala ez. |
| `resizable` | `True` | Beheko eskuineko izkina heldulekua den ala ez. |
| `tileable` | `True` | *Leihoa > Lauza* eta *Kaskada* komandoek antolatzen duten ala ez. |
| `min_width`, `min_height` | `16`, `6` | Tamaina-aldaketa batek egin dezakeen txikiena. |
| `zoomed` | `False` | Mahaigain osoa betetzen duen; `toggle_zoom()` metodoak txandakatzen du, inoiz ez da lotzen. |
| `first_focus` | `None` | Aktibo bihurtzen den bakoitzean teklatua joaten den kontrola. |
| `local_menu` | `None` | Eskuineko klik batek edo Shift+F10-ek haren gainean irekitzen duen menua; ikusi [ContextMenu](context-menu.md). |
| `help_topic` | `""` | F1-ek zer erakusten duen aktibo dagoen bitartean. |

Galtzeko zerbait duen leihoak `True` itzultzen du `must_ask()` metodotik eta `ask_to_close()` metodoan galdetzen du; ixteko ikonoa, Ctrl+F4, *Itxi guztiak* eta irtetea haien bidez igarotzen dira.

## Teklak

Mahaigainaren teklek leiho aktiboan eragiten dute:

| Tekla | Zer egiten duen |
|---|---|
| Ctrl+F5 | Tamaina eta lekua: geziek mugitzen dute, Shift+geziek tamaina aldatzen dute, Enter-ek gordetzen du, Esc-ek desegiten du |
| Alt+Z | Handitu, edo itzuli |
| F9, Shift+F9 | Hurrengo edo aurreko leihoa |
| Ctrl+F4 | Itxi |
| Alt+0 | Leiho-zerrenda ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Zenbaki horretako leihoa |

Izenburuaren gaineko arrastatze batek mugitzen du, heldulekuaren gaineko arrastatze batek tamainaz aldatzen du, `[■]` gaineko klik batek ixten du.

## Ikusi hauek ere

- [`Window` liburutegiaren erreferentzian](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Leihoak eta menuak](../10-windows-and-menus.md)
