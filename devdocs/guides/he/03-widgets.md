<!-- source: 80b88576cd08 -->
# ווידג'טים

[`Widget`](../../reference/navkit/widget.md#widget) הוא מלבן בתוך עץ. הוא מצייר את התאים שלו בעצמו, יכול לקבל
את המקלדת, ומקבל את אירועי העכבר שמכוונים אליו. כל מה שעל המסך, מהמסגרת של שורה בלוח ועד שולחן העבודה כולו, הוא
ווידג'ט.

## גאומטריה

`x`, `y`, `width` ו-`height` הם ריאקטיביים ו**יחסיים להורה**. השורש יושב בראשית המסך.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

היישום קורא ל-[`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) על השורש בכל שינוי גודל.
כברירת מחדל ווידג'ט תופס את כל השטח ומעביר אותו לילדיו, ועוקף כל צד שיש עליו קישור. לכן **ווידג'ט שממוקם
מ-Python מקשר את הצדדים שלו** במקום לבצע להם השמה, אחרת הפריסה הראשונה תעשה אותו גדול כמו ההורה שלו:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent)
ו-[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) הם קיצורים ל[קישורים](04-reactive.md); כל צורה
אחרת היא `bind()` משלכם:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

בסימון, הגאומטריה נכתבת כמאפיינים וכ-`anchors:`, וכולה מקושרת.

## ציור

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) מצייר את הווידג'ט אבל לא את ילדיו.
ה-[`Surface`](../../reference/navkit/screen.md#surface) מכסה בדיוק את הווידג'ט, אז ציירו החל מ-`0, 0`; אי אפשר
להגיע לשום דבר מחוצה לו.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) ממלא מלבן.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) מצייר מחרוזת אחת
  ומחזיר את מספר התאים שנוצלו.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) מצייר מחרוזת אחת בכמה
  סגנונות, שניתנים כזוגות `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) מצייר מסגרת.

**ציירו טקסט בעזרת `draw_text`/`draw_runs`, לעולם לא תא אחר תא.** הן פורסות עברית וערבית, תווים רחבים וסימנים
מצטרפים, ומשקפות על מסך מימין לשמאל. כיתוב עם אות מודגשת הוא קריאה אחת ל-`draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

הצבעים באים מגיליון הסגנונות: `self.style` לווידג'ט, `self.part_style("row", selected=True)` לחלק בעל שם שהוא
מצייר (ראו [גיליונות סגנונות](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) מצייר מעל הילדים, לקישוט שחייב להיות
מעליהם.

## העץ

[`add(child)`](../../reference/navkit/widget.md#widgetadd) מוסיף את הילד בסוף ומחזיר אותו; הילד האחרון נמצא
למעלה. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) מנתק אותו ואת כל מה שמתחתיו. `parent`
ו-`children` הם מה שהם אומרים.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

אפשר גם לתת לילד את ההורה שלו בבנאי: `Label(parent=dialog)`.

## מחזור החיים: `mounted()` ו-`unmounting()`

ווידג'ט *מעוגן* (mounted) כל עוד הוא נמצא בעץ של יישום
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) נקראת ברגע שהוא מצטרף (ההורים קודם);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) רגע לפני שהוא עוזב (הילדים קודם). שתיהן
מתודות סינכרוניות רגילות.

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

גם אפקטים נוצרים ב-`mounted()`; `remove()` משחרר אותם (ראו [ערכים ריאקטיביים](04-reactive.md)).

## מיקוד

מקשים הולכים אל [`Application.focused`](../../reference/navkit/application.md#applicationfocused). ווידג'ט שרוצה
אותם מציב `can_focus = True` ולוקח את המקלדת בעזרת [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) מתקדם לאורך סדר הטאבים (ווידג'טים גלויים
שיכולים לקבל מיקוד, לפי סדר העץ).

מקש הולך קודם לווידג'ט שבמיקוד, ואז לכל אחד מאבותיו, עד שמטפל מחזיר `True`. כששום דבר אינו במיקוד, הוא מגיע
רק לשורש.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

הציבו את `can_focus` ב-`__init__` או בסימון, לעולם לא כתכונת מחלקה רגילה: זו הייתה מסתירה את התכונה
הריאקטיבית.

## מקשים והעכבר

`on_key` מקבל [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` הוא המקש כולו (`"ctrl+shift+f6"`),
`matches()` משווה עם תיאורי מקשים, `char` הוא הטקסט שהוקלד, `is_printable` אומר אם להכניס אותו.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` מקבל [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) **בקואורדינטות של
הווידג'ט עצמו**. זה כל דיווח של העכבר, כולל תזוזות וגלגלת, אז בדקו את `action` ואת `button`. לחיצה כפולה מגיעה
כ-`DoubleClickEvent` (`on_double_click`) אחרי הלחיצה שלה; הדבקה כ-`PasteEvent` (`on_paste`), שמוצעת לנתיב
המיקוד כמו מקש.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

מקשים שמוקצים לפקודות הם כלי טוב יותר מ-`on_key` ארוך; ראו
[אירועים, פקודות ומקשים](05-events-commands-keys.md).

## ווידג'טים מודאליים ושכבות עליונות

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) מוסיף ווידג'ט כילד האחרון של
השורש, מעל הכול. ווידג'ט עם `modal = True` לוקח את כל הקלט כל עוד הוא מעוגן: המיקוד נשאר בתוכו, לחיצות מחוצה לו
אינן מגיעות לשום דבר, וטבלת המקשים של היישום עצמו זזה הצידה. הסרתו מחזירה את המיקוד.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

תיבות דו-שיח, חלונות ותפריטים בנויים על זה; `Dialog.execute()` של navml מוסיף את עצמו כשכבה עליונה ועונה כשהוא
נסגר ([תיבות דו-שיח ופקדים](09-dialogs-and-controls.md)). הגאומטריה של תיבת דו-שיח חייבת להיות מקושרת מאותה
סיבה כמו של החלון הקופץ כאן.

## הסמן

הסמן של המסוף מוצג רק במקום שבו ווידג'ט על נתיב המיקוד מבקש אותו.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) מחזיר `(x, y)` בקואורדינטות של
הווידג'ט עצמו, או `None`. הצורה שלו היא מאפיין הסגנון [`caret`](../../reference/navkit/widget.md#widgetcaret).

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
