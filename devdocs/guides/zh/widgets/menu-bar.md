<!-- source: ca34f140d756 -->
# MenuBar

沿屏幕顶部排列的一行菜单：Turbo Vision 的 `TMenuBar`。F10 或 Alt+字母拉下一个菜单。它的菜单是 [SubMenu](#submenumenuitem-和-menuline)；每个菜单包含菜单项、分隔线和更深一层的子菜单。

![一个菜单栏，File 菜单已拉下](../../en/widgets/shots/menu-bar.svg)

## 在标记中

菜单写成一棵树。内联形式让每个条目各占一行：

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

给每个子菜单一个 `id`：Python 靠它找到子菜单（`main_menu.window`）。File 中的菜单项还没有指定命令，所以显示为灰色：给每一项一个应用程序会处理的命令作为 `command=`，就像下面的 Python 示例那样。

## 在 Python 中

`MenuBar` 和 `SubMenu` 共用同一组构建和修改菜单的方法。锚点（`before=`、`after=`）可以是一个条目、它去掉波浪号的英文标题，或者一个命令。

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

只要应用程序中有东西能运行某个菜单项的命令，该菜单项就是启用的：一个 `commands:` 块，或者获得焦点的控件或其某个父控件上的 `on_<command>` 处理函数。

应用程序运行时也可以修改条目：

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

## SubMenu、MenuItem 和 MenuLine

| 控件 | 说明 | 它的行 |
|---|---|---|
| `SubMenu` | 一个菜单框，位于菜单栏上或另一个菜单中 | `text`、`id`、`tooltip`、`help_topic`；窗口把它加入菜单栏时还有 `after`/`before` |
| `MenuItem` | 请求一个命令的条目 | `text`、`command`、`key`、`tooltip`、`help_topic`、`ticked` |
| `MenuLine` | 分隔线 | 无 |

- 命令当前无法运行的菜单项显示为灰色；菜单栏中没有 `command` 的菜单项总是灰色（而 [PopupMenu](popup-menu.md) 则以它作答）。
- 只有在没有按键表绑定该命令时才显示 `key`；已绑定的按键从绑定中读取。
- 菜单项旁的 ✓ 来自命令的 `checks()`；`ticked: True` 则无论如何都打勾。

## 按键

| 按键 | 作用 |
|---|---|
| F10 | 拉下第一个菜单 |
| Alt+字母 | 拉下标题标出该字母的菜单 |
| Left, Right | 相邻的菜单 |
| Up, Down, Home, End | 在打开的菜单中移动 |
| Enter，字母 | 运行高亮的或标出该字母的菜单项 |
| Esc | 关闭菜单 |

## 另请参阅

- [库参考中的 `MenuBar`](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md)、[PopupMenu](popup-menu.md)、[ContextMenu](context-menu.md)
- [窗口和菜单](../10-windows-and-menus.md)
