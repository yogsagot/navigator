<!-- source: ca34f140d756 -->
# MenuBar

Дэлгэцийн дээд хэсгийн дагуух цэсүүдийн мөр: Turbo Vision-ийн `TMenuBar`. F10 эсвэл Alt+үсэг нь цэсийг доош нээнэ.
Түүний цэсүүд нь [SubMenu](#submenu-menuitem-ба-menuline)-ууд; тус бүр зүйлс, тусгаарлагч ба цааших дэд цэсүүдийг
агуулна.

![File цэсээ доош нээсэн цэсний мөр](../../en/widgets/shots/menu-bar.svg)

## Тэмдэглэгээнд

Цэсүүдийг мод хэлбэрээр бичнэ. Мөрийн доторх хэлбэр нь бичлэг бүрийг нэг мөрөнд байлгана:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Дэд цэс бүрт `id` өгнө үү: Python түүгээр нь олдог (`main_menu.window`).
File-ын зүйлс одоогоор тушаал нэрлээгүй тул саарал харагдана: доорх Python-ы жишээн дээрх шиг, тус бүрд програмынхаа
боловсруулдаг тушаалын `command=`-ийг өгнө үү.

## Python-д

`MenuBar` ба `SubMenu` нь цэс бүтээх, өөрчлөх ижил методуудыг хуваалцана. Зангуу (`before=`, `after=`) нь бичлэг,
түүний тильда тэмдэггүй англи бичвэр эсвэл тушаал байна.

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

Програмын аль нэг зүйл түүний тушаалыг ажиллуулж чадаж байгаа үед зүйл идэвхтэй: `commands:` блок, эсвэл фокустай
виджет буюу түүний эцгүүдийн аль нэгэн дээрх `on_<command>` боловсруулагч.

Програм ажиллаж байх үед бичлэгүүдийг өөрчилж болно:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem ба MenuLine

| Виджет | Юу вэ | Түүний мөрүүд |
|---|---|---|
| `SubMenu` | Мөрөн дээрх эсвэл өөр цэс доторх цэсний хайрцаг | `text`, `id`, `tooltip`, `help_topic`; цонх үүнийг мөрөнд нэмэх үед `after`/`before` |
| `MenuItem` | Тушаал хүсдэг нэг бичлэг | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Тусгаарлагч | байхгүй |

- Одоогоор юу ч тушаалыг нь ажиллуулж чадахгүй зүйл саарал байна; `command`-гүй зүйл цэсний мөрөнд үргэлж саарал
  байна (харин [PopupMenu](popup-menu.md) үүгээр хариулна).
- `key` нь ямар ч товчны хүснэгт тушаалыг холбоогүй үед л харагдана; холбосон товчийг холболтоос уншина.
- Зүйлийн хажуудах ✓ нь тушаалын `checks()`; `ticked: True` нь юу ч байсан тэмдэглэнэ.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| F10 | Эхний цэсийг доош нээх |
| Alt+үсэг | Бичвэр нь тэр үсгийг тэмдэглэсэн цэсийг доош нээх |
| Left, Right | Хөрш цэс |
| Up, Down, Home, End | Нээлттэй цэсэнд шилжих |
| Enter, үсэг | Тодотгосон, эсвэл тэмдэглэсэн зүйлийг ажиллуулах |
| Esc | Цэсийг хаах |

## Мөн үзнэ үү

- [Сангийн лавлах дахь `MenuBar`](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Цонх ба цэс](../10-windows-and-menus.md)
