<!-- source: 78e589ee2582 -->
# ProgressBar

פס שמתמלא ככל שהעבודה מתקדמת: `value` מתוך `total`, מצויר בתווי המד של DOS Navigator, `█` לחלק שהושלם ו-`▒` לשאר. אורכו כפי שקובע מי שממקם אותו; האחוז או המונה שלצדו הם שלכם לכתוב.

![תיבת דו-שיח שמעתיקה קבצים, הפס שלה מלא בשתי חמישיות ו-40% מתחתיו](../../en/widgets/shots/progress-bar.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

קשרו את `value` ואת `total` למה שסופר את העבודה; הפס מצויר מחדש בכל פעם שאחד מהם משתנה.

## ב-Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

עבודה שנעשית בתהליכון (thread) מדווחת לשדות רגילים; העתיקו אותם אל `value` בלולאה (בטיימר, או באירוע שנשלח), אף פעם לא מהתהליכון עצמו.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `value` | `0` | עד כמה העבודה התקדמה. |
| `total` | `0` | עד כמה היא מגיעה. `0` או פחות היא עבודה שאין בה דבר, ומוצגת כגמורה. |
| `fraction` | מחושב | כמה הושלם, מ-0 עד 1. |
| `percent` | מחושב | אחוזים שלמים, מעוגלים כלפי מטה: 100 רק כשהעבודה הסתיימה. |

| מאפיין סגנון | ברירת מחדל | מה הוא |
|---|---|---|
| `chars` | `dos` | התווים: `dos` (`█▒`) או `ascii` (`#.`). |
| החלק `::done` | הסגנון של הווידג'ט | החלק שהושלם, כדי שגיליון יצבע אותו בנפרד מהשאר. |

הגובה שלו הוא שורה אחת כברירת מחדל. כשאין לו `tooltip` משלו, מנוחת העכבר עליו מראה בדיוק כמה הושלם, מתוך כמה, ומה נשאר.

## ראו גם

- [`ProgressBar` בתיעוד הספרייה](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) לעבודה שאי אפשר לדעת מתי תסתיים
- [לולאת האירועים](../02-event-loop.md) לדיווח מתהליכון
