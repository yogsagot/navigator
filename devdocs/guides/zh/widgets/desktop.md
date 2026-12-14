<!-- source: 1c0cf3dcafd1 -->
# Desktop

窗口所在的那一层：Turbo Vision 的 `TDeskTop`，但没有它的背景。它保存窗口的次序（最上面的窗口拥有键盘），把窗口编号为 1 到 9，并执行窗口命令：缩放、下一个、关闭、平铺、层叠、窗口列表。桌面本身什么也不绘制，因此窗口之间露出的是它后面的东西；这里是 DOS Navigator 的桌面图案。

![桌面上两个重叠的窗口，第二个在上面并处于活动状态](../../en/widgets/shots/desktop.svg)

## 在标记中

声明为桌面子控件的窗口从一开始就在桌面上，按顺序编号；最后一个在最上面。它们的矩形是用户会改变的状态，所以用 `=` 给出，绝不绑定。

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

把桌面放在窗口可以去的地方，通常填满菜单栏和按键栏之间的区域；它的大小由放置它的一方绑定，当它缩小时，每个窗口都会被拉回到桌面上。

## 在 Python 中

`open()` 把一个窗口放到最上面，为它编号并把键盘交给它：

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

然后，在应用程序运行时：

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## 属性和方法

| 名称 | 说明 |
|---|---|
| `active_window` | 最上面的窗口，它拥有键盘；桌面为空时为 `None`。响应式。 |
| `open_windows` | 按打开先后排列的窗口，一个元组，每当有窗口打开或关闭时被替换。响应式：绑定到它即可列出窗口。 |
| `open(window)` | 把一个窗口放到最上面，为它编号并把键盘交给它。 |
| `activate(window)` | 提升一个窗口，并把键盘还给它上次拥有键盘的控件。 |
| `close_window(window)` | 移走一个窗口；下一个窗口被激活，编号随之顺延补齐。 |
| `windows()` | 所有窗口，从下到上。 |
| `window_numbered(n)` | 编号为 *n* 的窗口（如果有的话）。 |
| `next_window()`, `previous_window()` | 激活下一个或上一个窗口。 |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator 的“窗口 > 平铺”“层叠”和“全部关闭”。 |

## 事件和按键

| 事件 | 时机 |
|---|---|
| `OpenedEvent` | 应用程序运行期间打开了一个窗口。 |
| `EmptiedEvent` | 最后一个窗口被关闭了。 |

| 按键 | 作用 |
|---|---|
| Ctrl+F5 | 调整活动窗口的大小或移动它 |
| Alt+Z | 缩放活动窗口 |
| F9, Shift+F9 | 下一个或上一个窗口 |
| Ctrl+F4 | 关闭活动窗口 |
| Alt+0, Win+0 | 窗口列表 |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | 该编号的窗口 |

这些按键在活动窗口自己的子控件之后才到达桌面，因此窗口可以自己占用某个按键。

## 另请参阅

- [库参考中的 `Desktop`](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md)、[WindowList](window-list.md)、[WindowStrip](window-strip.md)、[WindowManagerDialog](window-manager-dialog.md)
- [窗口和菜单](../10-windows-and-menus.md)
