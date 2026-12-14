<!-- source: a743ccc0260b -->
# Modal

תיבה קבועה, ממורכזת וממוסגרת שמחזיקה את כל הקלט עד שהיא נסגרת: המסגרת, הכותרת וסמל הסגירה שיש לכל [Dialog](dialog.md), בלי הכפתורים והתשובה. השתמשו בה לתיבה שמראה משהו ומוסרת על ידי הקוד, כמו "נא להמתין"; השתמשו ב-`Dialog` לכל דבר ששואל.

![תיבה מודאלית שאומרת שהיא קוראת תיקייה](../../en/widgets/shots/modal.svg)

## בסימון

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

הגודל מקושר ל-`modal_width` ול-`modal_height`, והתיבה ממורכזת: הציבו את אלה, ואף פעם לא את `width` ו-`height`, אחרת התיבה נמתחת על כל המסך כשהיא מוצגת.

## ב-Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

ל-Modal אין `execute()`: הציגו אותה בעזרת `overlay()` של היישום והסירו אותה בעזרת `close()`. מקשים ולחיצות מחוץ לה לא מגיעים לשום דבר כל עוד היא מוצגת, והמיקוד חוזר למקום שבו היה כשהיא נסגרת.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `title` | `""` | ממורכזת על הקצה העליון, עם רווח מכל צד. |
| `modal_width`, `modal_height` | `50`, `10` | הגודל שהיא מבקשת; היא ממורכזת. |
| `closable` | `True` | האם הפינה `[■]` מצוירת ולחיצה עליה סוגרת את התיבה. |
| `first_focus` | `None` | הפקד שהמקלדת עוברת אליו ראשון, או הראשון בסדר ה-Tab. |
| `help_topic` | `""` | מה F1 מראה כל עוד המקלדת כאן. |

מאפייני סגנון: `border` (`double` כברירת מחדל) והחלקים `::title` ו-`::icon`. Modal מטילה צל.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Alt+letter | מפעיל את הפקד שהכיתוב שלו מסמן את האות הזאת ב-`~` |

Tab ו-Esc שייכים ל-[Dialog](dialog.md); Modal חשופה משאירה אותם לפקדים שלה.

## ראו גם

- [`Modal` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
