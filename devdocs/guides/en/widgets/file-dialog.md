# FileDialog

A whole dialog for naming a file, typed or picked from the directory it is in: DOS Navigator's `TFileDialog`. It is
a name line with a history, a [FileList](file-list.md) of directories and one of files, an info pane, and OK,
Cancel and Help. Run it and it answers the full path, or `None`.

![The file dialog listing a book's directory, the cursor on "notes.md"](shots/file-dialog.svg)

## In markup

`FileDialog` is a markup component itself, so a dialog of the same shape is a document deriving from it. Its
children keep their ids: `target` (the name [Field](field.md)), `dirs` and `files` (the lists), `info` (the pane),
and `pick`, `abandon` and `helper` (the buttons).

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

## In Python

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

The example makes a directory of its own so that the picture is the same everywhere. A program names a real one:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` is awaited from a task, never inside a handler: a handler starts it with `self.spawn(open_file(app))`
([Dialog](dialog.md) explains why).

What OK does depends on what the name line says, read relative to the directory listed:

- a wildcard (`*.txt`) lists the directory through it, and the dialog stays up;
- a directory is listed, and the dialog stays up;
- a name in a directory that exists closes the dialog with that path;
- anything else is reported, and the line is to be typed again.

Whichever list has the keyboard puts its entry in the name line and the info pane as the cursor moves. The full path
is recorded in the `history_id` history, so the line's `▐↓▌` drops the files opened before.

## Constructor

| Keyword | Default | What it is |
|---|---|---|
| `title` | `"Open file"` | The frame's title. |
| `label` | `"~N~ame"` | What the name line is called. |
| `history_id` | `""` | The history the full path is recorded in; the line's `▐↓▌` drops it. |
| `directory` | the current one | The directory listed first. |
| `wildcard` | `"*"` | Which files are listed. |
| `hidden` | `False` | Whether names starting with a dot are listed. |
| `ok_text` | `"O~K~"` | The OK button's caption (*Open*, *Save*). |
| `unlisted` | `None` | A place this dialog cannot list (another program's drive): the lists stay empty, and the line is answered as typed. |

After construction, `directory` and `wildcard` are what is listed and `file_name()` is the line as a full path.

## Keys

| Key | What it does |
|---|---|
| Enter, or a double click in a list | OK |
| Tab, Shift+Tab | The next or previous control; an empty *Files* list is skipped |
| Left, Right | The previous or next control, except while the name line has the keyboard |
| Down in the name line | Drop its history |
| Typing in a list | Search it ([FileList](file-list.md)) |
| F1, Help | The `Help` command, for the application to handle |

## See also

- [`FileDialog` in the reference](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
