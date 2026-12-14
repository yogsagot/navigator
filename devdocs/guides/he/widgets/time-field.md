<!-- source: 2238d4e7a151 -->
# TimeField

כיתוב, שורה שמחזיקה שעה, והכפתור `▐↓▌` שמפיל לוח שעון לבחירת שעה: [Field](field.md) שכפתור ההיסטוריה שלו הוא [TimeButton](time-button.md). השורה היא [MaskedLine](masked-line.md) עם ספרות במקומות ש-`time_format` נותן להן.

![שדה שעה שמחזיק 09:30:00 בתיבת דו-שיח](../../en/widgets/shots/time-field.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

כמו ל-[DateField](date-field.md), ל-`TimeField` אין גובה משלו: כתבו `height: 1`. `value` הוא הטקסט של השורה באיות של `time_format`; הציבו אותו אחרי שהשדה נבנה.

תבנית של 12 שעות (`%I:%M %p`) נקראת ונכתבת עם `am`/`pm`; תבנית בלי `%S` משמיטה את השניות גם מלוח השעון.

## ב-Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `label_text` | `""` | הכיתוב, עם רצף `~A~` אחד. |
| `label_width` | `12` | כמה עמודות הכיתוב תופס לפני שהשורה מתחילה. |
| `time_format` | `"%H:%M:%S"` | איך השורה מאייתת שעה, בהנחיות של `strftime`. |
| `value` | `""` | הטקסט בשורה (כינוי של ה-`value` של ה-`MaskedLine` שלו). |

לילדים שלו יש מזהים: `caption` (ה-[Label](label.md)), `entry` (ה-[MaskedLine](masked-line.md)) ו-`picker` (ה-[TimeButton](time-button.md)).

## מקשים

| מקש | מה הוא עושה |
|---|---|
| ספרות | מוקלדות על המקומות שהתבנית נותנת להן |
| Up, Down | משנים את השעה לפי המקום שתחת סמן הטקסט, במעגל סביב היממה |
| Alt+Down | מפיל את לוח השעון |
| Alt+אות | האות המסומנת בכיתוב מעבירה את המיקוד לשורה |

השינוי עובר הלאה כמו בשעון: `23:59:30` ועוד דקה הם `00:00:30`.

## ראו גם

- [`TimeField` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
