<!-- source: c5561b764015 -->
# HorizontalLayout

ילדים זה לצד זה, משמאל לימין, כל אחד בגובה הפריסה. הפריסה מחשבת את הרוחב של כל ילד, ולכן הילדים שלה אינם מקבלים `x`, `width` או `anchors`: כל אחד מבקש מקום ברמזי הסגנון `basis` ו-`grow`. פריסה אינה מציירת דבר בעצמה.

![שורת חיפוש: תווית, שורת קלט שתופסת את השאר, וכפתור](../../en/widgets/shots/horizontal-layout.svg)

## בסימון

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

מתחו את תיבת הדו-שיח, ורק שורת הקלט גדלה. ילד שאינו אומר דבר מקבל `grow: 1` ומתחלק במה שנשאר שווה בשווה עם אחיו. כלל בגיליון סגנונות אומר זאת למחלקה שלמה בבת אחת: `Dialog Button { basis: 10; grow: 0 }`.

כל ילד בגובה הפריסה. השורה בגובה אחד, ולכן הכפתור `flat`, כי הצל של כפתור צריך שורה שנייה.

## ב-Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

על ווידג'ט שכבר נבנה, `merge_style({"basis": 10, "grow": 0})` מוסיף את הרמזים למה שכבר יש לו.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `spacing` | `0` | תאים ריקים בין שני ילדים גלויים. |
| `justify` | `"start"` | `start`, `center` או `end`: היכן הילדים יושבים כשאף אחד מהם אינו גדל והם אינם ממלאים את השורה. |

כל ילד נושא שני רמזי סגנון, שהפריסה קוראת:

| רמז | ברירת מחדל | מה הוא |
|---|---|---|
| `basis` | `0` | התאים שהילד מבקש, ניתנים ראשונים, לפי הסדר. |
| `grow` | `1` | המשקל שלו במה שנשאר אחרי שכל ה-basis ניתנו; `0` משאיר אותו ב-basis שלו. |

ילד מוסתר אינו מקבל מקום ולא מרווח. שינוי סגנון של ילד או הסתרתו מסדרים מחדש את השאר.

## ראו גם

- [`HorizontalLayout` בתיעוד הספרייה](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md#פריסות)
