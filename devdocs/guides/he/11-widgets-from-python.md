<!-- source: 5d5c54aadec6 -->
# ווידג'טים מ-Python

כל מה שהסימון עושה אפשר לעשות ב-Python: הסימון רק מייצר Python. העמוד הזה בונה, משנה, קושר, מוצא, ממקד ומסיר ווידג'טים בקוד, ומסכם את הכללים שנוטים להכשיל.

## יצירה

כל [`Widget`](../../reference/navkit/widget.md#widget) מקבל את הגאומטריה שלו ואת `parent` כארגומנטים בשם (keyword). רכיב מקבל גם כל מאפיין שהוא מצהיר עליו:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

כל ילד שהסימון של רכיב בונה כבר קיים אחרי הבנאי: `dialog.ok`, `dialog.cancel`, `host.entry`.

## הוספה ומיקום

`parent.add(child)` (או `parent=` בבנאי) מחבר ווידג'ט. ווידג'ט שנוסף לווידג'ט שכבר מוצג על המסך נפרס ומעוגן מיד.

הורה מסוג `Widget` פשוט פורס את הילדים שלו לתוך הגודל שלו עצמו, אלא אם צד מסוים **קשור**. כדי למקם ילד בעצמכם, קשרו אותו:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

ילדים של רכיב בסימון (`Dialog`, `Window`) שומרים על מה שניתן להם: רכיב אף פעם לא פורס את הילדים שלו.

## ווידג'ט משלכם, מורץ ללא מסך

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- כל מטפל `on_*` הוא `async def`; מטפל סינכרוני נדחה כבר כשהמחלקה נוצרת.
- מטפל מחזיר True כשהוא צרך את האירוע.
- תכונה ריאקטיבית שנכתבת בכל מקום שהוא מציירת מחדש את כל מה שקרא אותה.

## שינוי מאפיינים

בצעו השמה לתכונה ריאקטיבית, וכל מה שקורא אותה הולך אחריה. שני דברים נדחים או מתפספסים:

- **השמה מעל קישור פעיל זורקת חריגה.** בטלו את הקישור עם `unbind()` קודם.
- **אוסף צריך להיות מוחלף, לא משונה במקום**, כדי להיחשב כשינוי: `w.items = [*w.items, "new"]`, אף פעם לא `w.items.append("new")`.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` מציין את התכונה לפי ההצהרה שלה (`Widget.width`, `Label.text`), לא לפי מחרוזת.

קישור **מוותר** (yielding) הוא ברירת מחדל שהשמה רגילה מחליפה במקום להידחות. הכיתובים המתורגמים של הסימון קשורים כך, ולכן `dialog.ok.text = "~S~ave"` עובד מעל `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

המראה של ווידג'ט נכתב עם `inline_style` או `merge_style()`; ה-`style` שלו מחושב ואי אפשר לבצע לו השמה.

## אפקטים שייכים ל-`mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) מריץ פונקציה עכשיו, ושוב בכל פעם שמשהו שהיא קראה משתנה. הסרת ווידג'ט מבטלת את האפקטים שלו, לכן ווידג'ט שאפשר להסיר ולהחזיר (כל תיבת דו-שיח, כל חלון) מצהיר עליהם ב-[`mounted()`](../../reference/navkit/widget.md#widgetmounted), שרץ בכל חיבור. שחררו כל דבר שמחוץ לגרף הריאקטיבי (טיימר, תהליך) ב-[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

מחוץ ללולאה רצה, קראו ל-`settle()` מ-`navigator.testing` בין שינוי לבין קריאת מה שאפקט עשה.

## מציאת ווידג'טים

אין שפת שאילתות; העץ הוא תכונות פשוטות.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| כדי להגיע אל | השתמשו ב- |
|---|---|
| ילד מהסימון | ה-`id` שלו כתכונה: `dialog.ok`, `field.entry` |
| העץ | `widget.children`, `widget.parent` |
| היישום | `widget.application` (None עד לחיבור) |
| מה שמחזיק במקלדת | `app.focused` |
| תיבת הדו-שיח או התפריט שלמעלה | `app.modal` |
| החלונות | `desktop.windows()`, `desktop.active_window` |
| הפקדים של תיבת דו-שיח | `dialog.controls()` |

`Widget.name` הוא מה שבורר `#name` בגיליון סגנונות מתאים לו; זה לא מזהה (id).

## מיקוד

[`focus()`](../../reference/navkit/widget.md#widgetfocus) נותן לווידג'ט את המקלדת ועונה אם זה הצליח: לווידג'ט צריך להיות `can_focus`, הוא צריך להיות גלוי, לא מושבת, מחובר, ובתוך תיבת הדו-שיח שלמעלה אם יש כזאת. `app.focus_next()` ו-`app.focus_next(reverse=True)` הם Tab ו-Shift+Tab.

**הזיזו את המיקוד באותה קריאה שמשנה את מה שמוצג**, אף פעם לא מאפקט, שרץ רק אחרי כל אצוות האירועים:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

תיבת דו-שיח או חלון אומרים איזה פקד מקבל את המקלדת ראשון עם `first_focus`, בסימון או כארגומנט בשם.

## הסרה

`parent.remove(child)` מנתק את הילד ואת כל מה שמתחתיו, מריץ את `unmounting()` שלהם, מבטל את האפקטים שלהם ומשחרר את המיקוד אם הוא היה בפנים. אפשר להוסיף את הווידג'ט שוב מאוחר יותר.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## סגירת חלונות ותיבות דו-שיח

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

לעולם אל תסירו תיבת דו-שיח או חלון מההורה שלהם ביד: `close()` גם עונה למי שממתין להם ומפעיל את החלון הבא.

## התחלת תיבות דו-שיח ממטפלים

מטפל שממתין לתיבת דו-שיח מקפיא את התוכנית: הוא מחזיק את הלולאה שהייתה אמורה לצייר את התיבה ולהעביר אליה את המקשים. התחילו את העבודה עם `spawn` וחזרו:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` צריך יישום רץ; הוא זורק חריגה על ווידג'ט שלא מחובר ליישום.
