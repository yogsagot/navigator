<!-- source: ca34f140d756 -->
# MenuBar

Радок меню ўздоўж верхняга краю экрана: `TMenuBar` з Turbo Vision. F10 або Alt+літара расчыняе меню. Яго меню — гэта [SubMenu](#submenu-menuitem-і-menuline); кожнае з іх утрымлівае пункты, раздзяляльнікі і далейшыя падменю.

![Радок меню з расчыненым меню File](../../en/widgets/shots/menu-bar.svg)

## У разметцы

Меню запісваюцца як дрэва. Кароткая форма трымае кожны пункт на адным радку:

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

Дайце кожнаму падменю `id`: па ім Python яго знаходзіць (`main_menu.window`). Пункты меню File пакуль не называюць ніякай каманды, таму яны паказваюцца шэрымі: дайце кожнаму `command=` той каманды, якую апрацоўвае ваша праграма, як гэта робіць прыклад на Python ніжэй.

## У Python

`MenuBar` і `SubMenu` маюць агульныя метады для пабудовы і змены меню. Апорны пункт (`before=`, `after=`) — гэта пункт меню, яго англійскі подпіс без тыльдаў або каманда.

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

Пункт актыўны, пакуль нешта ў праграме можа выканаць яго каманду: блок `commands:` або апрацоўшчык `on_<command>` у віджэта ў фокусе ці ў аднаго з яго бацькоўскіх віджэтаў.

Пункты можна мяняць, пакуль праграма працуе:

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

## SubMenu, MenuItem і MenuLine

| Віджэт | Што гэта | Яго радкі |
|---|---|---|
| `SubMenu` | Скрынка меню, на радку меню або ўнутры іншага меню | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, калі акно дадае яго на радок меню |
| `MenuItem` | Адзін пункт, які запытвае каманду | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Раздзяляльнік | няма |

- Пункт, каманду якога зараз нішто не можа выканаць, шэры; пункт без `command` у радку меню заўсёды шэры (а [PopupMenu](popup-menu.md) замест гэтага вяртае яго як адказ).
- `key` паказваецца, толькі пакуль ніякая табліца клавіш не прывязвае каманду; прывязаная клавіша чытаецца з прывязкі.
- ✓ побач з пунктам — гэта `checks()` каманды; `ticked: True` ставіць яго незалежна ад гэтага.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| F10 | Расчыніць першае меню |
| Alt+літара | Расчыніць меню, подпіс якога пазначае гэтую літару |
| Left, Right | Суседняе меню |
| Up, Down, Home, End | Рух у адкрытым меню |
| Enter, літара | Выканаць вылучаны або пазначаны пункт |
| Esc | Закрыць меню |

## Глядзіце таксама

- [`MenuBar` у даведніку па бібліятэцы](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Вокны і меню](../10-windows-and-menus.md)
