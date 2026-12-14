<!-- source: f2df04e013b9 -->
# FileDialog

فائل کا نام دینے کے لیے ایک پورا ڈائیلاگ باکس، جس میں نام ٹائپ کیا جائے یا اسی ڈائریکٹری سے چنا جائے جس میں وہ ہے: DOS Navigator کا `TFileDialog`۔ یہ تاریخچے والی ایک نام کی لائن، ڈائریکٹریوں کی ایک [FileList](file-list.md) اور فائلوں کی ایک، ایک معلوماتی خانہ، اور OK، *منسوخ* اور *مدد* بٹن ہے۔ اسے چلائیں تو یہ پورا پاتھ لوٹاتا ہے، یا `None`۔

![فائل ڈائیلاگ باکس جو ایک کتاب کی ڈائریکٹری دکھا رہا ہے، کرسر "notes.md" پر](../../en/widgets/shots/file-dialog.svg)

## مارک اپ میں

`FileDialog` خود ایک مارک اپ کمپوننٹ ہے، اس لیے اسی شکل کا ڈائیلاگ باکس ایک دستاویز ہے جو اس سے ماخوذ ہو۔ اس کے چائلڈز اپنی ids رکھتے ہیں: `target` (نام کی [Field](field.md))، `dirs` اور `files` (فہرستیں)، `info` (خانہ)، اور `pick`، `abandon` اور `helper` (بٹن)۔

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

## Python میں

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

مثال اپنی ایک ڈائریکٹری بناتی ہے تاکہ تصویر ہر جگہ ایک جیسی ہو۔ کوئی پروگرام اصل ڈائریکٹری کا نام دیتا ہے:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` کو کسی ٹاسک سے await کیا جاتا ہے، کبھی ہینڈلر کے اندر نہیں: ہینڈلر اسے `self.spawn(open_file(app))` سے شروع کرتا ہے ([Dialog](dialog.md) بتاتا ہے کیوں)۔

OK کیا کرتا ہے، یہ اس پر منحصر ہے کہ نام کی لائن میں کیا لکھا ہے، جسے دکھائی گئی ڈائریکٹری کے نسبت سے پڑھا جاتا ہے:

- وائلڈ کارڈ (`*.txt`) ڈائریکٹری کو اس کے ذریعے دکھاتا ہے، اور ڈائیلاگ باکس کھلا رہتا ہے؛
- ڈائریکٹری دکھائی جاتی ہے، اور ڈائیلاگ باکس کھلا رہتا ہے؛
- کسی موجود ڈائریکٹری میں ایک نام ڈائیلاگ باکس کو اسی پاتھ کے ساتھ بند کر دیتا ہے؛
- باقی کسی بھی چیز کی اطلاع دی جاتی ہے، اور لائن دوبارہ ٹائپ کرنی ہوتی ہے۔

جس فہرست کے پاس کی بورڈ ہو، کرسر کے حرکت کرنے پر وہ اپنا آئٹم نام کی لائن اور معلوماتی خانے میں ڈالتی ہے۔ پورا پاتھ `history_id` والے تاریخچے میں درج ہوتا ہے، اس لیے لائن کا `▐↓▌` پہلے کھولی گئی فائلوں کی فہرست کھولتا ہے۔

## کنسٹرکٹر

| کی ورڈ | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `title` | `"Open file"` | فریم کا عنوان۔ |
| `label` | `"~N~ame"` | نام کی لائن کا کیپشن۔ |
| `history_id` | `""` | وہ تاریخچہ جس میں پورا پاتھ درج ہوتا ہے؛ لائن کا `▐↓▌` اسے کھولتا ہے۔ |
| `directory` | موجودہ ڈائریکٹری | پہلے دکھائی جانے والی ڈائریکٹری۔ |
| `wildcard` | `"*"` | کون سی فائلیں دکھائی جاتی ہیں۔ |
| `hidden` | `False` | کیا نقطے سے شروع ہونے والے نام دکھائے جاتے ہیں۔ |
| `ok_text` | `"O~K~"` | OK بٹن کا کیپشن (*کھولیں*، *محفوظ*)۔ |
| `unlisted` | `None` | ایسی جگہ جسے یہ ڈائیلاگ باکس دکھا نہیں سکتا (کسی دوسرے پروگرام کی ڈرائیو): فہرستیں خالی رہتی ہیں، اور لائن جیسی ٹائپ کی گئی ویسی ہی جواب میں دی جاتی ہے۔ |

بننے کے بعد، `directory` اور `wildcard` وہ ہیں جو دکھایا جا رہا ہے اور `file_name()` لائن کو پورے پاتھ کے طور پر دیتا ہے۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Enter، یا کسی فہرست میں ڈبل کلک | OK |
| Tab، Shift+Tab | اگلا یا پچھلا کنٹرول؛ خالی *فائلیں* فہرست چھوڑ دی جاتی ہے |
| Left، Right | پچھلا یا اگلا کنٹرول، سوائے جب نام کی لائن کے پاس کی بورڈ ہو |
| نام کی لائن میں Down | اس کا تاریخچہ کھولنا |
| کسی فہرست میں ٹائپ کرنا | اس میں تلاش کرنا ([FileList](file-list.md)) |
| F1، مدد | `Help` کمانڈ، جسے ایپلیکیشن سنبھالتی ہے |

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `FileDialog`](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md)، [HistoryList](history-list.md)، [Dialog](dialog.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
