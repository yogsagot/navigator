<!-- source: ca34f140d756 -->
# MenuBar

沿著螢幕頂端排列的一列選單：Turbo Vision 的 `TMenuBar`。F10 或 Alt+字母會拉下一個選單。它的選單是 [SubMenu](#submenumenuitem-和-menuline)；每個選單包含項目、分隔線和更深一層的子選單。

![一個選單列，其 File 選單已拉下](../../en/widgets/shots/menu-bar.svg)

## 在標記中

選單寫成一棵樹。行內形式讓每個項目只佔一行：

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

給每個子選單一個 `id`：Python 就是靠它找到子選單（`main_menu.window`）。File 中的項目還沒有指定命令，所以會以灰色顯示：給每個項目一個您的應用程式會處理的命令作為 `command=`，如下面的 Python 範例所做的。

## 在 Python 中

`MenuBar` 和 `SubMenu` 共用相同的方法來建立和變更選單。錨點（`before=`、`after=`）可以是一個項目、它去掉波浪號的英文標題，或一個命令。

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

只要應用程式中有某個地方能執行項目的命令，該項目就是啟用的：一個 `commands:` 區塊，或焦點所在的控制項或其某個上層控制項上的 `on_<command>` 處理常式。

項目可以在應用程式執行時變更：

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

| 控制項 | 說明 | 它的行 |
|---|---|---|
| `SubMenu` | 一個選單方塊，位於選單列上或另一個選單之內 | `text`、`id`、`tooltip`、`help_topic`；視窗把它加到選單列時還有 `after`/`before` |
| `MenuItem` | 一個要求執行命令的項目 | `text`、`command`、`key`、`tooltip`、`help_topic`、`ticked` |
| `MenuLine` | 分隔線 | 無 |

- 命令目前無法執行的項目會以灰色顯示；在選單列中，沒有 `command` 的項目一律以灰色顯示（[PopupMenu](popup-menu.md) 則改為以它作答）。
- `key` 只在沒有按鍵表繫結該命令時顯示；已繫結的按鍵會從繫結中讀出。
- 項目旁的 ✓ 是命令的 `checks()`；`ticked: True` 則不論如何都會打勾。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| F10 | 拉下第一個選單 |
| Alt+字母 | 拉下標題中標示該字母的選單 |
| Left、Right | 相鄰的選單 |
| Up、Down、Home、End | 在開啟的選單中移動 |
| Enter、字母 | 執行醒目提示的項目，或標示該字母的項目 |
| Esc | 關閉選單 |

## 另請參閱

- [程式庫參考中的 `MenuBar`](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md)、[PopupMenu](popup-menu.md)、[ContextMenu](context-menu.md)
- [視窗與選單](../10-windows-and-menus.md)
