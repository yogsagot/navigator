<!-- source: 5f9aca1879be -->
# TimeButton

ה-`▐↓▌` שליד שורת שעה, וה-`TimePicker` שהוא פותח: לוח שעון קטן עם השעות, הדקות והשניות זו לצד זו וחץ מעל ומתחת לכל אחת. הכפתור קורא את השורה שלו לפי `time_format`, נפתח על השעה הזאת (או על השעה הנוכחית), וכותב בחזרה את השעה שנבחרה באותו כתיב. [TimeField](time-field.md) הוא כיתוב, שורה והכפתור הזה יחד.

![שורת שעה והבורר שלה פתוח על 09:30:00](../../en/widgets/shots/time-button.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` מציין את השורה שהכפתור קורא וממלא. Alt+Down בשורה פותח את הבורר, כמו לחיצה על הכפתור.

## ב-Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` פותח את הבורר מהקוד; הוא מחזיר את ה-`TimePicker`, או `None` כשהשורה לא יכולה לקבל שעה.

## ה-TimePicker

| מאפיין של `TimePicker` | ברירת מחדל | מה הוא |
|---|---|---|
| `values` | `(0, 0, 0)` | השעות, הדקות והשניות, תמיד בשעון של 24 שעות. |
| `column` | `0` | איזה מהם המקשים משנים: 0, 1 או 2. |
| `seconds` | `True` | האם השניות מוצגות ומשתנות. |
| `twelve` | `False` | האם השעה מוצגת מ-1 עד 12, עם עמודת `am`/`pm` אחרונה. |

הכפתור קובע את `seconds` ואת `twelve` לפי התבנית שלו: `%S` מראה את השניות, `%p` את עמודת ה-`am`/`pm`.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `link` | `None` | השורה שהכפתור קורא וממלא. |
| `time_format` | `"%H:%M:%S"` | איך השורה כותבת שעה, בהוראות של `strftime`. |

## מקשים

בשורה:

| מקש | מה הוא עושה |
|---|---|
| Alt+Down | פותח את הבורר |
| Up, Down | משנה את השעה לפי המקום שתחת סמן הטקסט |

בבורר:

| מקש | מה הוא עושה |
|---|---|
| Left, Right, Tab, Shift+Tab | בוחר את השעות, הדקות או השניות |
| Up, Down | משנה את מה שנבחר באחד, במעגל |
| PgUp, PgDn | משנה אותו בעשרה |
| שתי ספרות | קובעות אותו, ועוברות לבא אחריו |
| N | עכשיו |
| A, P | לפני הצהריים או אחרי הצהריים, בשעון של 12 שעות |
| Enter | בוחר: השעה נכנסת לשורה |
| Esc | סוגר, ומשאיר את השורה כפי שהייתה |

לחיצה על מספר בוחרת אותו, לחיצה על `▲` או על `▼` משנה אותו, וגלגלת העכבר מעל מספר משנה אותו.

## ראו גם

- [`TimeButton` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
