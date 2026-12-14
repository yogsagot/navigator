<!-- source: 9c2100ae9b4a -->
# Tooltip

התיבה שבה מוצג ה-`tooltip` של ווידג'ט: navkit מציב אחת ליד סמן העכבר כשהעכבר נח על ווידג'ט שיש לו רמז (tooltip), ומסיר אותה בקלט הבא. Shift+F11 מציג את הרמז של המקום שבו נמצאת המקלדת, בשביל מסוף שאינו מדווח על סמן נח ובשביל מי שאינו מושיט יד לעכבר. אתם נותנים את הטקסט; היישום יוצר את התיבה.

![תיבת דו-שיח שתיבת הסימון השנייה שלה במיקוד, והרמז שלה מוצג מתחתיה](../../en/widgets/shots/tooltip.svg)

## בסימון

`tooltip` הוא מאפיין של כל ווידג'ט, ולכן הוא שורה אחת בכל מקום שבו הווידג'ט מוכרז:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

אשכול (cluster) מקבל רמז אחד לכל פריט (`tooltips`); פריט שאין לו רמז מציג את ה-`tooltip` של האשכול עצמו. ווידג'ט שאין לו רמז מציג את מה שאומר האב הקדמון הקרוב ביותר שיש לו רמז.

## ב-Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

התמונה היא Shift+F11 שנלחץ על תיבת הסימון השנייה: `app.show_focus_tooltip()` עושה את אותו הדבר מהקוד. ווידג'ט שמצייר כמה דברים עונה לפי מקום, בדריסת `tooltip_at(x, y)`, ומציין היכן נמצאת המקלדת ביניהם עם `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## מקשים ברמז

מחרוזת רגילה מוצגת כפי שהיא, כולל הטילדות, כך שנתיב אף פעם אינו צריך escaping. כדי להבליט מקש בצבע `key` של הרמז, בנו את הטקסט עם `with_keys`, שהופך אותו ל-`Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## מאפיינים

| בכל ווידג'ט | מה הוא |
|---|---|
| `tooltip` | מה שמוצג כשהעכבר נח עליו; `""` לשום דבר. |
| `tooltip_passes` | האם, כשאין לו רמז משלו, הוא נותן לאבות הקדמונים שלו לענות. `False` בפס הגלילה של רשימה. |
| `tooltip_at(x, y)` | הרמז בנקודה בקואורדינטות שלו: `tooltip`, אלא אם נדרס. |
| `tooltip_anchor()` | היכן נמצאת בו המקלדת, בשביל Shift+F11: הסמן, אחרת הפינה. |

| ביישום | מה הוא |
|---|---|
| `tooltip_delay` | אלפיות שנייה שהסמן נח לפני שהתיבה מוצגת. |
| `show_focus_tooltip()` | מציג עכשיו את הרמז של המקלדת; `False` כשאין כזה. |

לווידג'ט `Tooltip` עצמו יש `text` (שורה לכל `\n`) ו-`anchor`, התא של סמן העכבר. הוא ממקם את עצמו תא אחד מתחת ומימין לעוגן, או משמאלו או מעליו כשאחרת היה חוצה את הקצה, ושובר שורות רחבות מהמסך. החלק `::key` שלו צובע מקשים שנקראים בשמם ב-`Markup`.

## ראו גם

- [`Tooltip` בתיעוד הספרייה](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), תיבה שנעלמת מעצמה
- [Widget](widget.md), שבו `tooltip` מוכרז
