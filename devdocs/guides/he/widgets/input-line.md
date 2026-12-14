<!-- source: c5da391243bf -->
# InputLine

שורה אחת של טקסט שניתן לערוך, עם סמן: ה-`TInputLine` של Turbo Vision. בדרך כלל היא יושבת בתוך תיבת דו-שיח, לעתים קרובות בתוך [Field](field.md), שמוסיף כותרת וכפתור היסטוריה.

![שורת קלט בתיבת דו-שיח, שמחזיקה "readme.txt"](../../en/widgets/shots/input-line.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

ל-`value` נותנים ערך התחלתי, ולעולם אין מקשרים אותו: הווידג'ט מציב אותו בכל הקשה. תנו טקסט התחלתי מ-Python (`dialog.new_name.value = "readme.txt"`) או כארגומנט מילת מפתח של הבנאי.

## ב-Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

קראו את הטקסט בחזרה מתוך `accept()` או אחרי שהתיבה עונה: `name.value`.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `value` | `""` | הטקסט. מקבל ערך התחלתי, לעולם אינו מקושר. |
| `max_length` | `0` | הטקסט הארוך ביותר שהיא מקבלת; `0` ללא הגבלה. |
| `password` | `False` | מציגה כל תו כ-`*` ואינה מעתיקה ממנו דבר. |

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Left, Right, Home, End | מזיזים את הסמן; Ctrl+Left/Right לפי מילים; עם Shift, מסמנים |
| Backspace, Delete | מוחקים תו, או את הבחירה |
| Ctrl+Insert, Ctrl+C | מעתיקים את הבחירה |
| Shift+Insert, Ctrl+V | מדביקים |
| Down | פותח את ההיסטוריה, כשיש לשורה היסטוריה |

לחיצה שמה את הסמן מתחת לסמן העכבר, גרירה מסמנת, ולחיצה כפולה מסמנת מילה.

## ראו גם

- [`InputLine` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
