<!-- source: f2df04e013b9 -->
# FileDialog

مربع حوار كامل لتسمية ملف، يُكتب اسمه أو يُنتقى من الدليل الذي هو فيه: `TFileDialog` في DOS Navigator. فيه سطر للاسم مع سجلّ، و[FileList](file-list.md) للأدلة وأخرى للملفات، ولوحة معلومات، وأزرار موافق وإلغاء ومساعدة. شغّله فيُجيب بالمسار الكامل، أو بـ `None`.

![مربع حوار الملفات يسرد دليل كتاب والمؤشر على "notes.md"](../../en/widgets/shots/file-dialog.svg)

## في الترميز

`FileDialog` مكوّن ترميز بنفسه، فمربع حوار بالشكل نفسه هو مستند مشتق منه. يحتفظ أبناؤه بمعرّفاتهم: `target` (حقل الاسم [Field](field.md))، و`dirs` و`files` (القائمتان)، و`info` (اللوحة)، و`pick` و`abandon` و`helper` (الأزرار).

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

## في Python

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

ينشئ المثال دليلا خاصا به لتكون الصورة واحدة في كل مكان. أما البرنامج فيسمّي دليلا حقيقيا:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

يُنتظر `execute` من مهمة، ولا يُنتظر أبدا داخل معالج: يبدؤه المعالج بـ `self.spawn(open_file(app))` (يشرح [Dialog](dialog.md) السبب).

ما يفعله زر موافق يتوقف على ما في سطر الاسم، مقروءا نسبةً إلى الدليل المسرود:

- حرف بدل (`*.txt`) يسرد الدليل من خلاله، ويبقى مربع الحوار مفتوحا؛
- الدليل يُسرد، ويبقى مربع الحوار مفتوحا؛
- اسم في دليل موجود يغلق مربع الحوار بذلك المسار؛
- أي شيء آخر يُبلَّغ عنه، ويجب كتابة السطر ثانية.

أي القائمتين كانت لوحة المفاتيح فيها تضع مدخلها في سطر الاسم وفي لوحة المعلومات كلما تحرك المؤشر. يُسجَّل المسار الكامل في سجلّ `history_id`، فيُسقط الزر `▐↓▌` في السطر الملفات التي فُتحت من قبل.

## المنشئ

| الوسيط المسمّى | القيمة الافتراضية | ما هو |
|---|---|---|
| `title` | `"Open file"` | عنوان الإطار. |
| `label` | `"~N~ame"` | ما يُسمّى به سطر الاسم. |
| `history_id` | `""` | السجلّ الذي يُسجَّل فيه المسار الكامل؛ يُسقطه الزر `▐↓▌` في السطر. |
| `directory` | الدليل الحالي | الدليل الذي يُسرد أولا. |
| `wildcard` | `"*"` | أي الملفات تُسرد. |
| `hidden` | `False` | هل تُسرد الأسماء التي تبدأ بنقطة. |
| `ok_text` | `"O~K~"` | تسمية زر موافق (*فتح*، *حفظ*). |
| `unlisted` | `None` | مكان لا يستطيع مربع الحوار هذا أن يسرده (قرص برنامج آخر): تبقى القائمتان فارغتين، ويُجاب بالسطر كما كُتب. |

بعد الإنشاء، `directory` و`wildcard` هما ما يُسرد، و`file_name()` هو السطر مسارا كاملا.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Enter، أو نقر مزدوج في قائمة | موافق |
| Tab، Shift+Tab | عنصر التحكم التالي أو السابق؛ وتُتخطّى قائمة *ملفات* الفارغة |
| Left، Right | عنصر التحكم السابق أو التالي، إلا حين تكون لوحة المفاتيح في سطر الاسم |
| Down في سطر الاسم | إسقاط سجلّه |
| الكتابة في قائمة | البحث فيها ([FileList](file-list.md)) |
| F1، مساعدة | الأمر `Help`، ليعالجه التطبيق |

## انظر أيضا

- [`FileDialog` في مرجع المكتبة](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md)، [HistoryList](history-list.md)، [Dialog](dialog.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
