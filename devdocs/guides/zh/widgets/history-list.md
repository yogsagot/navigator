<!-- source: 712ab3f62a2c -->
# HistoryList

以前输入过的行组成的列表，由输入行旁边的 `▐↓▌` 按钮展开在输入行上方：即 Turbo Vision 的 `THistory` 和 `THistoryWindow`。你放置的是按钮，即 `History`；它打开的是列表，即 `HistoryList`。指定同一 `history_id` 的所有按钮共用一个列表，它保存在数据库中，在会话之间保留。

![一个 "Find" 对话框，其历史展开在输入行上方，光标位于第二个条目](../../en/widgets/shots/history-list.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

按钮紧跟在它的输入行之后，用 `link` 指定该行。[Field](field.md) 把标题、输入行和这个按钮合为一体：在字段上写 `history_id: "find"` 就够了。

## 在 Python 中

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` 是所有按钮使用的存储：`add(id, text)` 把一行放到最上面（每个列表保留二十行，最新的在前），`entries(id)` 读回一个列表，`remove` 和 `clear` 用于遗忘。图片中的列表是由 `History.open()` 展开的，就像在输入行中按 Down 一样。它先记录了这一行自己的 `on_key`，所以列表在第二个条目，即之前的那一条上打开。

要记住输入的内容不需要做别的事：接受对话框时会记录每个带历史的行，取消则什么也不记录。要自己记录，调用 `button.record()`。

### 改用固定列表

给出了 `choices` 的按钮展开的是这些可选项，而不是历史：一个由程序交给它的列表，比如文件可以转交给的用户。它不记录任何内容，在输入行已有的那一条上打开，输入文字即可在其中搜索。

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## 属性

`History`，即按钮：

| 属性 | 默认值 | 说明 |
|---|---|---|
| `link` | `None` | 它记住并替换其文本的 [InputLine](input-line.md)。 |
| `history_id` | `""` | 哪个列表；指定同一 id 的所有按钮共用它。 |
| `choices` | `[]` | 不为空时，代替历史展开的固定列表。 |

`store` 是它读取的 `HistoryStore`，除非程序交给它另一个，否则为 `HISTORY`。它展开的 `HistoryList` 是一个 [ListViewer](list-viewer.md)，两侧各比输入行宽一列，高八行，裁剪在对话框之内。

## 事件和按键

| 按键 | 作用 |
|---|---|
| 在输入行中按 Down，或点击 `▐↓▌` | 记录该行并展开列表 |
| Enter、双击 | 把条目放入输入行，整个选中，这样输入的文字会替换它 |
| Esc | 关闭列表；输入行保持原样 |
| Del | 遗忘光标下的条目（仅限历史） |
| 输入文字 | 在 `choices` 列表中搜索：第一个以此开头的条目 |

## 另请参阅

- [库参考中的 `History` 和 `HistoryList`](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md)、[InputLine](input-line.md)、[ListViewer](list-viewer.md)
- [数据库](../12-database.md)
