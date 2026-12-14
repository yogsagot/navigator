<!-- source: 2d50aa797923 -->
# DateButton

ה-`▐↓▌` שליד שורת תאריך, וה-`Calendar` שהוא פותח: ה-`TCalendarView` של Turbo Vision עם סמן שבוחר. הכפתור קורא את השורה שלו לפי `date_format`, נפתח על היום הזה (או על היום הנוכחי), וכותב בחזרה את היום שנבחר באותו כתיב. [DateField](date-field.md) הוא כיתוב, שורה והכפתור הזה יחד.

![שורת תאריך ולוח השנה שלה פתוח, על מרץ 2026](../../en/widgets/shots/date-button.svg)

## בסימון

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` מציין את השורה שהכפתור קורא וממלא. Alt+Down בשורה פותח את לוח השנה, כמו לחיצה על הכפתור.

## ב-Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` פותח את לוח השנה מהקוד; הוא מחזיר את ה-`Calendar`, או `None` כשהשורה לא יכולה לקבל תאריך.

## ה-Calendar

לוח השנה מראה חודש: החודש והשנה בין שני חצים בשורה העליונה, שמות ימי השבוע, שישה שבועות, ומתחתם היום שתחת הסמן כתוב לפי `date_format` -- מה שהבחירה תכתוב. השבועות מתחילים ביום שני (`first_weekday`, או `CalendarView.default_first_weekday` לכל לוחות השנה). לחיצה על החודש או על השנה פותחת רשימה שלהם. `CalendarView` הוא אותה רשת בלי המסגרת, לחלון משלה.

| מאפיין של `CalendarView` | ברירת מחדל | מה הוא |
|---|---|---|
| `day` | `2000-01-01` | היום שתחת הסמן; החודש המוצג הוא החודש שלו. |
| `first_weekday` | `0` | היום בשבוע של העמודה הראשונה: 0 הוא יום שני, 6 הוא יום ראשון. |
| `date_format` | `""` | איך השורה שמתחת לשבועות כותבת את היום; כשהוא ריק, אין שורה כזאת. |
| `system` | `"gregorian"` | לוח השנה שבו הרשת בנויה, מפתח של `navml.calendars.SYSTEMS`. |
| `label` | `""` | לוח השנה שבו השורה שמתחת לשבועות כותבת את היום. |
| `compact` | `False` | רק השבועות שיש בחודש, והשורה הכתובה מיד מתחתם. |

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `link` | `None` | השורה שהכפתור קורא וממלא. |
| `date_format` | `"%d-%m-%Y"` | איך השורה כותבת תאריך, בהוראות של `strftime`. |

## מקשים

בשורה:

| מקש | מה הוא עושה |
|---|---|
| Alt+Down | פותח את לוח השנה |
| Up, Down | משנה את התאריך לפי המקום שתחת סמן הטקסט |

בלוח השנה:

| מקש | מה הוא עושה |
|---|---|
| Left, Right, Up, Down | יום, שבוע |
| PgUp, PgDn | חודש |
| Ctrl+PgUp, Ctrl+PgDn | שנה |
| Home, End | היום הראשון והאחרון בחודש |
| T | היום |
| M, Y | פותח את רשימת החודשים או השנים |
| Tab, Shift+Tab | בין הימים, החודש והשנה |
| Enter, Space | בוחר את היום: הוא נכנס לשורה |
| Esc | סוגר, ומשאיר את השורה כפי שהייתה |

לחיצה על יום בוחרת אותו; לחיצה על חץ, או גלגלת העכבר, מחליפה חודש.

## ראו גם

- [`DateButton` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
