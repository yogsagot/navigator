<!-- source: cef12f25ee01 -->
# FileList

فائل ڈائیلاگ باکس کی فہرستوں میں سے ایک، اس کی فائلیں یا اس کی ڈائریکٹریاں: DOS Navigator کے `TFileList` اور `TDirectoryList`۔ یہ `FileItem` ریکارڈز کا ایک [ListViewer](list-viewer.md) ہے، ڈائریکٹری کا نام `/` پر ختم ہوتا ہے، اور ٹائپ کرنے سے اس میں تلاش ہوتی ہے۔ اس کے ساتھ `FileInfoPane` آتا ہے، فائل ڈائیلاگ باکس کی فہرستوں کے نیچے کی دو لائنیں جو بتاتی ہیں کہ فہرستیں کہاں ہیں اور کرسر کس چیز پر ہے۔

![دو فہرستوں میں ڈائریکٹریاں اور فائلیں، ان کے نیچے معلوماتی پین "notes.md" کو بیان کرتا ہوا](../../en/widgets/shots/file-list.svg)

## مارک اپ میں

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

فہرستیں Python سے `show(items)` کے ذریعے بھری جاتی ہیں، جو اوپر سے فہرست بناتا ہے اور تلاش نئے سرے سے شروع کرتا ہے۔ Enter یا ڈبل کلک آئٹم کے ساتھ `ChosenEvent` بھیجتا ہے، جو Python والے نصف تک `on_files_chosen` اور `on_dirs_chosen` کی صورت میں پہنچتا ہے۔ پین اس چیز کی پیروی کرتا ہے جو پروگرام اس کے `item` میں رکھے۔ [FileDialog](file-dialog.md) یہ سب کچھ آپس میں جوڑا ہوا ہے۔

## Python میں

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

پروگرام عموماً اصل ڈائریکٹری کو `scan(directory, wildcard, hidden)` سے پڑھتا ہے، جو دونوں حصے لوٹاتا ہے: وائلڈ کارڈ سے ملتی فائلیں، نام کے لحاظ سے، اور ڈائریکٹریاں، `..` سب سے پہلے۔ یہ ڈسک کا انتظار کرتا ہے، اس لیے اسے ایک تھریڈ پر پڑھیں، جیسے `FileDialog` [`Background`](../../../reference/navml/background.md#background) کے ذریعے کرتا ہے:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `items` | `[]` | فہرست میں درج `FileItem`؛ اسے `show()` سے بھریں۔ |
| `search` | `""` | فہرست میں تلاش کے لیے جو ٹائپ کیا گیا ہے۔ |
| `framed`, `cursor`, `page_keys` | | جیسے [ListViewer](list-viewer.md) کی۔ |

`FileItem(name, is_dir, size=0, mtime=0.0)` وہ ہے جو فہرست رکھتی ہے اور پین دکھاتا ہے۔

`FileInfoPane`:

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `path` | `""` | پہلی لائن: فہرست میں دکھائی گئی ڈائریکٹری اور وائلڈ کارڈ۔ |
| `item` | `None` | دوسری لائن پر بیان کیا گیا آئٹم: نام، سائز یا *ڈائریکٹری*، تاریخ۔ |
| `name_width` | `12` | نام والے کالم کی چوڑائی: فہرست کا سب سے لمبا نام، کم از کم بارہ۔ |

پین تاریخ کیسے لکھتا ہے، یہ `FileInfoPane.stamp` ہے، سیکنڈز کا ایک فنکشن (`DD-MM-YY HH:MM`، جب تک ایپلیکیشن اسے کلاس پر بدل نہ دے)۔

## ایونٹس اور کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| ٹائپ کرنا | اس پہلے آئٹم پر جاتا ہے جو اسی طرح شروع ہو، چھوٹے بڑے حروف کا فرق کیے بغیر؛ ایسا حرف جس سے کچھ شروع نہ ہو نظر انداز ہوتا ہے |
| Backspace | تلاش کیا گیا آخری حرف واپس لیتی ہے |
| Up، Down، PgUp، PgDn، Home، End | فہرست کی طرح حرکت کرتی ہیں، اور تلاش نئے سرے سے شروع کرتی ہیں |
| Enter، ڈبل کلک | `ChosenEvent(item)` بھیجتے ہیں (`on_chosen`، یا پیرنٹ پر `on_<id>_chosen`) |

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `FileList`](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md)، [ListViewer](list-viewer.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
