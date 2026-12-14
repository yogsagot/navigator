<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

שורה שלספרות שלה יש מקומות קבועים: תאריך, שעה, הרשאות קובץ. המפרידים הם חלק מהשורה ואי אפשר להקליד עליהם; רק ספרה נכנסת, ורק במקום המיועד לספרה. מתחת לה יש [InputLine](input-line.md), כך שהיא יושבת היכן ששורת קלט הייתה יושבת.

![שתי שורות עם מסכה בתיבת דו-שיח: תאריך והרשאות קובץ באוקטלי](../../en/widgets/shots/masked-line.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` הוא הצורה: `9` הוא מקום לספרה, `A` מקום ל-`a` או ל-`p` של ה-`am`/`pm` בשעון של 12 שעות, וכל דבר אחר מצויר כפי שהוא ומדלגים עליו. `mask_for("%d-%m-%Y")` (באותו מודול) גוזר מסכה מתבנית של `strftime`.

## ב-Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` הוא הטקסט כולו, כולל המפרידים. שורה ריקה נשארת ריקה עד שנכנסת ספרה; אחרי כן מקום ריק הוא רווח, ולכן בדקו את `value` לפני שקוראים אותו כתאריך.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `mask` | `""` | הצורה: `9` מקום לספרה, `A` מקום ל-`am`/`pm`, כל דבר אחר תו מילולי. |
| `base` | `10` | אילו ספרות מקום מקבל, מ-`0` עד `base - 1`; שמונה להרשאות קובץ. |
| `page_keys` | `True` | האם PgUp ו-PgDn משנים את המקום בצעדים של עשר; כשכבוי, הם מועברים החוצה. |
| `value` | `""` | הטקסט, כמו של [InputLine](input-line.md). |

## מקשים

| מקש | מה הוא עושה |
|---|---|
| ספרה | כותבת על המקום שמתחת לסמן; הסמן ממשיך למקום הבא |
| `a`, `p` | קובעים את מקום ה-`am`/`pm`, בכל מקום שהסמן נמצא |
| Left, Right, Home, End | מעבר בין המקומות |
| Up, Down | משנים את המספר שמתחת לסמן בערך המקום, עם נשא וגלישה |
| PgUp, PgDn | צעד של פי עשרה מזה |
| Delete, Backspace | מרוקנים את המקום שמתחת לסמן; Backspace חוזר אחר כך צעד אחורה |
| Alt+Down | פותח את הבורר של הכפתור שלה, ב-[DateField](date-field.md) או ב-[TimeField](time-field.md) |

כל מקש אחר נדחה, כולל אותיות והדבקות, מלבד המקשים של תיבת הדו-שיח עצמה.

## ראו גם

- [`MaskedLine` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
