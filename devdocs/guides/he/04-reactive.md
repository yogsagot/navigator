<!-- source: 6222934c4d1d -->
# ערכים ריאקטיביים

תכונה ריאקטיבית נראית כמו תכונה רגילה, אבל זוכרת מי קרא אותה. שנו אותה, וכל מה שנגזר ממנה אינו מעודכן עוד;
הווידג'טים שציירו אותה מציירים מחדש. כל זה נמצא ב-[`navkit.reactive`](../../reference/navkit/reactive.md).

| הצהרה | מה היא |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | מקור: ערך שאתם מבצעים לו השמה |
| [`computed`](../../reference/navkit/reactive.md#computed) | ערך שנגזר מאחרים, ומחושב מחדש כשקוראים אותו אחרי שהם השתנו |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | תכונה ריאקטיבית של *מופע אחד* שעוקבת אחרי ביטוי |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | תופעת לוואי שרצה שוב אחרי שהקלטים שלה משתנים |

## `reactive` ו-`computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

כל אובייקט עם `__dict__` יכול לשאת אותן; על [`Widget`](../../reference/navkit/widget.md#widget), שינוי בכל תכונה
ריאקטיבית מבקש ציור מחדש. ערך ברירת מחדל שניתן לשנות (mutable) נותנים בעזרת `factory=`:
`entries: list = reactive(factory=list)`.

**כתיבה נבדקת מול ה-annotation.** `count: int = reactive(0)` דוחה `str`
ב-[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (שהיא `TypeError`). הגדירו
את ה-annotation כ-`Any`, או השמיטו אותו, כדי לדלג על הבדיקה.

## יש להחליף אוספים

שינוי מורגש כשמבצעים לתכונה השמה של ערך *אחר*. שינוי רשימה במקום והשמתה בחזרה אינם משנים דבר.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## ערך מחושב אינו רשאי לכתוב

ערך מחושב הוא טהור: הוא עשוי לרוץ מחדש בכל רגע, אפילו באמצע ציור. השמה לתכונה ריאקטיבית מתוכו זורקת
[`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). לשם כך השתמשו באפקט.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## קישורים

`obj.attr = bind(lambda obj: ...)` גורם לתכונה של מופע אחד לעקוב אחרי ביטוי. הביטוי מקבל את האובייקט שהתכונה
שייכת לו; הוא רץ בעצלות ורץ שוב רק כשמשהו שהוא קרא השתנה. לזה מתקמפלים ביטויי המאפיינים של הסימון.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **השמת ערך על קישור חי זורקת חריגה.** קודם `unbind()`, או השמה של `bind()` אחר כדי להחליף אותו.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  ו-[`peek()`](../../reference/navkit/reactive.md#peek) מציינים את התכונה לפי תכונת המחלקה שלה (`Widget.width`),
  לא לפי מחרוזת.
- `bind()` על תכונה שאינה ריאקטיבית פשוט נשמר: שום דבר אינו עוקב. ה-repr שלו, `<unassigned binding ...>`, מסגיר
  זאת.
- מאפיין של ווידג'ט שהווידג'ט עצמו מנווט בו, כמו `path` של לוח, אינו יכול להיות מקושר: מבצעים לו השמה כשהמשתמש
  זז. תנו לו ערך התחלתי במקום זאת.

## אפקטים

אפקט רץ פעם אחת מיד (כך הוא לומד מה הוא קורא), ואז שוב אחרי שאחד מהערכים האלה משתנה. הוא רץ **אחרי אצוות
האירועים, לפני הציור**, לעולם לא באמצע מטפל. הוא רשאי לבצע השמות, לקרוא מהדיסק דרך תהליכון, או כל דבר אחר.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**אפקטים שייכים ל-`mounted()`** בכל ווידג'ט שאפשר להסיר ולהחזיר:
[`remove()`](../../reference/navkit/widget.md#widgetremove) משחרר את האפקטים של כל תת-העץ, וכשווידג'ט מוחזר
הוא מעוגן שוב. `effect()` מחזיר ידית שה-`dispose()` שלה עוצר אותו מוקדם יותר.

השתמשו ב-[`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) כדי לקרוא ערך בתוך אפקט בלי להיות תלויים
בו, בדרך כלל את התכונה שהאפקט עומד לבצע לה השמה.

## בדיקות בלי יישום

כשאין לולאה רצה, שום דבר אינו מריץ את האפקטים שבתור. בדיקה שמשנה מודל ישירות
קוראת ל-[`settle()`](../../reference/navigator/testing.md#settle) לפני שהיא בודקת טענות.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
