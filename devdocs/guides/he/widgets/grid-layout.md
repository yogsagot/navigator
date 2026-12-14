<!-- source: 579f523063ca -->
# GridLayout

ילדים בתאים שווים, ברוחב של מספר עמודות קבוע, שמתמלאים שורה אחר שורה. הפריסה לא מציירת דבר בעצמה: היא רק ממקמת את הילדים שלה, ולכן היא מוצגת כאן כשהיא מחזיקה לוח מקשים של כפתורים בתיבת דו-שיח.

![תיבת דו-שיח עם תשעה כפתורים ברשת של שלוש על שלוש](../../en/widgets/shots/grid-layout.svg)

## בסימון

לילדים אין `x`, `y` או גודל: הפריסה נותנת לכל אחד מהם תא. הפריסה עצמה ממוקמת כמו כל ילד אחר של התיבה.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## ב-Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

ילד שנוסף מאוחר יותר (`keys.add(...)`) או ילד שהוסתר (`button.visible = False`) מסדר מחדש את השאר: ילד מוסתר לא מקבל תא.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `columns` | `1` | כמה תאים בשורה. יש כמה שורות שהילדים הגלויים צריכים. |
| `spacing` | `0` | תאים ריקים בין שתי עמודות ובין שתי שורות. |

כל עמודה רחבה כמו כל עמודה אחרת וכל שורה גבוהה כמו כל שורה אחרת; התאים שהחלוקה משאירה הולכים לעמודות ולשורות האחרונות. אין מיזוג תאים ואין גודל לכל עמודה בנפרד, והרמזים `basis` ו-`grow` של הילדים מתעלמים מהם.

## ראו גם

- [`GridLayout` בתיעוד הספרייה](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md#פריסות)
