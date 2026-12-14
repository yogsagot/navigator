<!-- source: 2dc25dfcc489 -->
# PopupMenu

在任意位置单独打开的菜单框，以所选的条目作答：Turbo Vision 的 `TMenuPopup`，DOS Navigator 在面板上方提供驱动器盘符时运行的就是它。它像对话框一样运行：`execute()` 返回所选的 `MenuItem`，按 Esc 则返回 None。

![一个标题为“Go to”的弹出菜单，旁边打开了它的 Recent 子菜单](../../en/widgets/shots/popup-menu.svg)

它的条目不需要命令：弹出菜单以菜单项作答，由调用者据此行动。确实指定了命令的菜单项，在没有东西能运行该命令时显示为灰色。

## 在标记中

条目是一个 `SubMenu`，像任何菜单一样声明；弹出菜单则在 Python 中创建和运行：

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## 在 Python 中

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

在处理函数启动的任务中运行它，绝不在处理函数内部 await，然后读取答案：

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## 属性

全部都是构造函数的参数：`PopupMenu(menu, x, y, *, ...)`。

| 参数 | 默认值 | 说明 |
|---|---|---|
| `menu` | 一个空的 `SubMenu` | 条目。 |
| `x`, `y` | `0`, `0` | 菜单框在屏幕上的左上角；放不下时会被移回屏幕内。 |
| `current` | `-1` | 打开时选中的条目；-1 表示第一个可选的条目。 |
| `title`, `footer` | `""` | 菜单框上边框和下边框中的标题。 |
| `behind` | `None` | 以其视角决定条目的命令是否启用的控件。 |
| `keys` | `()` | 以当前选中条目关闭菜单框的按键；`pressed` 说明是哪个键，`selected` 说明在哪个条目。 |
| `buttons` | `("left",)` | 用于选择的鼠标按钮；上下文菜单会加上 `"right"`。 |
| `submenu` | `None` | `(index, current)`：第一个菜单框中立即打开的子菜单，以及其中要选中的条目。 |
| `hints` | `()` | 它打开期间按键栏显示的内容，为 `(label, caption)` 对。 |
| `help_topic` | `""` | 选中的条目没有指定主题时 F1 显示的内容。 |

关闭后，`selected` 是当时选中条目的索引，`pressed` 是 `keys` 中关闭它的那个键，或者 None。比屏幕高的菜单框会被截短到屏幕高度并可以滚动。

## 按键

| 按键 | 作用 |
|---|---|
| Up, Down, Home, End | 移动，跳过分隔线并循环回绕 |
| PgUp, PgDn | 菜单框滚动时，移动一个菜单框的高度 |
| Enter，标出的字母 | 选择；子菜单在其条目旁边打开 |
| Right, Left | 打开选中的子菜单；关闭最上层的菜单框 |
| Esc | 关闭最上层的菜单框；最后一个关闭时作答 None |
| F1 | 帮助：选中条目的 `help_topic` |

单击时选择松开按钮所在的条目；在所有菜单框之外按下会关闭弹出菜单。

## 另请参阅

- [库参考中的 `PopupMenu`](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md)、[ContextMenu](context-menu.md)、[MenuBar](menu-bar.md)
- [窗口和菜单](../10-windows-and-menus.md)
