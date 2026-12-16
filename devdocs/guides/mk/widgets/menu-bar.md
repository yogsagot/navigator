<!-- source: ca34f140d756 -->
# MenuBar

Редот менија по горниот дел на екранот: `TMenuBar` на Turbo Vision. F10 или Alt+буква отвора мени.
Нејзините менија се [SubMenu](#submenu-menuitem-и-menuline); секое содржи ставки, разделници и понатамошни
подменија.

![Лента со менија со отворено мени File](../../en/widgets/shots/menu-bar.svg)

## Во јазикот за означување

Менијата се пишуваат како дрво. Скратената форма го држи секој запис во еден ред:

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

Дајте му `id` на секое подмени: така Python го наоѓа (`main_menu.window`).
Ставките во File сè уште не именуваат команда, па се прикажуваат сиви: дајте ѝ на секоја `command=` на команда што
вашата апликација ја обработува, како што прави примерот во Python подолу.

## Во Python

`MenuBar` и `SubMenu` ги делат истите методи за градење и менување менија. Сидро (`before=`, `after=`) е запис,
неговиот англиски натпис без тилди, или команда.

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

Ставката е овозможена додека нешто во апликацијата може да ја изврши нејзината команда: блок `commands:` или
ракувач `on_<command>` на виџетот во фокус или на некој од неговите родители.

Записите може да се менуваат додека апликацијата работи:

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

| Виџет | Што е | Неговите редови |
|---|---|---|
| `SubMenu` | Кутија на менито, на лентата или во друго мени | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` кога прозорец го додава на лентата |
| `MenuItem` | Еден запис што бара команда | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Разделник | нема |

- Ставка чијашто команда ништо не може да ја изврши во моментов е сива; ставка без `command` е секогаш сива во
  лентата со менија ([PopupMenu](popup-menu.md) наместо тоа одговара со неа).
- `key` се прикажува само додека ниедна табела на тастери не ја врзува командата; врзаниот тастер се чита од
  врзувањето.
- ✓ покрај ставката е `checks()` на командата; `ticked: True` ја штиклира без оглед на тоа.

## Тастери

| Тастер | Што прави |
|---|---|
| F10 | Го отвора првото мени |
| Alt+буква | Го отвора менито чијшто натпис ја означува таа буква |
| Left, Right | Соседното мени |
| Up, Down, Home, End | Движење во отвореното мени |
| Enter, буква | Ја извршува нагласената, односно означената, ставка |
| Esc | Го затвора менито |

## Видете исто така

- [`MenuBar` во референцата за библиотеката](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Прозорци и менија](../10-windows-and-menus.md)
