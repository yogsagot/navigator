<!-- source: f2df04e013b9 -->
# FileDialog

یک کادر گفتگوی کامل برای نام دادن به یک فایل، تایپ‌شده یا برگزیده از پوشه‌ای که در آن است: `TFileDialog` در DOS Navigator. این کادر از یک خط نام با تاریخچه، یک [FileList](file-list.md) از پوشه‌ها و یکی از فایل‌ها، یک قاب اطلاعات، و دکمه‌های OK، Cancel و Help تشکیل شده است. اجرایش کنید تا مسیر کامل یا `None` را برگرداند.

![کادر گفتگوی فایل که پوشهٔ یک کتاب را فهرست می‌کند و مکان‌نما روی "notes.md" است](../../en/widgets/shots/file-dialog.svg)

## در نشانه‌گذاری

`FileDialog` خودش یک مؤلفهٔ نشانه‌گذاری است، پس کادر گفتگویی با همان شکل سندی است که از آن مشتق می‌شود. فرزندانش شناسه‌هایشان را نگه می‌دارند: `target` ([Field](field.md) نام)، `dirs` و `files` (فهرست‌ها)، `info` (قاب اطلاعات)، و `pick`، `abandon` و `helper` (دکمه‌ها).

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

## در Python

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

مثال پوشه‌ای از آنِ خودش می‌سازد تا تصویر در همه‌جا یکسان باشد. یک برنامه پوشه‌ای واقعی را نام می‌برد:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` از درون یک وظیفه (task) منتظر می‌ماند، هرگز درون یک گرداننده: گرداننده آن را با `self.spawn(open_file(app))` آغاز می‌کند ([Dialog](dialog.md) دلیلش را توضیح می‌دهد).

کاری که OK می‌کند به آنچه خط نام می‌گوید بستگی دارد، که نسبت به پوشهٔ فهرست‌شده خوانده می‌شود:

- یک نویسهٔ عام (`*.txt`) پوشه را از صافی آن فهرست می‌کند و کادر گفتگو باز می‌ماند؛
- یک پوشه فهرست می‌شود و کادر گفتگو باز می‌ماند؛
- نامی در پوشه‌ای که وجود دارد کادر گفتگو را با همان مسیر می‌بندد؛
- هر چیز دیگری گزارش می‌شود و خط باید دوباره تایپ شود.

هر فهرستی که صفحه‌کلید را دارد، با حرکت مکان‌نما، مدخل خود را در خط نام و قاب اطلاعات می‌گذارد. مسیر کامل در تاریخچهٔ `history_id` ثبت می‌شود، پس `▐↓▌` خط، فایل‌هایی را که پیش‌تر باز شده‌اند در فهرستی باز می‌کند.

## سازنده

| کلیدواژه | پیش‌فرض | چیست |
|---|---|---|
| `title` | `"Open file"` | عنوان قاب. |
| `label` | `"~N~ame"` | نامی که خط نام دارد. |
| `history_id` | `""` | تاریخچه‌ای که مسیر کامل در آن ثبت می‌شود؛ `▐↓▌` خط آن را باز می‌کند. |
| `directory` | پوشهٔ جاری | پوشه‌ای که نخست فهرست می‌شود. |
| `wildcard` | `"*"` | کدام فایل‌ها فهرست می‌شوند. |
| `hidden` | `False` | اینکه نام‌هایی که با نقطه آغاز می‌شوند فهرست شوند یا نه. |
| `ok_text` | `"O~K~"` | عنوان دکمهٔ OK (*باز کردن*، *ذخیره*). |
| `unlisted` | `None` | جایی که این کادر گفتگو نمی‌تواند فهرستش کند (درایو برنامه‌ای دیگر): فهرست‌ها خالی می‌مانند و خط همان‌گونه که تایپ شده پاسخ داده می‌شود. |

پس از ساخته شدن، `directory` و `wildcard` همان چیزی هستند که فهرست شده است و `file_name()` خط را به‌صورت مسیر کامل می‌دهد.

## کلیدها

| کلید | کار آن |
|---|---|
| Enter، یا دوبار کلیک در یک فهرست | OK |
| Tab، Shift+Tab | کنترل بعدی یا قبلی؛ فهرست خالی *فایل‌ها* نادیده گرفته می‌شود |
| Left، Right | کنترل قبلی یا بعدی، مگر وقتی خط نام صفحه‌کلید را دارد |
| Down در خط نام | باز کردن تاریخچهٔ آن |
| تایپ در یک فهرست | جستجو در آن ([FileList](file-list.md)) |
| F1، Help | فرمان `Help`، تا برنامه به آن رسیدگی کند |

## همچنین ببینید

- [`FileDialog` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md)، [HistoryList](history-list.md)، [Dialog](dialog.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
