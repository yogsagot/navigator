<!-- source: cb0792a55b81 -->
# ContextMenu

Menuya widgetekê ya xwe, li cihê ku bikarhêner nîşanî wê dide vedibe: tikandina rastê, bişkojka Menu an Shift+F10.
Dûrketinek ji orîjînalê: DOS Navigator û Turbo Vision tune bûn. Du parçe: `ContextMenu`, [SubMenu](menu-bar.md#submenu-menuitem-û-menuline)-ek
ku wek zarokê wê widgetê tê ragihandin ku aîdê wê ye, û qet nakeve menuya sereke; û `ContextMenuHost`, ew mixin ku
wê di [PopupMenu](popup-menu.md)-ekê de vedike û fermana hilbijartî ji mêvandar (host) dixebitîne.

![Lîsteyek di paceyekê de bi menuya naverokê ya wê ya vekirî li ser rêzekê](../../en/widgets/shots/context-menu.svg)

## Di nîşankirinê de

[Window](window.md) hewceyî mixin-ê nîne: `local_menu`-ya wê ew menu ye ku vedike. Li wir navê zarokekî `ContextMenu`
bide, an `SubMenu`-ek ku menuya sereke jî nîşan dide, da ku herdu yek lîste bin:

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

[InputLine](input-line.md) *Jê bike*, *Kopî bike*, *Pê ve bike*, *Paqij bike* û *Hemûyan hilbijêre*-ya xwe heye.

## Di Python-ê de

Her widgeta din `ContextMenuHost` tevlî xwe dike û zarokekî `ContextMenu` digire:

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

Fermana hilbijartî ji mêvandar dixebite, ne ji ya ku klavye di destê wê de bû, ji ber vê yekê handler-ên `on_*` û
`commands:`-a mêvandar bersiva wê didin.

## Hook

Mêvandar dikare van ji nû ve binivîse; her yek pêdanasînek heye.

| Metod | Pêşdanasîn | Çi ye |
|---|---|---|
| `context_menu()` | zaroka `ContextMenu` ya xuya ya yekem | Menuya ku niha bê nîşandan, an None ji bo tune. Ji nû ve binivîse da ku yekê li gorî ya di bin nîşankerê mişkê de ava bike. |
| `prepare_context(x, y)` | tiştek nake | Nîşankera mêvandar a xwe dibe cihê tikandinê, berî ku qutî vebe. |
| `context_point()` | di bin caret-ê de, wekî din `(1, 1)` | Klavye qutiyê li ku vedike. |
| `context_focus` | `True` | Gelo vekirina menuyê klavyeyê dide mêvandar. |

Mêvandarê ku wateyeke din dide bişkojka rastê, ji bo tikandinê ji `context_menu()` None vedigerîne.

Kodeke din bi `contribute(HostClass, add)` hêmanan li her mêvandarekî class-ekê zêde dike, ku `add(host, menu)` wan
zêde dike; gava qutî tê girtin ew dîsa tên derxistin, û `withdraw()` beşdariyê paş ve distîne.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Tikandina rastê | Li cihê nîşankerê mişkê amade dike, paşê menuyê li wir vedike |
| Menu, Shift+F10 | Fermana `ShowContextMenu`: wê li `context_point()` vedike |

Di qutiyê de bişkojk yên [PopupMenu](popup-menu.md)-ê ne, û bişkojka rastê jî hildibijêre.

## Binêre jî

- [`ContextMenu` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Pace û menu](../10-windows-and-menus.md)
