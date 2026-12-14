<!-- source: 5b7e60cc24ee -->
# ListViewer

רשימה נגללת עם סמן, בתוך מסגרת משלה: ה-`TListViewer` של Turbo Vision. היא מציירת את השורות שלה בעצמה, ולכן שורה היא ערך כלשהו, אף פעם לא ווידג'ט; פס גלילה מופיע על המסגרת הימנית ברגע שהרשימה ארוכה מהשורות שלה. [TreeView](tree-view.md), [FileList](file-list.md) ו-[HistoryList](history-list.md) הן רשימות מהסוג הזה.

![רשימה של ערכות צבעים בתיבת דו-שיח, והסמן על "nord"](../../en/widgets/shots/list-viewer.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

בתיבת דו-שיח רשימה באה בלי מסגרת משלה (`framed: False`), כמו ב-DOS Navigator: המסגרת של התיבה מספיקה, ופס הגלילה תופס את העמודה האחרונה. ל-`items` ול-`cursor` נותנים ערכי התחלה, אף פעם לא קישור: הרשימה מזיזה את הסמן בעצמה, ורשימה מוחלפת, ולא משתנה במקום, כדי שתיחשב כמשתנה (`schemes.items = [*schemes.items, "ember"]`).

## ב-Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` הוא הפריט שמתחת לסמן (`schemes.selected == "nord"`), או `None` ברשימה ריקה.

מה ששורה אומרת, הכיתובים של המסגרת ומה המשמעות של Enter הם מתודות לדריסה:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `items` | `[]` | מה שמוצג ברשימה. ערך התחלה, אף פעם לא קישור; החליפו אותו כדי לשנות אותו. |
| `cursor` | `0` | השורה שהסמן עליה. ערך התחלה, אף פעם לא קישור. |
| `scroll` | `0` | השורה הראשונה המוצגת; היא עוקבת אחרי הסמן מעצמה. |
| `header` | `0` | שורות שנשמרות מתחת למסגרת העליונה, לכותרות עמודות. |
| `framed` | `True` | האם הרשימה מציירת מסגרת משלה; כשהוא כבוי, פס הגלילה תופס את העמודה האחרונה. |
| `tooltips` | `[]` | רמז (tooltip) לכל פריט, לפי סדר הפריטים. |
| `page_keys` | `True` | האם PgUp ו-PgDn מדפדפים ברשימה; כשהוא כבוי, הם עוברים הלאה החוצה (לתצוגת לשוניות). |
| `error` | `None` | הודעה שמוצגת במקום השורות. |

שורת הסמן מוצגת רק כל עוד המקלדת אצל הרשימה.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Up, Down | השורה הקודמת או הבאה |
| PgUp, PgDn | עמוד למעלה או למטה |
| Home, End | השורה הראשונה או האחרונה |
| Enter | `choose()`: כלום, עד שתת-מחלקה קובעת אחרת |

לחיצה מזיזה את הסמן, וכפתור מוחזק גורר אותו וגולל מעבר לקצוות; לחיצה כפולה היא `choose()`; הגלגלת גוללת שלוש שורות.

## ראו גם

- [`ListViewer` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
