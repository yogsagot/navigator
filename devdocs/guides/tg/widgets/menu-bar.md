<!-- source: ca34f140d756 -->
# MenuBar

Қатори менюҳо дар қисми болои экран: `TMenuBar`-и Turbo Vision. F10 ё Alt+ҳарф менюро мекушояд. Менюҳои он [SubMenu](#submenu-menuitem-ва-menuline)-ҳо мебошанд; ҳар кадом бандҳо, ҷудокунандаҳо ва зерменюҳои дигарро дар бар мегирад.

![Навори меню бо менюи File-и кушодашуда](../../en/widgets/shots/menu-bar.svg)

## Дар нишонагузорӣ

Менюҳо ҳамчун дарахт навишта мешаванд. Шакли дарсатрӣ ҳар бандро дар як сатр нигоҳ медорад:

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

Ба ҳар зерменю `id` диҳед: Python онро бо ҳамин меёбад (`main_menu.window`). Бандҳои File ҳанӯз ягон фармонро ном намебаранд, бинобар ин хокистарӣ нишон дода мешаванд: ба ҳар кадом `command=`-и фармонеро диҳед, ки барномаи шумо коркард мекунад, чунон ки мисоли Python дар поён мекунад.

## Дар Python

`MenuBar` ва `SubMenu` барои сохтан ва тағйир додани менюҳо ҳамон методҳоро доранд. Лангар (`before=`, `after=`) банд, навиштаҷоти англисии он бе тилдаҳо ё фармон аст.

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

Банд то он даме фаъол аст, ки чизе дар барнома фармони онро иҷро карда тавонад: блоки `commands:` ё коркардкунандаи `on_<command>` дар виҷети фокусдор ё яке аз волидонаш.

Бандҳоро ҳангоми кори барнома тағйир додан мумкин аст:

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

## SubMenu, MenuItem ва MenuLine

| Виҷет | Чист | Сатрҳои он |
|---|---|---|
| `SubMenu` | Қуттии меню, дар навор ё дар дохили менюи дигар | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` вақте ки тиреза онро ба навор илова мекунад |
| `MenuItem` | Як банд, ки фармонеро мепурсад | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Ҷудокунанда | нест |

- Банде, ки фармонашро ҳоло ҳеҷ чиз иҷро карда наметавонад, хокистарӣ аст; банди бе `command` дар навори меню ҳамеша хокистарӣ аст (ба ҷояш [PopupMenu](popup-menu.md) ба он ҷавоб медиҳад).
- `key` танҳо то он даме нишон дода мешавад, ки ягон ҷадвали тугмаҳо фармонро пайваст накардааст; тугмаи пайвастшуда аз пайвасти тугмаҳо хонда мешавад.
- ✓ дар паҳлӯи банд `checks()`-и фармон аст; `ticked: True` онро новобаста аз он қайд мекунад.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| F10 | Менюи якумро мекушояд |
| Alt+ҳарф | Менюеро мекушояд, ки навиштаҷоташ ҳамон ҳарфро қайд мекунад |
| Left, Right | Менюи ҳамсоя |
| Up, Down, Home, End | Дар менюи кушода ҳаракат мекунад |
| Enter, ҳарф | Банди равшаншуда ё қайдшударо иҷро мекунад |
| Esc | Менюро мепӯшад |

## Инчунин нигаред

- [`MenuBar` дар маълумотномаи китобхона](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Тирезаҳо ва менюҳо](../10-windows-and-menus.md)
