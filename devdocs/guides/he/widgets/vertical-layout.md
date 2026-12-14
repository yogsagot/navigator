<!-- source: 61af99a2ba22 -->
# VerticalLayout

ילדים זה מתחת לזה, מלמעלה למטה, כל אחד ברוחב הפריסה. הפריסה מחשבת את הגובה של כל ילד, ולכן הילדים שלה אינם מקבלים `y`, `height` או `anchors`: כל אחד מבקש מקום ברמזי הסגנון `basis` ו-`grow`. פריסה אינה מציירת דבר בעצמה.

![עמודה של שורות קלט עם תוויות ושורת כפתורים בתחתיתה](../../en/widgets/shots/vertical-layout.svg)

## בסימון

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

לכל ילד יש basis קבוע ו-`grow: 0` מלבד התווית הריקה, שתופסת את מה שנשאר: הגביהו את תיבת הדו-שיח, והכפתורים נשארים בתחתית. פריסה בתוך פריסה היא הדרך לבנות תיבה משורות ומעמודות.

## ב-Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `spacing` | `0` | שורות ריקות בין שני ילדים גלויים. |
| `justify` | `"start"` | `start`, `center` או `end`: היכן הילדים יושבים כשאף אחד מהם אינו גדל והם אינם ממלאים את העמודה. |

כל ילד נושא שני רמזי סגנון, שהפריסה קוראת:

| רמז | ברירת מחדל | מה הוא |
|---|---|---|
| `basis` | `0` | השורות שהילד מבקש, ניתנות ראשונות, לפי הסדר. |
| `grow` | `1` | המשקל שלו במה שנשאר אחרי שכל ה-basis ניתנו; `0` משאיר אותו ב-basis שלו. |

ילד מוסתר אינו מקבל מקום ולא מרווח, כך שהסתרת ילד סוגרת את הפער. ילד שלא נשארו לו שורות מצומצם לאפס שורות, במקום לדחוק את אלה שלפניו.

## ראו גם

- [`VerticalLayout` בתיעוד הספרייה](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md#פריסות)
