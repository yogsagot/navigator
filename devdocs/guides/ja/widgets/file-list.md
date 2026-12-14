<!-- source: cef12f25ee01 -->
# FileList

ファイルダイアログのリストの 1 つで、ファイルまたはディレクトリを並べます。DOS Navigator の `TFileList` と `TDirectoryList` にあたります。`FileItem` レコードの [ListViewer](list-viewer.md) で、ディレクトリの名前は `/` で終わり、文字を入力するとリストを検索します。その横には `FileInfoPane` を置きます。ファイルダイアログのリストの下にある 2 行で、どこを表示しているか、カーソルが何の上にあるかを示します。

![2 つのリストに並んだディレクトリとファイル。その下の情報ペインが "notes.md" を説明している](../../en/widgets/shots/file-list.svg)

## マークアップで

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

リストは Python から `show(items)` で埋めます。これは先頭から表示し、検索を新しくやり直します。Enter またはダブルクリックは項目を付けて `ChosenEvent` を発行し、Python の半分には `on_files_chosen` と `on_dirs_chosen` として届きます。ペインは、プログラムが `item` に入れたものに従います。[FileDialog](file-dialog.md) は、これらすべてをつないだものです。

## Python で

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

プログラムはふつう、実際のディレクトリを `scan(directory, wildcard, hidden)` で読みます。これは両方の半分を答えます。ワイルドカードに一致するファイルを名前順に、ディレクトリを `..` を先頭にして返します。ディスクを待つので、`FileDialog` が [`Background`](../../../reference/navml/background.md#background) を通して行うように、スレッドで読んでください。

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `items` | `[]` | 表示する `FileItem`。`show()` で埋める。 |
| `search` | `""` | リストを検索するために入力されたもの。 |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md) のものと同じ。 |

`FileItem(name, is_dir, size=0, mtime=0.0)` は、リストが保持し、ペインが表示するものです。

`FileInfoPane`:

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `path` | `""` | 1 行目: 表示しているディレクトリとワイルドカード。 |
| `item` | `None` | 2 行目で説明する項目: 名前、サイズまたは *ディレクトリ*、日付。 |
| `name_width` | `12` | 名前の列の幅: 表示している最も長い名前。最低 12。 |

ペインが日付をどう書くかは `FileInfoPane.stamp` で決まります。秒数を受け取る関数です (アプリケーションがクラス上で置き換えない限り `DD-MM-YY HH:MM`)。

## イベントとキー

| キー | 動作 |
|---|---|
| 文字の入力 | そのように始まる最初の項目へ移る。大文字と小文字は区別しない。どの項目も始まらない文字は無視する |
| Backspace | 最後に検索した文字を取り消す |
| Up, Down, PgUp, PgDn, Home, End | リストと同じように移動し、検索を新しくやり直す |
| Enter、ダブルクリック | `ChosenEvent(item)` を発行する (`on_chosen`、または親の `on_<id>_chosen`) |

## 関連項目

- [ライブラリリファレンスの `FileList`](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
