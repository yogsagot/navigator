<!-- source: cb0792a55b81 -->
# ContextMenu

Vidina oma menüü, mis avaneb seal, kuhu kasutaja sellel osutab: paremklõpsuga, klahviga Menu või Shift+F10.
Kõrvalekalle: DOS Navigatoril ja Turbo Visionil seda polnud. Kaks osa: `ContextMenu`,
[SubMenu](menu-bar.md#submenu-menuitem-ja-menuline), mis deklareeritakse selle vidina lapsena, kellele see kuulub, ja
mis ei liitu kunagi menüüribaga; ning `ContextMenuHost`, mixin, mis avab selle [PopupMenu](popup-menu.md)-s ja
käivitab valitud käsu hostist (peremeesvidinast).

![Loend aknas, selle kontekstimenüü avatud ühe rea kohal](../../en/widgets/shots/context-menu.svg)

## Märgistuses

[Window](window.md) ei vaja mixinit: selle `local_menu` on menüü, mille see avab. Nimetage seal `ContextMenu` laps
või `SubMenu`, mida näitab ka menüüriba, nii et need kaks on üks loend:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

[InputLine](input-line.md)-il on omad *Lõika*, *Kopeeri*, *Kleebi*, *Tühjenda* ja *Vali kõik*.

## Pythonis

Iga teine vidin segab sisse `ContextMenuHost`-i ja hoiab last `ContextMenu`:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

Valitud käsk käivitub hostist, mitte sellest, kellel klaviatuur parasjagu oli, nii et sellele vastavad hosti
`on_*`-käsitlejad ja `commands:`.

## Konksud

Host võib need üle kirjutada; igaühel on vaikimisi käitumine.

| Meetod | Vaikimisi | Mis see on |
|---|---|---|
| `context_menu()` | esimene nähtav `ContextMenu` laps | Menüü, mida praegu näidata, või None, kui menüüd pole. Kirjutage üle, et ehitada menüü, mis sõltub sellest, mis on kursori all. |
| `prepare_context(x, y)` | mitte midagi | Viib hosti enda kursori klõpsu kohale, enne kui kast avaneb. |
| `context_point()` | tekstikursori all, muidu `(1, 1)` | Kus klaviatuur kasti avab. |
| `context_focus` | `True` | Kas menüü avamine annab hostile klaviatuuri. |

Host, mis annab paremale nupule teise tähenduse, tagastab klõpsu korral meetodist `context_menu()` None.

Muu kood lisab kirjeid klassi igale hostile funktsiooniga `contribute(HostClass, add)`, kus `add(host, menu)` need
lisab; kasti sulgemisel võetakse need jälle välja, ja `withdraw()` võtab panuse tagasi.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Paremklõps | Valmistab ette kursori kohal, siis avab menüü seal |
| Menu, Shift+F10 | Käsk `ShowContextMenu`: avab menüü kohas `context_point()` |

Kastis on klahvid [PopupMenu](popup-menu.md) omad, ja ka parem nupp valib.

## Vaata ka

- [`ContextMenu` teegi teatmikus](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Aknad ja menüüd](../10-windows-and-menus.md)
