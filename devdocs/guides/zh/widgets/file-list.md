<!-- source: cef12f25ee01 -->
# FileList

文件对话框中的一个列表，列出它的文件或它的目录：即 DOS Navigator 的 `TFileList` 和 `TDirectoryList`。它是一个由 `FileItem` 记录组成的 [ListViewer](list-viewer.md)，目录名以 `/` 结尾，输入文字即可在其中搜索。与它配套的是 `FileInfoPane`，即文件对话框列表下方的两行，说明列表所在的位置以及光标所在的条目。

![两个列表中的目录和文件，下方的信息窗格描述 "notes.md"](../../en/widgets/shots/file-list.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileList
from navml.widgets.dialog.label import Label

#: Pick a file from one directory.
PickDialog(Dialog):
    modal_width: 50
    modal_height: 16
    title: "Pick a file"

    Label:
        x: 2
        y: 2
        width: dirs.width
        text: "~D~irectories"
        link: dirs

    FileList:
        id: dirs
        framed: False
        x: 3
        y: 3
        width: 14
        height: 6

    Label:
        x: 19
        y: 2
        width: files.width
        text: "~F~iles"
        link: files

    FileList:
        id: files
        framed: False
        x: 20
        y: 3
        height: 6
        anchors:
            right: 3

    FileInfoPane:
        id: info
        y: 9
        height: 2
        anchors:
            left: 1
            right: 1
```

列表从 Python 中用 `show(items)` 填充，它从顶部开始列出，并重新开始搜索。Enter 或双击会发出带有该条目的 `ChosenEvent`，以 `on_files_chosen` 和 `on_dirs_chosen` 到达 Python 一半。窗格跟随程序放入其 `item` 的内容。[FileDialog](file-dialog.md) 就是把这一切连接好的结果。

## 在 Python 中

<!-- shot: 54x18 -->
```python
import time

from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileItem, FileList
from navml.widgets.dialog.label import Label

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> Dialog:
    dialog = Dialog(title="Pick a file", modal_width=50, modal_height=16)
    dirs = FileList(parent=dialog, x=3, y=3, width=14, height=6, framed=False)
    files = FileList(parent=dialog, x=20, y=3, width=27, height=6, framed=False)
    Label(parent=dialog, x=2, y=2, width=14, text="~D~irectories", link=dirs)
    Label(parent=dialog, x=19, y=2, width=27, text="~F~iles", link=files)
    info = FileInfoPane(parent=dialog, x=1, y=9, width=48, height=2)

    dirs.show([FileItem("..", True, 0, WHEN), FileItem("drafts", True, 0, WHEN), FileItem("images", True, 0, WHEN)])
    files.show([
        FileItem("chapter-1.md", False, 18_204, WHEN),
        FileItem("chapter-2.md", False, 21_977, WHEN),
        FileItem("notes.md", False, 3_412, WHEN),
        FileItem("outline.txt", False, 960, WHEN),
    ])
    files.cursor = 2
    info.path = "/home/ann/book/*"
    info.item = files.selected
    return dialog
```

程序通常用 `scan(directory, wildcard, hidden)` 读取一个真实目录，它返回两部分：按名称排列的匹配通配符的文件，以及以 `..` 开头的目录。它要等待磁盘，所以要在线程中读取，就像 `FileDialog` 通过 [`Background`](../../../reference/navml/background.md#background) 所做的那样：

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `items` | `[]` | 列出的 `FileItem`；用 `show()` 填充。 |
| `search` | `""` | 为在列表中搜索而输入的内容。 |
| `framed`、`cursor`、`page_keys` | | 与 [ListViewer](list-viewer.md) 的相同。 |

`FileItem(name, is_dir, size=0, mtime=0.0)` 是列表保存、窗格显示的内容。

`FileInfoPane`：

| 属性 | 默认值 | 说明 |
|---|---|---|
| `path` | `""` | 第一行：列出的目录和通配符。 |
| `item` | `None` | 第二行描述的条目：名称、大小或*目录*、日期。 |
| `name_width` | `12` | 名称列的宽度：列出的最长名称，至少十二。 |

窗格如何书写日期由 `FileInfoPane.stamp` 决定，它是一个以秒数为参数的函数（除非应用程序在类上替换它，否则为 `DD-MM-YY HH:MM`）。

## 事件和按键

| 按键 | 作用 |
|---|---|
| 输入文字 | 移到第一个以此开头的条目，不区分大小写；没有条目以之开头的字母被忽略 |
| Backspace | 撤回搜索的最后一个字母 |
| Up, Down, PgUp, PgDn, Home, End | 像在列表中一样移动，并重新开始搜索 |
| Enter、双击 | 发出 `ChosenEvent(item)`（`on_chosen`，或父控件上的 `on_<id>_chosen`） |

## 另请参阅

- [库参考中的 `FileList`](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md)、[ListViewer](list-viewer.md)
- [对话框和控件](../09-dialogs-and-controls.md)
