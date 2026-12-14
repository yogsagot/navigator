<!-- source: c7cb46934b2d -->
# Widget

navkit 的基类，屏幕上的一切都是它：父控件中的一个矩形，带有子控件、来自样式表的样式，以及绘制它的 `render`。你自己的控件是一个子类，把它的状态声明为 `reactive` 字段并绘制它们；其中任何一个改变都会重绘它。

![由自定义控件绘制的三个电平条：CPU、Memory 和 Disk](../../en/widgets/shots/widget.svg)

## 在标记中

根没有基类的文档（`Name:`）派生自 `Widget`。标记用其他控件搭建控件；自己绘制的控件则在其手写的一半的 `render` 中绘制。

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## 在 Python 中

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

普通的 `Widget` 子类只接受基类的关键字参数（几何、`parent`、`inline_style`）：它自己的响应式字段在创建之后再赋值。标记组件和 [Control](control.md) 也把它们自己的字段作为关键字参数接受。普通的 `Widget` 会把子控件布局到自己的大小，除非某一边是绑定的：`pin_rect` 绑定全部四边。

样式表按名字为新类设置样式，`::` 之后是它的部件：

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

文本用 `draw_text` 或 `draw_runs` 绘制，绝不逐个单元格绘制，这样希伯来文和阿拉伯文才能按正确顺序显示。

## 子类用到的

| 名称 | 说明 |
|---|---|
| `x`, `y`, `width`, `height` | 它在父控件中的位置。绑定它们（`bind(lambda w: ...)`、`pin_rect`、`pin_edges`、`fill_parent`）以保持它们。 |
| `visible` | 它及其子控件是否被绘制、是否可达。 |
| `can_focus` | 它是否获取键盘；`focus()` 把键盘交给它。 |
| `tooltip` | 鼠标停留在它上面时显示的内容；绘制多样内容的控件用 `tooltip_at(x, y)`。 |
| `inline_style`, `merge_style()` | 它自己的声明，优先于样式表的。`style` 由两者计算得出。 |
| `parts`, `part_style(name, **states)` | 它以各自外观绘制的各个部件，以及每个部件在某种状态下的外观。 |
| `default_height` | 未指定高度时的高度。 |
| `render(surface)` | 绘制它，使用它自己的坐标。 |
| `mounted()`, `unmounting()` | 它加入活动的控件树和离开时：副作用和定时器在这里启动和停止。 |
| `on_key`, `on_mouse_click`, `on_<event>` | 处理函数，全部为 `async`；`True` 表示已处理。 |
| `keys` | 按键表，`{"ctrl+s": Save}`。 |
| `add(child)`, `remove(child)` | 它的子控件。 |
| `emit(event)` | 向它及其祖先控件发出一个事件。 |

## 另请参阅

- [库参考中的 `Widget`](../../../reference/navkit/widget.md#widget)
- [Control](control.md)，对话框中一切可获得焦点之物的基类
- [从 Python 使用控件](../11-widgets-from-python.md) 和 [样式表](../06-stylesheets.md)
