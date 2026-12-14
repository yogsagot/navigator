<!-- source: cb0792a55b81 -->
# ContextMenu

控件自己的菜单，在用户指向它的位置打开：右键单击、Menu 键或 Shift+F10。这是一处偏离：DOS Navigator 和 Turbo Vision 都没有它。它由两部分组成：`ContextMenu`，一个声明为所属控件之子控件的 [SubMenu](menu-bar.md#submenumenuitem-和-menuline)，从不加入菜单栏；以及 `ContextMenuHost`，一个混入类，它在 [PopupMenu](popup-menu.md) 中打开菜单，并从宿主运行所选的命令。

![窗口中的一个列表，其上下文菜单在某一行上方打开](../../en/widgets/shots/context-menu.svg)

## 在标记中

[Window](window.md) 不需要混入类：它的 `local_menu` 就是它打开的菜单。在那里指定一个 `ContextMenu` 子控件，或者菜单栏也显示的一个 `SubMenu`，这样两者就是同一个列表：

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

[InputLine](input-line.md) 自带 *剪切*、*复制*、*粘贴*、*清除* 和 *全选*。

## 在 Python 中

其他任何控件都混入 `ContextMenuHost`，并持有一个 `ContextMenu` 子控件：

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

所选的命令从宿主运行，而不是从当时持有键盘的控件运行，因此由宿主的 `on_*` 处理函数和 `commands:` 来响应它。

## 钩子

宿主可以覆盖这些方法；每个都有默认行为。

| 方法 | 默认值 | 说明 |
|---|---|---|
| `context_menu()` | 第一个可见的 `ContextMenu` 子控件 | 此刻要显示的菜单，或 None 表示不显示。覆盖它可以构建依赖于指针下内容的菜单。 |
| `prepare_context(x, y)` | 什么也不做 | 在框打开之前，把宿主自己的光标移到点击处。 |
| `context_point()` | 插入符下方，否则为 `(1, 1)` | 用键盘打开时框出现的位置。 |
| `context_focus` | `True` | 打开菜单时是否把键盘交给宿主。 |

给右键赋予其他含义的宿主，对点击从 `context_menu()` 返回 None。

其他代码可以用 `contribute(HostClass, add)` 给某个类的每个宿主添加菜单项，其中 `add(host, menu)` 负责添加；框关闭时这些项会被移除，`withdraw()` 撤回这次添加。

## 按键

| 按键 | 作用 |
|---|---|
| 右键单击 | 在指针处做准备，然后在那里打开菜单 |
| Menu, Shift+F10 | `ShowContextMenu` 命令：在 `context_point()` 处打开菜单 |

在框中，按键与 [PopupMenu](popup-menu.md) 的相同，右键也可以选择。

## 另请参阅

- [库参考中的 `ContextMenu`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)、[`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md)、[MenuBox](menu-box.md)、[Window](window.md)
- [窗口和菜单](../10-windows-and-menus.md)
