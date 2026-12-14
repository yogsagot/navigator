<!-- source: ca34f140d756 -->
# MenuBar

Экранның жоғарғы жағындағы мәзірлер қатары: Turbo Vision-ның `TMenuBar`. F10 немесе Alt+әріп мәзірді ашады.
Оның мәзірлері -- [SubMenu](#submenu-menuitem-және-menuline) виджеттері; әрқайсысында элементтер, бөлгіштер және
одан әрі ішкі мәзірлер болады.

![File мәзірі ашылған мәзір жолағы](../../en/widgets/shots/menu-bar.svg)

## Белгілеуде

Мәзірлер ағаш ретінде жазылады. Кірістірілген пішін әр жазбаны бір жолда ұстайды:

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

Әр ішкі мәзірге `id` беріңіз: Python оны солай табады (`main_menu.window`).
File элементтері әзірге ешбір пәрменді атамайды, сондықтан сұр болып көрінеді: әрқайсысына қолданбаңыз өңдейтін
пәрменнің `command=` мәнін беріңіз, төмендегі Python мысалы істегендей.

## Python-да

`MenuBar` және `SubMenu` мәзірлерді құру және өзгерту үшін бірдей әдістерді ортақ пайдаланады. Зәкір (`before=`,
`after=`) -- жазба, оның тильдасыз ағылшынша жазуы немесе пәрмен.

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

Элемент қолданбадағы бірдеңе оның пәрменін орындай алатын кезде қосулы: `commands:` блогы немесе фокустағы
виджеттегі не оның ата-ана виджеттерінің біріндегі `on_<command>` өңдеуіші.

Жазбаларды қолданба жұмыс істеп тұрғанда өзгертуге болады:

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

## SubMenu, MenuItem және MenuLine

| Виджет | Бұл не | Оның жолдары |
|---|---|---|
| `SubMenu` | Мәзір жолағындағы немесе басқа мәзірдің ішіндегі мәзір терезесі | `text`, `id`, `tooltip`, `help_topic`; терезе оны мәзір жолағына қосқанда `after`/`before` |
| `MenuItem` | Пәрменді сұрайтын бір жазба | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Бөлгіш | жоқ |

- Пәрменін дәл қазір ешнәрсе орындай алмайтын элемент сұр болады; `command` жоқ элемент мәзір жолағында әрқашан
  сұр болады (оның орнына оған [PopupMenu](popup-menu.md) жауап береді).
- `key` тек ешбір перне кестесі пәрменді байламаған кезде көрсетіледі; байланған перне байлаудан оқылады.
- Элементтің жанындағы ✓ -- пәрменнің `checks()` нәтижесі; `ticked: True` оны кез келген жағдайда белгілейді.

## Пернелер

| Перне | Не істейді |
|---|---|
| F10 | Бірінші мәзірді ашу |
| Alt+әріп | Жазуы сол әріпті белгілейтін мәзірді ашу |
| Left, Right | Көрші мәзір |
| Up, Down, Home, End | Ашық мәзірде жылжу |
| Enter, әріп | Ерекшеленген немесе белгіленген элементті орындау |
| Esc | Мәзірді жабу |

## Сондай-ақ қараңыз

- [`MenuBar` кітапхана анықтамалығында](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Терезелер мен мәзірлер](../10-windows-and-menus.md)
