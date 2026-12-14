<!-- source: f2df04e013b9 -->
# FileDialog

ファイルに名前を付けるための完全なダイアログで、名前は入力するか、ファイルのあるディレクトリから選びます。DOS Navigator の `TFileDialog` にあたります。履歴付きの名前の行、ディレクトリの [FileList](file-list.md) とファイルの FileList、情報ペイン、そして OK、Cancel、Help のボタンからなります。実行するとフルパスか `None` を返します。

![本のディレクトリを一覧し、カーソルが "notes.md" にあるファイルダイアログ](../../en/widgets/shots/file-dialog.svg)

## マークアップで

`FileDialog` 自体がマークアップのコンポーネントなので、同じ形のダイアログはそれから派生するドキュメントとして書けます。子は id を保ちます。`target` (名前の [Field](field.md))、`dirs` と `files` (リスト)、`info` (ペイン)、そして `pick`、`abandon`、`helper` (ボタン) です。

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

## Python で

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

この例は画像がどこでも同じになるよう、独自のディレクトリを作っています。プログラムでは実際のディレクトリを指定します。

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` はタスクから await し、ハンドラの中では決して await しません。ハンドラは `self.spawn(open_file(app))` でそれを開始します (理由は [Dialog](dialog.md) で説明しています)。

OK で何が起こるかは、名前の行の内容を、一覧中のディレクトリからの相対で読んだ結果によります。

- ワイルドカード (`*.txt`) なら、それを通してディレクトリを一覧し、ダイアログは開いたままです。
- ディレクトリなら、それを一覧し、ダイアログは開いたままです。
- 存在するディレクトリの中の名前なら、そのパスでダイアログを閉じます。
- それ以外はエラーとして報告され、行を入力し直すことになります。

キーボードのあるリストは、カーソルが動くたびにその項目を名前の行と情報ペインに入れます。フルパスは `history_id` の履歴に記録されるので、行の `▐↓▌` で以前に開いたファイルが表示されます。

## コンストラクタ

| キーワード | 既定値 | 説明 |
|---|---|---|
| `title` | `"Open file"` | 枠のタイトル。 |
| `label` | `"~N~ame"` | 名前の行のラベル。 |
| `history_id` | `""` | フルパスを記録する履歴。行の `▐↓▌` でそれを開く。 |
| `directory` | カレントディレクトリ | 最初に一覧するディレクトリ。 |
| `wildcard` | `"*"` | 一覧するファイル。 |
| `hidden` | `False` | ドットで始まる名前を一覧するかどうか。 |
| `ok_text` | `"O~K~"` | OK ボタンのキャプション (*開く*、*保存*)。 |
| `unlisted` | `None` | このダイアログが一覧できない場所 (別のプログラムのドライブ)。リストは空のままで、行は入力されたとおりに答えになる。 |

構築後は、`directory` と `wildcard` が一覧しているものを表し、`file_name()` は行の内容をフルパスにしたものです。

## キー

| キー | 動作 |
|---|---|
| Enter、またはリストでのダブルクリック | OK |
| Tab, Shift+Tab | 次または前のコントロール。空の *ファイル* リストは飛ばす |
| Left, Right | 前または次のコントロール。ただし名前の行にキーボードがある間は除く |
| 名前の行で Down | その履歴を開く |
| リストでの入力 | リストを検索する ([FileList](file-list.md)) |
| F1、Help | `Help` コマンド。アプリケーションが処理する |

## 関連項目

- [ライブラリリファレンスの `FileDialog`](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
