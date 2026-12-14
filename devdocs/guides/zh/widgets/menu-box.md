<!-- source: ca7062c22550 -->
# MenuBox

一个打开的菜单：带边框的一列条目，其中一项被选中，绘制方式与 Turbo Vision 的 `TMenuBox.Draw` 相同。[MenuBar](menu-bar.md) 在自己的标题下方弹出一个，[PopupMenu](popup-menu.md) 在任意位置打开一个；`MenuBox` 是它们绘制的东西，本身不接收按键。

![一个标题为“Edit”的菜单框，第二个条目被选中，另有一个显示为灰色](../../en/widgets/shots/menu-box.svg)

应用程序很少自己创建菜单框：它编写 [SubMenu](menu-bar.md#submenumenuitem-和-menuline)，让菜单栏或弹出菜单去打开它。要绘制一个不接收键盘的菜单（例如预览），可以直接创建一个。

## 在标记中

菜单框显示的是一个 `SubMenu` 的条目；菜单框本身由打开它的一方创建：

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## 在 Python 中

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` 是用于 *menu* 的菜单框所需的 `(width, height)`：宽度为最宽的条目加六、它的按键和两个空格，至少为十；高度为每个条目一行，再加边框的两行。打开时比这更矮的菜单框会滚动，在有条目被隐藏的地方，边框上显示 `▲` 和 `▼`。

## 属性

| 名称 | 默认值 | 说明 |
|---|---|---|
| `menu` | `None` | 显示的 `SubMenu`；构造函数的第一个参数。 |
| `current` | `-1` | 选中的条目，`entries()` 中的索引；-1 表示没有。 |
| `title` | `""` | 居中显示在上边框中的标题；菜单框会加宽以容纳它。 |
| `footer` | `""` | 居中显示在下边框中的标题。 |
| `behind` | `None` | 以其视角决定哪些条目启用的控件。 |
| `shadow` | `True` | 投下 Turbo Vision 的阴影。 |

条目为 `disabled`，或者从 `behind` 出发没有东西能运行它的命令时，显示为灰色；处于开启状态的开关项打勾 `√`。供样式表使用的部件：`MenuBox::item` 和 `MenuBox::hotkey`，各自带有 `:selected` 和 `:disabled`。

## 按键

没有：由打开它的菜单栏或弹出菜单移动 `current` 并做出选择。它们通过 `step(delta)`、`move(delta)` 和 `page(delta)` 移动它，跳过分隔线。

## 另请参阅

- [库参考中的 `MenuBox`](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md)、[PopupMenu](popup-menu.md)、[ContextMenu](context-menu.md)
- [窗口和菜单](../10-windows-and-menus.md)
