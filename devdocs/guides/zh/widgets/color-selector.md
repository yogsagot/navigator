<!-- source: 54ae5f94b021 -->
# ColorSelector

PC 十六种颜色排成的四乘四网格，其中一种被选中：Turbo Vision 的 `TColorSelector`。它的搭档 `ColorDisplay` 用正在选择的颜色显示一段示例文本。Navigator 的 *选项 > 颜色* 就是用它们构建的。

![一个前景色和一个背景色选择器，以及用所选颜色组合显示的示例文本](../../en/widgets/shots/color-selector.svg)

## 在标记中

`color` 是 `COLORS` 中的索引，`COLORS` 是按属性字节顺序排列的十六个颜色名。绑定到两个选择器的 `ColorDisplay` 会随它们的变化而变化：

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## 在 Python 中

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

一个选择器宽十二列（四个三列宽的格子），高四行。`choose(index)` 就是按键或点击所做的事；当调用方持有的颜色不是这十六种之一时，`color` 为 `-1`，此时没有格子被标记。

## 属性

| 控件 | 属性 | 默认值 | 说明 |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | 所选颜色在 `COLORS` 中的索引，`-1` 表示没有。 |
| `ColorDisplay` | `sample` | `Style()` | 绘制示例所用的样式。 |
| `ColorDisplay` | `text` | `" Text "` | 显示的内容，在整个视图中重复（会被翻译）。 |

颜色按名称绘制，所以 `blue` 就是终端（或固定的调色板）画出的蓝色。`ColorDisplay` 从不获取键盘。

## 按键

| 按键 | 作用 |
|---|---|
| Left, Right | 上一种或下一种颜色，到头后回绕 |
| Up, Down | 向上或向下一行；越过边缘时转到下一列，所以按住一个键会走遍所有颜色 |

点击选中指针下的格子；悬停在格子上会显示颜色的名称。

## 另请参阅

- [库参考中的 `ColorSelector`](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md)、[Control](control.md)
- [样式表](../06-stylesheets.md)
