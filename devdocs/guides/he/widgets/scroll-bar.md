<!-- source: ced21dbcbf18 -->
# ScrollBar

פס עם חץ בכל קצה ואגודל (thumb) שמראה היכן תצוגה נמצאת בתוך משהו ארוך ממנה: ה-`TScrollBar` של Turbo Vision. זהו אמצעי לעכבר, והוא לעולם אינו מקבל את המקלדת; למקשים אחראית התצוגה שלצדו. ל-[ListViewer](list-viewer.md) כבר יש פס כזה; העמוד הזה מיועד לתצוגה משלכם.

![פס גלילה אנכי ופס גלילה אופקי בתיבת דו-שיח](../../en/widgets/shots/scroll-bar.svg)

## בסימון

**פס גלילה שולח אירוע במקום לזוז בעצמו.** לחיצה, גרירה או גלגלת מעלים `ScrollEvent` שנושא את הערך המבוקש; הבעלים מחליט, ומזיז את הפס (ואת התצוגה שלו) על ידי הצבת `value`:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

`value` מקושר (`value: parent.top`) הוא הצורה הרגילה: המטפל מזיז במקום זאת את מה שהוא מקושר אליו.

## ב-Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` מבקש את אותו הדבר מהקוד: הוא שולח אירוע, ואינו מזיז דבר.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` או `horizontal`. |
| `value` | `0` | היכן התצוגה מתחילה, מ-0 עד `maximum`. |
| `maximum` | `0` | ה-`value` הגדול ביותר. אפס: אין מה לגלול, מסילה מלאה ובלי אגודל. |
| `page` | `1` | כמה לחיצה על המסילה מזיזה, ובאיזה אורך האגודל מצויר. |
| `step` | `1` | כמה לחיצה על חץ מזיזה. |

| מאפיין סגנון | ברירת מחדל | מה הוא |
|---|---|---|
| `chars` | של המסוף | מאילו תווים מצוירים החצים, המסילה והאגודל. |

החלקים שלו הם `arrow` ו-`thumb`, כדי שגיליון סגנונות יוכל לצבוע אותם בנפרד מהמסילה.

## אירועים והעכבר

| אירוע | נושא | מתי |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: לאן המשתמש ביקש להגיע | לחיצה, גרירת האגודל, הגלגלת |

- לחיצה על חץ מזיזה ב-`step`, על המסילה ב-`page`, ושתיהן חוזרות כל עוד הכפתור מוחזק מעל החלק שנלחץ.
- לחיצה על האגודל גוררת אותו: הפס לוקח את העכבר עד השחרור.
- הגלגלת מזיזה שלושה צעדים לכל שנת.

## ראו גם

- [`ScrollBar` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [אירועים, פקודות ומקשים](../05-events-commands-keys.md)
