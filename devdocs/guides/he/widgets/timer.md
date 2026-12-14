<!-- source: 2693d2f09389 -->
# Timer

ווידג'ט בלתי נראה ששולח `TimerEvent` כל `interval` אלפיות שנייה, כדי שמה שהוא נמצא בתוכו יטפל בו בתור `on_timer`. הוא לא מצייר כלום ולא תופס מקום: שימו אותו בעץ והוא מתקתק כל עוד הוא מעוגן.

![תיבת דו-שיח שאומרת שהיא נסגרת בעוד 10 שניות, והטקסט שלה מתעדכן על ידי טיימר](../../en/widgets/shots/timer.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

הטיימר משנה מאפיין, והטקסט שמקושר אליו עוקב. שורת `on_timer:` בסימון היא משפט שרץ בכל תקתוק; כדי לציין מתודה במקום זאת, תנו לטיימר `id` וכתבו `on_<id>_timer` בחצי הכתוב ביד.

## ב-Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` יוצא החוצה מהטיימר כמו כל אירוע שנשלח, כך שהווידג'ט הקרוב ביותר שיש לו `on_timer` מקבל אותו; החזירו `True` כדי לומר שהוא טופל. תקתוק מגיע דרך תור האירועים, כך שהמטפל רץ באצווה כמו זה של מקש, ומה שהוא משנה מצויר בפריים הבא.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `interval` | `1000` | אלפיות שנייה בין אירועים. `0` או פחות עוצר אותו; שינוי מתחיל את הספירה מחדש. |

| אירוע | מטפל | מה הוא נושא |
|---|---|---|
| `TimerEvent` | `on_timer` | כלום. |

הוא סופר רק כל עוד הוא מעוגן: מהרגע שהוא מצטרף לעץ חי, או מהרגע שהיישום מתחיל עבור עץ שעוגן לפני כן, עד שהוא מוסר. החזרתו מתחילה ספירה חדשה. השעון שלו הוא `call_every` של היישום; השתמשו בו ישירות לחזרה שאינה צריכה ווידג'ט.

## ראו גם

- [`Timer` בתיעוד הספרייה](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), שמסתובב על אותו שעון
- [אירועים, פקודות ומקשים](../05-events-commands-keys.md) על הדרך שבה אירוע שנשלח עובר
