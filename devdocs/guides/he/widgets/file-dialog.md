<!-- source: f2df04e013b9 -->
# FileDialog

תיבת דו-שיח שלמה למתן שם לקובץ, מוקלד או נבחר מהתיקייה שהוא נמצא בה: ה-`TFileDialog` של DOS Navigator. היא שורת שם עם היסטוריה, [FileList](file-list.md) של תיקיות ואחד של קבצים, חלונית מידע, ואישור, ביטול ועזרה. הריצו אותה והיא מחזירה את הנתיב המלא, או `None`.

![תיבת הקבצים מציגה את התיקייה של ספר, והסמן על "notes.md"](../../en/widgets/shots/file-dialog.svg)

## בסימון

`FileDialog` הוא בעצמו רכיב סימון, ולכן תיבה באותה צורה היא מסמך שנגזר ממנו. הילדים שלו שומרים על המזהים שלהם: `target` (ה-[Field](field.md) של השם), `dirs` ו-`files` (הרשימות), `info` (החלונית), ו-`pick`, `abandon` ו-`helper` (הכפתורים).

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

## ב-Python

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

הדוגמה יוצרת תיקייה משלה כדי שהתמונה תהיה זהה בכל מקום. תוכנית נותנת שם של תיקייה אמיתית:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

ממתינים ל-`execute` (await) מתוך משימה, אף פעם לא בתוך מטפל: מטפל מתחיל אותה עם `self.spawn(open_file(app))` (ב-[Dialog](dialog.md) מוסבר למה).

מה שאישור עושה תלוי במה שכתוב בשורת השם, כשהוא נקרא יחסית לתיקייה המוצגת:

- תבנית (`*.txt`) מציגה את התיקייה דרכה, והתיבה נשארת פתוחה;
- תיקייה מוצגת, והתיבה נשארת פתוחה;
- שם בתיקייה קיימת סוגר את התיבה עם הנתיב הזה;
- כל דבר אחר מדווח, ויש להקליד את השורה שוב.

הרשימה שהמקלדת אצלה מכניסה את הפריט שלה לשורת השם ולחלונית המידע בזמן שהסמן זז. הנתיב המלא נרשם בהיסטוריה `history_id`, ולכן ה-`▐↓▌` של השורה מפיל את הקבצים שנפתחו קודם.

## בנאי

| ארגומנט בשם | ברירת מחדל | מה הוא |
|---|---|---|
| `title` | `"Open file"` | הכותרת של המסגרת. |
| `label` | `"~N~ame"` | איך שורת השם נקראת. |
| `history_id` | `""` | ההיסטוריה שהנתיב המלא נרשם בה; ה-`▐↓▌` של השורה מפיל אותה. |
| `directory` | התיקייה הנוכחית | התיקייה שמוצגת ראשונה. |
| `wildcard` | `"*"` | אילו קבצים מוצגים. |
| `hidden` | `False` | האם שמות שמתחילים בנקודה מוצגים. |
| `ok_text` | `"O~K~"` | הכיתוב של כפתור האישור (*פתח*, *שמור*). |
| `unlisted` | `None` | מקום שהתיבה הזאת לא יכולה להציג (כונן של תוכנית אחרת): הרשימות נשארות ריקות, והשורה מוחזרת כפי שהוקלדה. |

אחרי הבנייה, `directory` ו-`wildcard` הם מה שמוצג, ו-`file_name()` היא השורה כנתיב מלא.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Enter, או לחיצה כפולה ברשימה | אישור |
| Tab, Shift+Tab | הפקד הבא או הקודם; רשימת *קבצים* ריקה מדולגת |
| Left, Right | הפקד הקודם או הבא, חוץ מכאשר המקלדת אצל שורת השם |
| Down בשורת השם | מפיל את ההיסטוריה שלה |
| הקלדה ברשימה | חיפוש בה ([FileList](file-list.md)) |
| F1, עזרה | הפקודה `Help`, שהיישום יטפל בה |

## ראו גם

- [`FileDialog` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
