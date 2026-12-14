<!-- source: cb0792a55b81 -->
# ContextMenu

ვიჯეტის საკუთარი მენიუ, რომელიც იქ იხსნება, სადაც მომხმარებელი მას მიუთითებს: მარჯვენა ღილაკით დაწკაპუნებით, ღილაკით Menu ან Shift+F10. ეს ორიგინალისგან გადახვევაა: DOS Navigator-სა და Turbo Vision-ს ასეთი რამ არ ჰქონდათ. ორი ნაწილი: `ContextMenu`, [SubMenu](menu-bar.md#submenu-menuitem-და-menuline), რომელიც იმ ვიჯეტის შვილადაა გამოცხადებული, რომელსაც ეკუთვნის, და მენიუს ზოლს არასოდეს უერთდება; და `ContextMenuHost`, მიქსინი (mixin), რომელიც მას [PopupMenu](popup-menu.md)-ში ხსნის და არჩეულ ბრძანებას მასპინძლიდან უშვებს.

![სია ფანჯარაში, რომლის კონტექსტური მენიუ ერთ-ერთი სტრიქონის თავზეა გახსნილი](../../en/widgets/shots/context-menu.svg)

## მარკირებაში

[Window](window.md)-ს მიქსინი არ სჭირდება: მისი `local_menu` არის მენიუ, რომელსაც ის ხსნის. დაასახელეთ იქ `ContextMenu` შვილი, ან `SubMenu`, რომელსაც მენიუს ზოლიც აჩვენებს, რათა ორივე ერთი სია იყოს:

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

[InputLine](input-line.md)-ს საკუთარი პუნქტები აქვს: *ამოჭრა*, *ასლი*, *ჩასმა*, *გასუფთავება* და *ყველას მონიშვნა*.

## Python-ში

ნებისმიერი სხვა ვიჯეტი `ContextMenuHost`-ს მიქსინად იღებს და `ContextMenu` შვილს ფლობს:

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

არჩეული ბრძანება მასპინძლიდან ეშვება და არა იქიდან, სადაც კლავიატურა იყო, ასე რომ, მას მასპინძლის `on_*` დამმუშავებლები და `commands:` პასუხობენ.

## ჰუკები

მასპინძელს შეუძლია მათი გადაფარვა; თითოეულს ნაგულისხმევი აქვს.

| მეთოდი | ნაგულისხმევი | რა არის |
|---|---|---|
| `context_menu()` | პირველი ხილული `ContextMenu` შვილი | ახლა საჩვენებელი მენიუ, ან None, თუ არცერთი. გადაფარეთ, რათა ააგოთ მენიუ, რომელიც მაჩვენებლის ქვეშ მყოფზეა დამოკიდებული. |
| `prepare_context(x, y)` | არაფერი | მასპინძლის საკუთარი კურსორის დაწკაპუნების ადგილზე გადატანა, ყუთის გახსნამდე. |
| `context_point()` | ტექსტის კურსორის ქვეშ, თორემ `(1, 1)` | სად ხსნის ყუთს კლავიატურა. |
| `context_focus` | `True` | აძლევს თუ არა მენიუს გახსნა მასპინძელს კლავიატურას. |

მასპინძელი, რომელიც მარჯვენა ღილაკს სხვა მნიშვნელობას ანიჭებს, დაწკაპუნებისას `context_menu()`-დან None-ს აბრუნებს.

სხვა კოდი პუნქტებს კლასის ყველა მასპინძელს `contribute(HostClass, add)`-ით უმატებს, სადაც `add(host, menu)` მათ ამატებს; ყუთის დახურვისას ისინი ისევ ამოიღება, ხოლო `withdraw()` შენატანს უკან იღებს.

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| მარჯვენა ღილაკით დაწკაპუნება | მაჩვენებელთან მომზადება, შემდეგ მენიუს იქვე გახსნა |
| Menu, Shift+F10 | ბრძანება `ShowContextMenu`: მენიუს გახსნა `context_point()`-ზე |

ყუთში ღილაკები [PopupMenu](popup-menu.md)-ისაა, და მაუსის მარჯვენა ღილაკიც ირჩევს.

## იხილეთ აგრეთვე

- [`ContextMenu` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [ფანჯრები და მენიუები](../10-windows-and-menus.md)
