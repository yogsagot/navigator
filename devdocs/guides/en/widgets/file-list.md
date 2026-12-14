# FileList

One of a file dialog's lists, its files or its directories: DOS Navigator's `TFileList` and `TDirectoryList`. It is a
[ListViewer](list-viewer.md) of `FileItem` records, a directory's name ending in `/`, and typing searches it. Beside it
goes `FileInfoPane`, the two lines under a file dialog's lists saying where they are and what the cursor is on.

![Directories and files in two lists, the info pane under them describing "notes.md"](shots/file-list.svg)

## In markup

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

The lists are filled from Python with `show(items)`, which lists from the top and starts a search afresh. Enter or a
double click emits `ChosenEvent` with the item, reaching the Python half as `on_files_chosen` and `on_dirs_chosen`.
The pane follows whatever the program puts in its `item`. [FileDialog](file-dialog.md) is all of this wired up.

## In Python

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

A program usually reads a real directory with `scan(directory, wildcard, hidden)`, which answers both halves: the
files matching the wildcard, by name, and the directories with `..` first. It waits on the disk, so read it on a
thread, as `FileDialog` does through [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `items` | `[]` | The `FileItem`s listed; fill it with `show()`. |
| `search` | `""` | What has been typed to search the list. |
| `framed`, `cursor`, `page_keys` | | As [ListViewer](list-viewer.md)'s. |

`FileItem(name, is_dir, size=0, mtime=0.0)` is what a list holds and the pane shows.

`FileInfoPane`:

| Property | Default | What it is |
|---|---|---|
| `path` | `""` | The first line: the directory and wildcard listed. |
| `item` | `None` | The entry described on the second line: name, size or *Directory*, date. |
| `name_width` | `12` | The name column's width: the longest name listed, at least twelve. |

How the pane writes a date is `FileInfoPane.stamp`, a function of the seconds (`DD-MM-YY HH:MM` unless the
application replaces it on the class).

## Events and keys

| Key | What it does |
|---|---|
| Typing | Move to the first entry that begins so, in either case; a letter nothing begins is ignored |
| Backspace | Take back the last letter searched |
| Up, Down, PgUp, PgDn, Home, End | Move, as in a list, and start the search afresh |
| Enter, a double click | Emit `ChosenEvent(item)` (`on_chosen`, or `on_<id>_chosen` on the parent) |

## See also

- [`FileList` in the reference](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
