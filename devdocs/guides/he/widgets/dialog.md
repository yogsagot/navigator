<!-- source: 1cf80c3f3072 -->
# Dialog

תיבה מודאלית ממוסגרת וממורכזת, עם שורת כפתורים ותשובה: ה-`TDialog` של Turbo Vision. כל פקד אחר בתצוגה הזאת גר בדרך כלל בתוך תיבה כזאת. תיבת דו-שיח היא [Modal](modal.md) עם כפתורים.

![תיבת דו-שיח ששואלת אם למחוק קובץ, עם Yes ו-No](../../en/widgets/shots/dialog.svg)

## בסימון

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## ב-Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## הרצה וקריאת התשובה

`execute(app)` מציג את התיבה ועונה כשהיא נסגרת. מטפל לעולם אינו ממתין לה (await): הוא מתחיל משימה שממתינה לה, אחרת לולאת הפריימים נתקעת (deadlock).

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

התשובה תלויה בשורת הכפתורים; OK עונה את מה ש-`accept()` מחזיר:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `title` | `""` | הכותרת בקצה העליון. |
| `buttons` | `"ok-cancel"` | השורה: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` או `none`. |
| `prompt` | `""` | שורת טקסט מעל הכפתורים. |
| `modal_width`, `modal_height` | `50`, `10` | הגודל שהיא מבקשת; היא ממורכזת. |
| `first_focus` | `None` | הפקד שהמקלדת עוברת אליו ראשון. |
| `help_topic` | `""` | מה ש-F1 מציג כשהמקלדת בתוך התיבה. |
| `closable` | `True` | האם הפינה `[■]` מצוירת וסוגרת אותה. |
| `close_on_outside_click` | `False` | האם לחיצה מחוץ לה מבטלת אותה, כמו Esc. |
| `buttons_row` | שלה עצמה | הכפתורים של התיבה עצמה, אחרונים בסדר המעבר; כדי לפרט כפתורים משלכם כתבו `buttons: "none"`. |

| תשובה | שורה |
|---|---|
| `accept()` / `None` | OK / Cancel או Esc |
| `True` / `False` / `None` | Yes / No / Cancel או Esc |

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Tab, Shift+Tab | הפקד הבא או הקודם; הכפתורים של התיבה באים אחרונים |
| Alt+אות | הפקד שהכותרת שלו מסמנת את האות הזאת ב-`~` |
| Enter | כפתור ברירת המחדל (OK, Yes) |
| Esc | ביטול: התיבה עונה `None` |

## ראו גם

- [`Dialog` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
