<!-- source: ca34f140d756 -->
# MenuBar

Экрандын жогору жагындагы менюлар катары: Turbo Vision'дун `TMenuBar`. F10 же Alt+тамга менюну ылдый ачат. Анын
менюлары — [SubMenu](#submenu-menuitem-жана-menuline) элементтери; ар бири пункттарды, бөлгүчтөрдү жана ички
субменюларды кармайт.

![File менюсу ылдый ачылган меню тилкеси](../../en/widgets/shots/menu-bar.svg)

## Белгилөөдө

Менюлар дарак катары жазылат. Сап ичиндеги форма ар бир пунктту бир сапта кармайт:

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

Ар бир субменюга `id` бериңиз: Python аны ошол аркылуу табат (`main_menu.window`). File пункттары азырынча эч бир
буйрукту атабайт, ошондуктан боз көрүнөт: ар бирине тиркемеңиз иштеткен буйруктун `command=` маанисин бериңиз,
төмөндөгү Python мисалындагыдай.

## Python'до

`MenuBar` жана `SubMenu` менюларды куруу жана өзгөртүү үчүн бирдей методдорду бөлүшөт. Таяныч (`before=`, `after=`) —
пункт, анын тильдасыз англисче аталышы же буйрук.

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

Тиркемеде бир нерсе пункттун буйругун аткара алган убакта пункт иштетилген: `commands:` блогу, же фокустагы виджетте
же анын ата-энелеринин биринде `on_<command>` иштеткичи.

Пункттарды тиркеме иштеп жатканда өзгөртсө болот:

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

## SubMenu, MenuItem жана MenuLine

| Виджет | Эмне | Анын саптары |
|---|---|---|
| `SubMenu` | Меню кутучасы, тилкеде же башка менюнун ичинде | `text`, `id`, `tooltip`, `help_topic`; терезе аны тилкеге кошкондо `after`/`before` |
| `MenuItem` | Буйрук сураган бир пункт | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Бөлгүч | жок |

- Буйругун азыр эч нерсе аткара албаган пункт боз болот; `command` жок пункт меню тилкесинде дайыма боз
  ([PopupMenu](popup-menu.md) анын ордуна аны жооп катары кайтарат).
- `key` эч бир баскычтар таблицасы буйрукту байлабаганда гана көрсөтүлөт; байланган баскыч байлоодон окулат.
- Пункттун жанындагы ✓ — буйруктун `checks()`; `ticked: True` ага карабастан белги коёт.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| F10 | Биринчи менюну ылдый ачуу |
| Alt+тамга | Аталышында ошол тамга белгиленген менюну ылдый ачуу |
| Left, Right | Коңшу меню |
| Up, Down, Home, End | Ачык менюда жылуу |
| Enter, тамга | Бөлүнгөн же белгиленген пунктту аткаруу |
| Esc | Менюну жабуу |

## Ошондой эле караңыз

- [`MenuBar` китепкананын маалымдамасында](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Терезелер жана менюлар](../10-windows-and-menus.md)
