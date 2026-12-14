<!-- source: cef12f25ee01 -->
# FileList

אחת מהרשימות של תיבת דו-שיח לקבצים, הקבצים שלה או התיקיות שלה: ה-`TFileList` וה-`TDirectoryList` של DOS Navigator. זהו [ListViewer](list-viewer.md) של רשומות `FileItem`, ששם של תיקייה בו מסתיים ב-`/`, והקלדה מחפשת בו. לצדו בא `FileInfoPane`, שתי השורות שמתחת לרשימות של תיבת דו-שיח לקבצים, שאומרות היכן הן ועל מה הסמן עומד.

![תיקיות וקבצים בשתי רשימות, וחלונית המידע שמתחתן מתארת את "notes.md"](../../en/widgets/shots/file-list.svg)

## בסימון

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

הרשימות מתמלאות מ-Python בעזרת `show(items)`, שמציגה מההתחלה ומתחילה חיפוש מחדש. Enter או לחיצה כפולה שולחים `ChosenEvent` עם הפריט, שמגיע לחצי ה-Python בתור `on_files_chosen` ו-`on_dirs_chosen`. החלונית עוקבת אחרי מה שהתוכנית שמה ב-`item` שלה. [FileDialog](file-dialog.md) הוא כל זה מחובר יחד.

## ב-Python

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

תוכנית קוראת בדרך כלל תיקייה אמיתית בעזרת `scan(directory, wildcard, hidden)`, שעונה את שני החצאים: הקבצים שמתאימים לתבנית, לפי שם, והתיקיות, עם `..` ראשונה. היא ממתינה לדיסק, ולכן קראו אותה בתהליכון, כמו ש-`FileDialog` עושה דרך [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `items` | `[]` | ה-`FileItem`ים שברשימה; מלאו אותה בעזרת `show()`. |
| `search` | `""` | מה שהוקלד כדי לחפש ברשימה. |
| `framed`, `cursor`, `page_keys` | | כמו של [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` הוא מה שרשימה מחזיקה והחלונית מציגה.

`FileInfoPane`:

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `path` | `""` | השורה הראשונה: התיקייה והתבנית שמוצגות. |
| `item` | `None` | הרשומה שמתוארת בשורה השנייה: שם, גודל או *תיקייה*, תאריך. |
| `name_width` | `12` | רוחב עמודת השם: השם הארוך ביותר שברשימה, לפחות שתים-עשרה. |

האופן שבו החלונית כותבת תאריך הוא `FileInfoPane.stamp`, פונקציה של השניות (`DD-MM-YY HH:MM`, אלא אם היישום מחליף אותה על המחלקה).

## אירועים ומקשים

| מקש | מה הוא עושה |
|---|---|
| הקלדה | עובר לרשומה הראשונה שמתחילה כך, בלי הבדל בין אותיות רישיות לקטנות; אות שאף רשומה אינה מתחילה בה מתעלמים ממנה |
| Backspace | מבטל את האות האחרונה שחופשה |
| Up, Down, PgUp, PgDn, Home, End | זזים, כמו ברשימה, ומתחילים את החיפוש מחדש |
| Enter, לחיצה כפולה | שולחים `ChosenEvent(item)` (`on_chosen`, או `on_<id>_chosen` אצל ההורה) |

## ראו גם

- [`FileList` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
