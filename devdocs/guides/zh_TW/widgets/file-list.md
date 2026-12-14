<!-- source: cef12f25ee01 -->
# FileList

檔案對話方塊的其中一個清單，列出它的檔案或目錄：即 DOS Navigator 的 `TFileList` 與 `TDirectoryList`。它是由 `FileItem` 記錄組成的 [ListViewer](list-viewer.md)，目錄名稱以 `/` 結尾，打字即可在其中搜尋。它旁邊放的是 `FileInfoPane`，也就是檔案對話方塊清單下方的兩行，說明清單位於何處、游標停在哪個項目上。

![兩個清單中的目錄與檔案，下方的資訊窗格描述「notes.md」](../../en/widgets/shots/file-list.svg)

## 在標記中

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

清單從 Python 用 `show(items)` 填入，它會從頂端開始列出，並重新開始搜尋。Enter 或按兩下會發出帶有該項目的 `ChosenEvent`，在 Python 那一半以 `on_files_chosen` 與 `on_dirs_chosen` 收到。窗格會跟著程式放入其 `item` 的內容。[FileDialog](file-dialog.md) 就是把這些全部接好的結果。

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

程式通常用 `scan(directory, wildcard, hidden)` 讀取真正的目錄，它會傳回兩半：符合萬用字元的檔案（依名稱排序），以及目錄（`..` 在最前面）。它會等待磁碟，所以要在執行緒上讀取，就像 `FileDialog` 透過 [`Background`](../../../reference/navml/background.md#background) 所做的：

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `items` | `[]` | 列出的 `FileItem`；用 `show()` 填入。 |
| `search` | `""` | 為搜尋清單而輸入的文字。 |
| `framed`, `cursor`, `page_keys` | | 與 [ListViewer](list-viewer.md) 的相同。 |

`FileItem(name, is_dir, size=0, mtime=0.0)` 是清單所存放、窗格所顯示的內容。

`FileInfoPane`：

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `path` | `""` | 第一行：列出的目錄與萬用字元。 |
| `item` | `None` | 第二行所描述的項目：名稱、大小或 *目錄*、日期。 |
| `name_width` | `12` | 名稱欄的寬度：列出的最長名稱，至少十二。 |

窗格寫出日期的方式是 `FileInfoPane.stamp`，一個以秒數為引數的函式（除非應用程式在類別上取代它，否則為 `DD-MM-YY HH:MM`）。

## 事件與按鍵

| 按鍵 | 作用 |
|---|---|
| 打字 | 移到第一個以此開頭的項目，不分大小寫；沒有任何項目以之開頭的字母會被忽略 |
| Backspace | 收回最後一個搜尋的字母 |
| Up, Down, PgUp, PgDn, Home, End | 像在清單中一樣移動，並重新開始搜尋 |
| Enter、按兩下 | 發出 `ChosenEvent(item)`（`on_chosen`，或在父項上的 `on_<id>_chosen`） |

## 另請參閱

- [程式庫參考中的 `FileList`](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
