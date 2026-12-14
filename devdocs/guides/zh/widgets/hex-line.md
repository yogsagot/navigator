<!-- source: 3ba862d1356b -->
# HexLine

把另一个输入行文本的字节显示为十六进制对，并以十六进制编辑：DOS Navigator 的 `THexLine`，查看器的 *查找* 框把它放在 *搜索* 下方。它显示并编辑其 `link` 所指定的 [InputLine](input-line.md) 的文本；在任何一个中输入都会同时改变两者。

![一个对话框：一个文本输入行，下方是同一文本的十六进制字节](../../en/widgets/shots/hex-line.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## 在 Python 中

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` 保存字节。它们是文本按 `encoding` 编码后的字节，但十六进制编辑可能产生在该编码中不构成文本的字节（UTF-8 中的 `FF`）：`data` 会保留它们，文本输入行对无法解码的部分显示 `U+FFFD`。需要的是字节时，请读取 `data` 而不是文本。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `link` | `None` | 此控件所显示文本的 `InputLine`；在标记中，是同一文档中的一个 `id`。 |
| `encoding` | `"utf-8"` | 文本以何种编码转为字节。 |
| `data` | `b""` | 字节，每次编辑都整体替换。 |
| `cursor` | `0` | 光标所在的字节。 |
| `low` | `False` | 光标是否位于字节的低半字节上。 |

## 按键

| 按键 | 作用 |
|---|---|
| `0`-`9`, `A`-`F` | 先设置高半字节，再设置低半字节，然后前进；越过末尾时先添加一个 `00` 字节 |
| Left, Right | 移动一个半字节 |
| Backspace | 删除前一个字节（位于低半字节时删除光标下的字节） |
| Delete | 删除光标下的字节 |
| Up | 上一个控件，与 Shift+Tab 相同 |

其他可打印按键都被吞掉。Tab、Enter 和 Esc 归对话框处理。两个光标彼此跟随，在镜像屏幕上该行仍保持从左到右。

## 另请参阅

- [库参考中的 `HexLine`](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md)、[MaskedLine](masked-line.md)
- [对话框和控件](../09-dialogs-and-controls.md)
