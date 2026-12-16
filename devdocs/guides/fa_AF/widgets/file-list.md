<!-- source: cef12f25ee01 -->
# FileList

یکی از فهرست‌های یک کادر گفتگوی فایل، فهرست فایل‌ها یا فهرست پوشه‌های آن: `TFileList` و `TDirectoryList` در DOS Navigator. این یک [ListViewer](list-viewer.md) از رکوردهای `FileItem` است، نام هر پوشه با `/` پایان می‌یابد، و تایپ کردن در آن جستجو می‌کند. کنار آن `FileInfoPane` می‌آید، دو خط زیر فهرست‌های یک کادر گفتگوی فایل که می‌گویند فهرست‌ها کجا هستند و مکان‌نما روی چیست.

![پوشه‌ها و فایل‌ها در دو فهرست، و قاب اطلاعات زیر آن‌ها که "notes.md" را شرح می‌دهد](../../en/widgets/shots/file-list.svg)

## در نشانه‌گذاری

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

فهرست‌ها از Python با `show(items)` پر می‌شوند، که از بالا فهرست می‌کند و جستجو را از نو آغاز می‌کند. Enter یا دوبار کلیک رویداد `ChosenEvent` را با آن مورد می‌فرستد، که به صورت `on_files_chosen` و `on_dirs_chosen` به نیمهٔ Python می‌رسد. قاب اطلاعات هر آنچه برنامه در `item` آن بگذارد را دنبال می‌کند. [FileDialog](file-dialog.md) همهٔ این‌ها است که به هم وصل شده‌اند.

## در Python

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

یک برنامه معمولاً یک پوشهٔ واقعی را با `scan(directory, wildcard, hidden)` می‌خواند، که هر دو نیمه را پاسخ می‌دهد: فایل‌هایی که با نقاب (wildcard) جور می‌آیند، به ترتیب نام، و پوشه‌ها با `..` در آغاز. این تابع منتظر دیسک می‌ماند، پس آن را در یک رشته بخوانید، همان‌گونه که `FileDialog` از راه [`Background`](../../../reference/navml/background.md#background) می‌کند:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `items` | `[]` | `FileItem`های فهرست‌شده؛ آن را با `show()` پر کنید. |
| `search` | `""` | آنچه برای جستجو در فهرست تایپ شده است. |
| `framed`, `cursor`, `page_keys` | | همانند آن‌ها در [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` چیزی است که یک فهرست نگه می‌دارد و قاب اطلاعات نشان می‌دهد.

`FileInfoPane`:

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `path` | `""` | خط نخست: پوشه و نقاب فهرست‌شده. |
| `item` | `None` | مدخلی که در خط دوم شرح داده می‌شود: نام، اندازه یا *پوشه*، تاریخ. |
| `name_width` | `12` | پهنای ستون نام: درازترین نام فهرست‌شده، دست‌کم دوازده. |

این‌که قاب اطلاعات تاریخ را چگونه می‌نویسد `FileInfoPane.stamp` است، تابعی از ثانیه‌ها (`DD-MM-YY HH:MM` مگر این‌که برنامه آن را روی کلاس جایگزین کند).

## رویدادها و کلیدها

| کلید | کار آن |
|---|---|
| تایپ کردن | رفتن به نخستین مدخلی که چنین آغاز می‌شود، با حروف بزرگ یا کوچک؛ حرفی که هیچ مدخلی با آن آغاز نمی‌شود نادیده گرفته می‌شود |
| Backspace | پس گرفتن آخرین حرف جستجوشده |
| Up, Down, PgUp, PgDn, Home, End | جابه‌جایی، مانند یک فهرست، و آغاز دوبارهٔ جستجو |
| Enter، دوبار کلیک | فرستادن `ChosenEvent(item)` (`on_chosen`، یا `on_<id>_chosen` روی والد) |

## همچنین ببینید

- [`FileList` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md)، [ListViewer](list-viewer.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
