<!-- source: cb0792a55b81 -->
# ContextMenu

控制項自己的選單，在使用者指向它的地方開啟：按右鍵、Menu 鍵或 Shift+F10。這是一項偏離原作的設計：DOS Navigator 和 Turbo Vision 都沒有。它由兩部分組成：`ContextMenu`，一個宣告為所屬控制項之子控制項的 [SubMenu](menu-bar.md#submenumenuitem-和-menuline)，永遠不會加入選單列；以及 `ContextMenuHost`，這個混入類別在 [PopupMenu](popup-menu.md) 中開啟它，並從宿主執行所選的命令。

![視窗中的一個清單，其右鍵選單在某一列上開啟](../../en/widgets/shots/context-menu.svg)

## 在標記中

[Window](window.md) 不需要混入類別：它的 `local_menu` 就是它開啟的選單。在那裡指定一個 `ContextMenu` 子控制項，或一個選單列也會顯示的 `SubMenu`，讓兩者成為同一份清單：

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

[InputLine](input-line.md) 自己就有剪下、複製、貼上、清除和全選。

## 在 Python 中

其他任何控制項都混入 `ContextMenuHost`，並持有一個 `ContextMenu` 子控制項：

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

所選的命令是從宿主執行的，而不是從當時擁有鍵盤的控制項，所以由宿主的 `on_*` 處理常式和 `commands:` 回應它。

## 掛鉤

宿主可以覆寫這些方法；每個都有預設行為。

| 方法 | 預設值 | 說明 |
|---|---|---|
| `context_menu()` | 第一個可見的 `ContextMenu` 子控制項 | 現在要顯示的選單，或 None 表示不顯示。覆寫它以建立依指標下內容而定的選單。 |
| `prepare_context(x, y)` | 什麼也不做 | 在方塊開啟之前，把宿主自己的游標移到點按處。 |
| `context_point()` | 插入點下方，否則為 `(1, 1)` | 鍵盤開啟方塊的位置。 |
| `context_focus` | `True` | 開啟選單時是否把鍵盤交給宿主。 |

對右鍵賦予其他意義的宿主，在點按時從 `context_menu()` 傳回 None。

其他程式碼以 `contribute(HostClass, add)` 為某個類別的每個宿主加入項目，其中 `add(host, menu)` 負責加入它們；方塊關閉時它們會再被移除，而 `withdraw()` 會收回這份貢獻。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| 按右鍵 | 在指標處準備，然後在那裡開啟選單 |
| Menu, Shift+F10 | `ShowContextMenu` 命令：在 `context_point()` 開啟選單 |

在方塊中，按鍵與 [PopupMenu](popup-menu.md) 的相同，右鍵也能選擇。

## 另請參閱

- [程式庫參考中的 `ContextMenu`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)、[`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md)、[MenuBox](menu-box.md)、[Window](window.md)
- [視窗與選單](../10-windows-and-menus.md)
