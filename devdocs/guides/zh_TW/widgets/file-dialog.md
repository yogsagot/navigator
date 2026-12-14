<!-- source: f2df04e013b9 -->
# FileDialog

一個完整的對話方塊，用來指定檔名，可以輸入，也可以從所在目錄中挑選：DOS Navigator 的 `TFileDialog`。它包含一個帶歷程記錄的名稱輸入列、一個列出目錄的 [FileList](file-list.md) 和一個列出檔案的 FileList、一個資訊窗格，以及 OK、Cancel 和 Help 按鈕。執行它，它會以完整路徑或 `None` 作答。

![檔案對話方塊列出一本書的目錄，游標在「notes.md」上](../../en/widgets/shots/file-dialog.svg)

## 在標記中

`FileDialog` 本身就是一個標記元件，所以形狀相同的對話方塊就是一份衍生自它的文件。它的子控制項保留各自的 id：`target`（名稱 [Field](field.md)）、`dirs` 和 `files`（兩個清單）、`info`（窗格），以及 `pick`、`abandon` 和 `helper`（按鈕）。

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

這個範例建立了自己的目錄，讓圖片在任何地方都相同。實際程式會指定一個真實的目錄：

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` 要在任務中 await，絕不在處理常式內：處理常式以 `self.spawn(open_file(app))` 啟動它（原因見 [Dialog](dialog.md)）。

OK 的作用取決於名稱輸入列的內容，以所列出的目錄為基準解讀：

- 萬用字元（`*.txt`）會以它篩選列出目錄，對話方塊保持開啟；
- 目錄會被列出，對話方塊保持開啟；
- 位於現有目錄中的名稱會以該路徑關閉對話方塊；
- 其他任何內容都會回報錯誤，需要重新輸入。

擁有鍵盤的那個清單會在游標移動時，把它的項目放進名稱輸入列和資訊窗格。完整路徑會記錄在 `history_id` 歷程記錄中，因此輸入列的 `▐↓▌` 會展開以前開啟過的檔案。

## 建構函式

| 關鍵字 | 預設值 | 說明 |
|---|---|---|
| `title` | `"Open file"` | 框線上的標題。 |
| `label` | `"~N~ame"` | 名稱輸入列的名稱。 |
| `history_id` | `""` | 記錄完整路徑的歷程記錄；輸入列的 `▐↓▌` 會展開它。 |
| `directory` | 目前目錄 | 最先列出的目錄。 |
| `wildcard` | `"*"` | 列出哪些檔案。 |
| `hidden` | `False` | 是否列出以點號開頭的名稱。 |
| `ok_text` | `"O~K~"` | OK 按鈕的標題（*開啟*、*儲存*）。 |
| `unlisted` | `None` | 此對話方塊無法列出的位置（另一個程式的磁碟機）：清單保持空白，輸入列依輸入內容作答。 |

建構之後，`directory` 和 `wildcard` 就是所列出的內容，而 `file_name()` 是輸入列內容的完整路徑。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Enter，或在清單中按兩下 | OK |
| Tab、Shift+Tab | 下一個或上一個控制項；空的*檔案*清單會被略過 |
| Left、Right | 上一個或下一個控制項，名稱輸入列擁有鍵盤時除外 |
| 在名稱輸入列中按 Down | 展開它的歷程記錄 |
| 在清單中輸入 | 在其中搜尋（[FileList](file-list.md)） |
| F1、Help | `Help` 命令，交由應用程式處理 |

## 另請參閱

- [程式庫參考中的 `FileDialog`](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md)、[HistoryList](history-list.md)、[Dialog](dialog.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
