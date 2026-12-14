<!-- source: b45439e2b546 -->
# Spinner

תא אחד שמסתובב כל עוד עבודה נמשכת: לעבודה שאי אפשר לדעת מתי תסתיים, כדי שתיבה שאומרת *Reading file* לא תיראה כמו תוכנית תקועה. הוא מתקדם מעצמו, כל `interval` אלפיות שנייה, כל עוד הוא על המסך.

![תיבה שקוראת קובץ, וספינר מסתובב לצד ההודעה שלה](../../en/widgets/shots/spinner.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## ב-Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

הוא מתחיל להסתובב כשהוא מעוגן ועוצר כשהוא מוסר: אין מה להפעיל או לעצור ביד. הציבו ב-`interval` את הערך `0` כדי להעמיד אותו במקום, או הסתירו אותו (`visible`) כשהעבודה הסתיימה.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `interval` | `100` | אלפיות שנייה בין פריימים; `0` או פחות מעמיד אותו במקום. |
| `frame` | `0` | איזה פריים מוצג; הוא עולה בלי סוף, והתא מציג אותו מודולו האורך של הסדרה. |

| מאפיין סגנון | ברירת מחדל | מה הוא |
|---|---|---|
| `frames` | `auto` | התווים שהוא מסתובב דרכם: `auto` ו-`dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) או `ascii`. |

הערכים שלו עצמו מוצבים אחרי הבנייה (`spinner.interval = 0`), ולא מועברים כארגומנטים בשם.

## ראו גם

- [`Spinner` בתיעוד הספרייה](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) לעבודה שאורכה ידוע
- [Timer](timer.md), שרץ על אותו שעון
