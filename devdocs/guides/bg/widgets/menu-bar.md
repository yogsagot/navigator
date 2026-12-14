<!-- source: ca34f140d756 -->
# MenuBar

Редът менюта в горната част на екрана: `TMenuBar` на Turbo Vision. F10 или Alt+буква отваря меню надолу. Менютата
му са [SubMenu](#submenu-menuitem-и-menuline); всяко съдържа елементи, разделители и още подменюта.

![Лента с менюта с отворено надолу меню File](../../en/widgets/shots/menu-bar.svg)

## В маркирането

Менютата се пишат като дърво. Вградената форма държи всеки запис на един ред:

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

Дайте на всяко подменю `id`: по него Python го намира (`main_menu.window`). Елементите на File още не назовават
команда, затова се показват сиви: дайте на всеки `command=` на команда, която приложението ви обработва, както прави
примерът на Python по-долу.

## В Python

`MenuBar` и `SubMenu` споделят едни и същи методи за изграждане и промяна на менюта. Котвата (`before=`, `after=`) е
запис, английският му надпис без тилдите или команда.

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

Елементът е активен, докато нещо в приложението може да изпълни командата му: блок `commands:` или обработчик
`on_<command>` на фокусирания уиджет или на някой от родителите му.

Записите могат да се променят, докато приложението работи:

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

## SubMenu, MenuItem и MenuLine

| Уиджет | Какво е | Редовете му |
|---|---|---|
| `SubMenu` | Кутия на меню, в лентата или в друго меню | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, когато прозорец го добавя към лентата |
| `MenuItem` | Един запис, който иска команда | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Разделител | няма |

- Елемент, чиято команда нищо не може да изпълни в момента, е сив; елемент без `command` винаги е сив в лента с
  менюта ([PopupMenu](popup-menu.md) вместо това отговаря с него).
- `key` се показва само докато никоя таблица с клавиши не обвързва командата; обвързаният клавиш се чете от
  обвързването.
- ✓ до елемент е `checks()` на командата; `ticked: True` го отмята независимо от това.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| F10 | Отваря надолу първото меню |
| Alt+буква | Отваря надолу менюто, чийто надпис отбелязва тази буква |
| Left, Right | Съседното меню |
| Up, Down, Home, End | Движение в отвореното меню |
| Enter, буква | Изпълнява осветения или отбелязания елемент |
| Esc | Затваря менюто |

## Вижте също

- [`MenuBar` в справочника на библиотеката](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Прозорци и менюта](../10-windows-and-menus.md)
