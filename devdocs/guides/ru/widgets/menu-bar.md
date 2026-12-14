<!-- source: ca34f140d756 -->
# MenuBar

Ряд меню вдоль верха экрана: `TMenuBar` Turbo Vision. F10 или Alt+буква раскрывает меню. Его меню -- это
[SubMenus](#submenu-menuitem-и-menuline); каждое содержит пункты, разделители и вложенные подменю.

![Строка меню с раскрытым меню File](../../en/widgets/shots/menu-bar.svg)

## В разметке

Меню записываются деревом. Встроенная форма держит каждый пункт на одной строке:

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

Дайте каждому подменю `id`: так Python находит его (`main_menu.window`). Пункты File пока не называют команд, поэтому
показаны серыми: дайте каждому `command=` той команды, которую обрабатывает ваше приложение, как это делает пример на
Python ниже.

## На Python

У `MenuBar` и `SubMenu` одни и те же методы для построения и изменения меню. Якорь (`before=`, `after=`) -- это
пункт, его английская надпись без тильд или команда.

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

Пункт включён, пока что-то в приложении может выполнить его команду: блок `commands:` или обработчик
`on_<command>` у виджета в фокусе или у одного из его родителей.

Пункты можно менять, пока приложение работает:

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

| Виджет | Что это | Его строки |
|---|---|---|
| `SubMenu` | Окно меню, на строке меню или внутри другого меню | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, когда окно добавляет его в строку меню |
| `MenuItem` | Один пункт, запрашивающий команду | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Разделитель | нет |

- Пункт, команду которого сейчас ничто не может выполнить, серый; пункт без `command` в строке меню всегда серый
  (вместо этого на него отвечает [PopupMenu](popup-menu.md)).
- `key` показывается, только пока ни одна таблица клавиш не назначает команду; назначенная клавиша берётся из
  назначения.
- ✓ рядом с пунктом -- это `checks()` команды; `ticked: True` отмечает его в любом случае.

## Клавиши

| Клавиша | Что делает |
|---|---|
| F10 | Раскрыть первое меню |
| Alt+буква | Раскрыть меню, в надписи которого отмечена эта буква |
| Left, Right | Соседнее меню |
| Up, Down, Home, End | Перемещение в открытом меню |
| Enter, буква | Выполнить выделенный или отмеченный буквой пункт |
| Esc | Закрыть меню |

## См. также

- [`MenuBar` в справочнике по библиотеке](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Окна и меню](../10-windows-and-menus.md)
