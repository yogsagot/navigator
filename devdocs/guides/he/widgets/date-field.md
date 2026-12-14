<!-- source: 9a294b3f4fbf -->
# DateField

כותרת, שורה שמחזיקה תאריך והכפתור `▐↓▌` שפותח לוח שנה לבחירת תאריך ממנו: [Field](field.md) שכפתור ההיסטוריה שלו הוא [DateButton](date-button.md). השורה היא [MaskedLine](masked-line.md) עם ספרות במקומות ש-`date_format` נותן להן.

![שדה תאריך שמחזיק 15-03-2026 בתוך תיבת דו-שיח](../../en/widgets/shots/date-field.svg)

## בסימון

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

בניגוד ל-[Field](field.md), ל-`DateField` אין גובה משלו: כתבו `height: 1`. `value` הוא הטקסט של השורה, באיות של `date_format`. אתחלו אותו מ-Python (`dialog.due.value = "15-03-2026"`) וקראו אותו בחזרה באותה דרך; `datetime.datetime.strptime(value, format)` הופך אותו לתאריך.

## ב-Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `label_text` | `""` | הכותרת, עם רצף `~A~` אחד. |
| `label_width` | `12` | כמה עמודות הכותרת תופסת לפני שהשורה מתחילה. |
| `date_format` | `"%d-%m-%Y"` | איך השורה מאייתת תאריך, בהנחיות של `strftime`. |
| `value` | `""` | הטקסט בשורה (כינוי ל-`value` של ה-`MaskedLine` שלה). |

לילדים שלו יש מזהים: `caption` (ה-[Label](label.md)), `entry` (ה-[MaskedLine](masked-line.md)) ו-`picker` (ה-[DateButton](date-button.md)).

## מקשים

| מקש | מה הוא עושה |
|---|---|
| ספרות | נכתבות על המקומות שהתבנית נותנת להן |
| Up, Down | מזיזים את התאריך לפי המקום שמתחת לסמן: יום או עשרה, חודש או עשרה, שנה עד אלף |
| Alt+Down | פותח את לוח השנה |
| Alt+אות | האות המסומנת בכותרת מעבירה את המיקוד לשורה |

ההזזה גולשת כמו בלוח שנה: `31-10-2026` ועוד יום הם `01-11-2026`.

## ראו גם

- [`DateField` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
