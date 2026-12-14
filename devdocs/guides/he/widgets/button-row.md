<!-- source: ae6b7e0dd26f -->
# ButtonRow

שורת הכפתורים של תיבת דו-שיח עצמה: כל הכפתורים ברוחב אחד, שני תאים ביניהם, ממורכזים. [HorizontalLayout](horizontal-layout.md) שממקם את הכפתורים שתיבת דו-שיח הייתה ממקמת אחרת ביד.

![תיבת דו-שיח עם שורה משלה של שלושה כפתורים: Replace, Skip ו-Cancel](../../en/widgets/shots/button-row.svg)

## בסימון

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` מוריד את כפתורי OK ו-Cancel של התיבה עצמה; `buttons_row` מפרט את אלה במקומם, כך שהם באים אחרונים בסדר המעבר (Tab), כמו שהיו באים הכפתורים של התיבה עצמה.

## ב-Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `button_width` | `11` | מספר התאים שכל כפתור מקבל (תשעה לפנים ולסימנים, אחד לצל, אחד לרווח); `0` קובע את גודל כל כפתור לפי הכותרת שלו. |
| `spacing` | `2` | מספר התאים בין שני כפתורים. |
| `justify` | `"center"` | היכן השורה עומדת; שום דבר אינו גדל, ולכן הכפתורים נשארים ממורכזים. |

השורה בגובה שתי שורות, אלא אם נקבע אחרת. ה-`basis` (וה-`grow`) של ילד בבלוק ה-`style:` שלו גוברים על `button_width`, וכפתור מוסתר מוותר על המקום שלו כדי שהשאר יישארו ממורכזים.

## ראו גם

- [`ButtonRow` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
