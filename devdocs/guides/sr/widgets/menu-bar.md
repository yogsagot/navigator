<!-- source: ca34f140d756 -->
# MenuBar

Ред менија дуж врха екрана: `TMenuBar` из Turbo Vision-а. F10 или Alt+слово спушта мени. Његови менији су
[SubMenu](#submenu-menuitem-и-menuline); сваки садржи ставке, разделнике и даље подменије.

![Трака менија са спуштеним менијем File](../../en/widgets/shots/menu-bar.svg)

## У означавању

Менији се пишу као стабло. Сажети облик држи сваку ставку у једном реду:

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

Дајте сваком подменију `id`: по њему га Python налази (`main_menu.window`).
Ставке менија File још не наводе наредбу, па су засивљене: дајте свакој `command=` неке наредбе коју ваша
апликација обрађује, као што то чини пример у Python-у испод.

## У Python-у

`MenuBar` и `SubMenu` деле исте методе за прављење и мењање менија. Сидро (`before=`, `after=`) је ставка, њен
енглески натпис без тилди или наредба.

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

Ставка је омогућена док нешто у апликацији може да изврши њену наредбу: блок `commands:` или руковалац
`on_<command>` на виџету у фокусу или неком од његових родитеља.

Ставке се могу мењати док апликација ради:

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

| Виџет | Шта је | Његови редови |
|---|---|---|
| `SubMenu` | Оквир менија, на траци или унутар другог менија | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` када га прозор додаје на траку |
| `MenuItem` | Једна ставка која тражи наредбу | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Разделник | нема их |

- Ставка чију наредбу тренутно ништа не може да изврши је засивљена; ставка без `command` је у траци менија увек
  засивљена (у [PopupMenu](popup-menu.md) се уместо тога она враћа као одговор).
- `key` се приказује само док ниједна табела тастера не везује наредбу; везани тастер се чита из везивања.
- ✓ поред ставке је `checks()` наредбе; `ticked: True` је означава без обзира на то.

## Тастери

| Тастер | Шта ради |
|---|---|
| F10 | Спушта први мени |
| Alt+слово | Спушта мени чији натпис означава то слово |
| Left, Right | Суседни мени |
| Up, Down, Home, End | Кретање по отвореном менију |
| Enter, слово | Извршава истакнуту, односно означену ставку |
| Esc | Затвара мени |

## Видети такође

- [`MenuBar` у референтном приручнику библиотеке](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Прозори и менији](../10-windows-and-menus.md)
