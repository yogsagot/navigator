<!-- source: cb0792a55b81 -->
# ContextMenu

Виджетийн өөрийн цэс, хэрэглэгч түүн рүү заасан газарт нээгддэг: хулганы баруун товчоор дарах, Menu товч эсвэл
Shift+F10. Энэ нь эх хувилбараас зөрсөн зүйл: DOS Navigator ба Turbo Vision-д ийм зүйл байгаагүй. Хоёр хэсэгтэй:
`ContextMenu` нь харьяалагдах виджетийнхээ хүүхэд болгон зарласан [SubMenu](menu-bar.md#submenu-menuitem-ба-menuline)
бөгөөд цэсийн мөрөнд хэзээ ч нэгддэггүй; `ContextMenuHost` нь түүнийг [PopupMenu](popup-menu.md)-д нээж, сонгосон
тушаалыг эзэн виджетээс ажиллуулдаг миксин.

![Цонх доторх жагсаалт, мөрийн дээр контекст цэс нь нээгдсэн](../../en/widgets/shots/context-menu.svg)

## Тэмдэглэгээнд

[Window](window.md)-д миксин хэрэггүй: түүний `local_menu` бол түүний нээдэг цэс. Тэнд `ContextMenu` хүүхэд, эсвэл
цэсийн мөр бас харуулдаг `SubMenu`-г нэрлэвэл хоёулаа нэг жагсаалт болно:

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

[InputLine](input-line.md) нь *Тайрах*, *Хуулах*, *Буулгах*, *Цэвэрлэх* ба *Бүгдийг сонгох* гэсэн өөрийн зүйлстэй.

## Python-д

Бусад виджет `ContextMenuHost`-ыг холимогоор нэмж, `ContextMenu` хүүхэдтэй болно:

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

Сонгосон тушаал гарыг барьж байсан виджетээс биш, эзэн виджетээс ажилладаг тул түүнд эзэн виджетийн `on_*`
боловсруулагчид ба `commands:` хариулна.

## Хукууд

Эзэн виджет эдгээрийг дахин тодорхойлж болно; тус бүр анхдагч утгатай.

| Метод | Анхдагч утга | Юу вэ |
|---|---|---|
| `context_menu()` | харагдаж буй эхний `ContextMenu` хүүхэд | Одоо харуулах цэс, эсвэл байхгүй бол None. Хулганы заагчийн доор юу байгаагаас хамаарах цэс бүтээхийн тулд дахин тодорхойл. |
| `prepare_context(x, y)` | юу ч үгүй | Хайрцаг нээгдэхээс өмнө эзэн виджетийн өөрийн заагчийг дарсан газар руу шилжүүлэх. |
| `context_point()` | курсорын доор, эс бөгөөс `(1, 1)` | Гараас нээхэд хайрцаг хаана нээгдэх. |
| `context_focus` | `True` | Цэсийг нээхэд эзэн виджет гарыг авах эсэх. |

Баруун товчид өөр утга өгдөг эзэн виджет хулганаар дарахад `context_menu()`-гаас None буцаана.

Бусад код тухайн классын бүх эзэн виджетэд `contribute(HostClass, add)`-аар зүйл нэмнэ; энд `add(host, menu)` тэдгээрийг
нэмдэг. Хайрцаг хаагдахад тэдгээр буцаж хасагдах ба `withdraw()` нэмэрийг бүхэлд нь буцааж авна.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Баруун товчоор дарах | Хулганы заагчийн байрлалд бэлтгэж, дараа нь цэсийг тэнд нээнэ |
| Menu, Shift+F10 | `ShowContextMenu` тушаал: цэсийг `context_point()`-д нээнэ |

Хайрцаг дотор товчнууд нь [PopupMenu](popup-menu.md)-ийнх бөгөөд баруун товч бас сонгоно.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `ContextMenu`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Цонх ба цэс](../10-windows-and-menus.md)
