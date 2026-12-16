<!-- source: cb0792a55b81 -->
# ContextMenu

Widget baten menu propioa, erabiltzaileak hura seinalatzen duen lekuan irekia: eskuineko klik bat, Menu tekla edo Shift+F10. Jatorrizkotik aldentzea da: DOS Navigator-ek eta Turbo Vision-ek ez zuten halakorik. Bi pieza: `ContextMenu`, dagokion widgetaren haur gisa deklaratutako [SubMenu](menu-bar.md#submenu-menuitem-eta-menuline) bat, inoiz menu-barran sartzen ez dena; eta `ContextMenuHost`, hura [PopupMenu](popup-menu.md) batean ireki eta aukeratutako komandoa ostalaritik exekutatzen duen mixina.

![Zerrenda bat leiho batean, bere testuinguru-menua errenkada baten gainean irekita](../../en/widgets/shots/context-menu.svg)

## Markaketan

[Window](window.md) batek ez du mixinik behar: bere `local_menu` da irekitzen duen menua. Izendatu han `ContextMenu` haur bat, edo barrak ere erakusten duen `SubMenu` bat, biak zerrenda bakarra izan daitezen:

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

[InputLine](input-line.md) batek bere Ebaki, Kopiatu, Itsatsi, Garbitu eta Hautatu dena ditu.

## Pythonen

Beste edozein widgetek `ContextMenuHost` nahasten du eta `ContextMenu` haur bat dauka:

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

Aukeratutako komandoa ostalaritik exekutatzen da, ez teklatua zuen edozerretatik, beraz ostalariaren `on_*` kudeatzaileek eta `commands:` atalak erantzuten diote.

## Amuak

Ostalari batek hauek gainidatz ditzake; bakoitzak lehenetsi bat du.

| Metodoa | Lehenetsia | Zer den |
|---|---|---|
| `context_menu()` | ikusgai dagoen lehen `ContextMenu` haurra | Orain erakutsi beharreko menua, edo None bat ere ez bada. Gainidatzi erakusleak azpian duenaren araberakoa den bat eraikitzeko. |
| `prepare_context(x, y)` | ezer ez | Ostalariaren kurtsore propioa klik batera eraman, koadroa ireki aurretik. |
| `context_point()` | testu-kurtsorearen azpian, bestela `(1, 1)` | Teklatuak koadroa non irekitzen duen. |
| `context_focus` | `True` | Menua irekitzeak ostalariari teklatua ematen dion ala ez. |

Eskuineko botoiari beste esanahi bat ematen dion ostalariak None itzultzen du `context_menu()` metodotik klik baterako.

Beste kode batek klase bateko ostalari guztiei sarrerak gehitzen dizkie `contribute(HostClass, add)` bidez, non `add(host, menu)` funtzioak gehitzen dituen; koadroa ixten denean berriro kentzen dira, eta `withdraw()` metodoak ekarpena atzera hartzen du.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Eskuineko klika | Erakuslearen lekuan prestatu, eta menua han ireki |
| Menu, Shift+F10 | `ShowContextMenu` komandoa: `context_point()` puntuan ireki |

Koadroan, teklak [PopupMenu](popup-menu.md) batenak dira, eta eskuineko botoiak ere aukeratzen du.

## Ikusi hauek ere

- [`ContextMenu` liburutegiaren erreferentzian](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Leihoak eta menuak](../10-windows-and-menus.md)
