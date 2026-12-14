<!-- source: f2df04e013b9 -->
# FileDialog

一个完整的对话框，用于给出文件名，可以输入，也可以从所在目录中挑选：DOS Navigator 的 `TFileDialog`。它包括一个带历史的文件名输入行、目录和文件各一个 [FileList](file-list.md)、一个信息窗格，以及 OK、Cancel 和 Help 按钮。运行它，它会返回完整路径，或者 `None`。

![文件对话框列出一本书的目录，光标位于“notes.md”](../../en/widgets/shots/file-dialog.svg)

## 在标记中

`FileDialog` 本身就是一个标记组件，所以形状相同的对话框就是一个从它派生的文档。它的子控件保留各自的 id：`target`（文件名 [Field](field.md)）、`dirs` 和 `files`（两个列表）、`info`（信息窗格），以及 `pick`、`abandon` 和 `helper`（按钮）。

```nml
from navml.widgets.dialog.file_dialog import FileDialog

#: Save a palette: the same dialog, its button called Save.
SavePaletteDialog(FileDialog):
    title: "Save palette"
```

```python
from navml.widgets.dialog.file_dialog import FileDialog


class SavePaletteDialog(FileDialog):  # the hand-written half
    def __init__(self, **kwargs) -> None:
        super().__init__(label="~F~ile name", wildcard="*.nss", ok_text="~S~ave", **kwargs)
```

## 在 Python 中

<!-- shot: 64x21 -->
```python
import os
import tempfile
import time
from pathlib import Path

from navml.widgets.dialog.file_dialog import FileDialog

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> FileDialog:
    with tempfile.TemporaryDirectory() as scratch:
        book = Path(scratch)
        for name in ("drafts", "images"):
            (book / name).mkdir()
        for name, size in (("chapter-1.md", 18_204), ("chapter-2.md", 21_977),
                           ("notes.md", 3_412), ("outline.txt", 960)):
            (book / name).write_bytes(b"x" * size)
            os.utime(book / name, (WHEN, WHEN))
        for name in ("drafts", "images"):
            os.utime(book / name, (WHEN, WHEN))
        # The dialog reads the directory here, in its constructor.
        return FileDialog(title="Open file", label="~F~ile name", history_id="open_file", directory=book)
```

示例自己创建了一个目录，这样图片在任何地方都相同。程序则指定一个真实的目录：

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` 在任务中 await，绝不在处理函数内部：处理函数用 `self.spawn(open_file(app))` 启动它（原因见 [Dialog](dialog.md)）。

OK 做什么取决于文件名输入行的内容，相对于所列出的目录来解读：

- 通配符（`*.txt`）按它列出目录，对话框保持打开；
- 目录则被列出，对话框保持打开；
- 已存在目录中的名称会以该路径关闭对话框；
- 其他情况会报告错误，需要重新输入。

哪个列表拥有键盘，光标移动时就把它的条目放进文件名输入行和信息窗格。完整路径记录在 `history_id` 历史中，因此输入行的 `▐↓▌` 会下拉出以前打开过的文件。

## 构造函数

| 关键字 | 默认值 | 说明 |
|---|---|---|
| `title` | `"Open file"` | 边框的标题。 |
| `label` | `"~N~ame"` | 文件名输入行的名称。 |
| `history_id` | `""` | 记录完整路径的历史；输入行的 `▐↓▌` 下拉出它。 |
| `directory` | 当前目录 | 首先列出的目录。 |
| `wildcard` | `"*"` | 列出哪些文件。 |
| `hidden` | `False` | 是否列出以点开头的名称。 |
| `ok_text` | `"O~K~"` | OK 按钮的标题（*打开*、*保存*）。 |
| `unlisted` | `None` | 此对话框无法列出的位置（其他程序的驱动器）：列表保持为空，输入行按输入内容作答。 |

构造之后，`directory` 和 `wildcard` 是正在列出的内容，`file_name()` 是输入行的完整路径。

## 按键

| 按键 | 作用 |
|---|---|
| Enter，或在列表中双击 | OK |
| Tab, Shift+Tab | 下一个或上一个控件；空的 *文件* 列表会被跳过 |
| Left, Right | 上一个或下一个控件，文件名输入行拥有键盘时除外 |
| 在文件名输入行中按 Down | 下拉它的历史 |
| 在列表中输入 | 搜索列表（[FileList](file-list.md)） |
| F1, Help | `Help` 命令，由应用程序处理 |

## 另请参阅

- [库参考中的 `FileDialog`](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md)、[HistoryList](history-list.md)、[Dialog](dialog.md)
- [对话框和控件](../09-dialogs-and-controls.md)
