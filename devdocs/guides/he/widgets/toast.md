<!-- source: 4c2eabd8dc21 -->
# Toast

מילה חולפת: תיבה ממוסגרת קטנה שאומרת שמשהו קרה, שהעתקה ברקע הסתיימה, ונעלמת מעצמה אחרי כמה שניות או בלחיצה. היא אף פעם לא מקבלת את המקלדת ואינה מחכה לתשובה; לשם כך השתמשו ב-[Dialog](dialog.md).

![הודעה קופצת בשם Copy שאומרת 12 files copied, בפינה הימנית התחתונה של המסך](../../en/widgets/shots/toast.svg)

## בסימון

הודעה קופצת נוצרת כשמשהו קורה, ולכן מציגים אותה ממטפל ולא מכריזים עליה. ובכל זאת חלון יכול לתת לה מקום משלה:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` שומר הודעה קופצת מוכרזת לתמיד. הודעה שנעלמה מעצמה הייתה מוסרת מהעץ, ולסימון לא היה נשאר מה להציג בפעם הבאה.

## ב-Python

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

הוסיפו אותה לווידג'ט שמעליו היא מוצגת, בדרך כלל השורש: `app.root.add(toast)`. הגובה והרוחב שלה מקושרים, לא מושמים, אחרת הפריסה של השורש עושה אותה גדולה כמו המסך; קשרו גם את `x` ואת `y` כדי לשמור אותה בפינה גם כשגודל המסך משתנה. היא סופרת את ה-`seconds` שלה מרגע שעוגנה, ומסירה את עצמה כשהן חולפות או כשלוחצים עליה; תנו ל-`gone` פונקציה כדי לשמוע על כך, למשל כדי לצופף ערימה של הודעות כאלה:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` מסיר אחת מיד.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `text` | `""` | מה שהיא אומרת, בשורה אחת. |
| `title` | `""` | על הקצה העליון, כמו כותרת של חלון. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | כמה זמן היא נשארת; `0.0` או פחות עד שלוחצים עליה. מספר עשרוני: `seconds=0` נדחה. |
| `natural_width` | מחושב | כמה רחבה היא רוצה להיות: הטקסט עם רווח ומסגרת משני צדיו, או המקום שהכותרת צריכה. |
| `gone` | `None` | נקראת עם ההודעה הקופצת אחרי שנעלמה. |

הגובה שלה 3 שורות. לחיצה שמאלית עליה מסלקת אותה. הצבעים שלה הם של הכלל `Toast` בגיליון הסגנונות, ובערכות הצבעים של Navigator אלה הצבעים של הרמז (tooltip).

## ראו גם

- [`Toast` בתיעוד הספרייה](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), התיבה האחרת שבאה והולכת מעצמה
- [Dialog](dialog.md) להודעה שמחכה לתשובה
