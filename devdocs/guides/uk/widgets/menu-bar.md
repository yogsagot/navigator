<!-- source: ca34f140d756 -->
# MenuBar

Рядок меню вздовж верхнього краю екрана: `TMenuBar` Turbo Vision. F10 або Alt+літера відкриває меню. Його меню --
це [SubMenu](#submenu-menuitem-і-menuline); кожне містить пункти, розділювачі та вкладені підменю.

![Рядок меню з відкритим меню File](../../en/widgets/shots/menu-bar.svg)

## У розмітці

Меню записують деревом. Вбудована форма тримає кожен пункт в одному рядку:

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

Дайте кожному підменю `id`: так його знаходить Python (`main_menu.window`).
Пункти File ще не називають жодної команди, тому вони сірі: дайте кожному `command=` команди, яку обробляє ваш
застосунок, як це робить приклад на Python нижче.

## У Python

`MenuBar` і `SubMenu` мають спільні методи для побудови та зміни меню. Прив'язка (`before=`, `after=`) -- це пункт,
його англійський надпис без тильд або команда.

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

Пункт доступний, поки щось у застосунку може виконати його команду: блок `commands:` або обробник
`on_<command>` у віджеті з фокусом чи одному з його батьків.

Пункти можна змінювати, поки застосунок працює:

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

| Віджет | Що це | Його рядки |
|---|---|---|
| `SubMenu` | Вікно меню, у рядку меню або всередині іншого меню | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, коли його додає до рядка меню вікно |
| `MenuItem` | Один пункт, що запитує команду | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Розділювач | немає |

- Пункт, команду якого зараз ніщо не може виконати, сірий; пункт без `command` у рядку меню завжди сірий
  ([PopupMenu](popup-menu.md) натомість відповідає ним).
- `key` показується, лише поки жодна таблиця клавіш не прив'язує команду; прив'язану клавішу беруть із прив'язки.
- ✓ біля пункту -- це `checks()` команди; `ticked: True` ставить позначку незалежно від неї.

## Клавіші

| Клавіша | Що робить |
|---|---|
| F10 | Відкрити перше меню |
| Alt+літера | Відкрити меню, надпис якого позначає цю літеру |
| Left, Right | Сусіднє меню |
| Up, Down, Home, End | Рух у відкритому меню |
| Enter, літера | Виконати підсвічений або позначений пункт |
| Esc | Закрити меню |

## Див. також

- [`MenuBar` у довіднику бібліотеки](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Вікна та меню](../10-windows-and-menus.md)
