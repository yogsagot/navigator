<!-- source: 211bd575d6ff -->
# לולאת האירועים

הכול רץ על לולאת asyncio אחת, שהבעלים שלה הוא [`Application`](../../reference/navkit/application.md#application).
מטפלים, אפקטים, טיימרים והציור עצמו מקבלים כולם תור עליה; רק עבודה מול הדיסק והרשת עוברת לתהליכונים (threads).

## הפעלה ועצירה

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) חוסם עד שנקרא
[`exit(result)`](../../reference/navkit/application.md#applicationexit), ומחזיר את `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) הוא אותו הדבר בצורת coroutine, עבור קוד
קורא שכבר יש לו לולאה.

## סבב אחד של הלולאה

כל סבב לוקח **כל אירוע שממתין בתור** (אצווה), משגר אותם בזה אחר זה, מריץ את האפקטים הריאקטיביים שהם הכניסו לתור,
ואז מצייר פריים **אחד**. הפריים מושווה לקודם, כך שנכתבים רק התאים שהשתנו. הדבקה או גרירת עכבר עולות ציור מחדש
אחד, לא אחד לכל אירוע.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

ווידג'ט מבקש ציור מחדש בעזרת [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); השמה לאחת
מהתכונות הריאקטיביות שלו עושה זאת בשבילכם.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.keys_seen = 0
        self.renders = 0

    def render(self, surface):
        self.renders += 1
        surface.draw_text(0, 0, str(self.keys_seen), self.style)

    async def on_key(self, event):
        self.keys_seen += 1
        self.invalidate()  # a plain attribute changed, so say so
        return True


def burst(app):
    for _ in range(5):  # posted together: one batch
        app.post_event(KeyEvent("a", "a"))


counter = Counter()
run_app(Application(counter, terminal=FakeTerminal()), [burst])
assert counter.keys_seen == 5
assert counter.renders == 2  # the first frame, then one for the whole batch
```

## שליחת אירועים

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) מכניס אירוע לתור כאילו המסוף שלח אותו. הוא
מצטרף לאצווה הנוכחית. מתהליכון אחר השתמשו במקום זאת
ב-[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## מטפלים הם `async def`

כל מתודת `on_*` נקראת עם await, ולכן היא חייבת להיות `async def`; `def` רגיל נדחה כבר כשהמחלקה נוצרת.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

ל-hooks של מחזור החיים שאי אפשר לחכות להם (await) במקום שבו הם נקראים אין שם `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted)
ו-[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) הן מתודות רגילות.

## מטפל מתחיל עבודה; הוא אינו מחכה לה

הלולאה מציירת רק אחרי שהמטפל חוזר. מטפל שמחכה (await) למשהו שרק לחיצת מקש מאוחרת יותר תפתור -- התשובה של תיבת
דו-שיח -- תוקע את הלולאה: תיבת הדו-שיח לעולם אינה מצוירת והמקש לעולם אינו מגיע. התחילו עבודה כזו בעזרת
[`spawn()`](../../reference/navkit/widget.md#widgetspawn) וחזרו.

```python
class Panel(Widget):
    async def on_key(self, event):
        if event.matches("f8"):
            self.spawn(self._erase())  # returns at once; the dialog opens in the next frame
            return True
        return False

    async def _erase(self):
        if await ConfirmDialog().execute(self.application):  # fine: not inside a handler
            ...
```

`Dialog.execute()` זורק חריגה אם מחכים לו (await) בתוך מטפל, במקום להיתקע. היישום שומר משימה שהופעלה ב-spawn,
מבטל אותה כשהוא נעצר, וחריגה ממנה מדווחת כמו חריגה של מטפל.

<!-- test -->
```python
import asyncio

from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, Until, run_app


class Slow(Widget):
    status: str = reactive("idle")

    def render(self, surface):
        surface.draw_text(0, 0, self.status, self.style)

    async def on_key(self, event):
        self.status = "working"
        self.spawn(self._work())
        return True

    async def _work(self):
        await asyncio.sleep(0.05)
        self.status = "done"  # a reactive write: the next frame shows it


widget = Slow()
terminal = FakeTerminal()
run_app(Application(widget, terminal=terminal),
        [KeyEvent("x", "x"), Until(lambda app: widget.status == "done")])
assert "working" in terminal.frames[1]  # painted while the task was still asleep
```

## טיימרים

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) מחכה (await) לפונקציית
callback (קריאה חוזרת) `async` כל *seconds* שניות; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
פעם אחת. שתיהן מחזירות [`Repeat`](../../reference/navkit/application.md#repeat) שאפשר לבטל ב-`cancel()`. כל תקתוק
רץ בתוך אצווה כמו אירוע, כך שהאפקטים מורצים ופריים אחד מצויר אחריו.

הפעילו את הטיימר של ווידג'ט ב-`mounted()` ובטלו אותו ב-`unmounting()`:

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, Until, run_app


class Ticker(Widget):
    ticks: int = reactive(0)

    def mounted(self):
        self._repeat = self.application.call_every(0.01, self._tick)

    def unmounting(self):
        self._repeat.cancel()

    async def _tick(self):
        self.ticks += 1

    def render(self, surface):
        surface.draw_text(0, 0, f"{self.ticks} ticks", self.style)


ticker = Ticker()
run_app(Application(ticker, terminal=FakeTerminal()), [Until(lambda app: ticker.ticks >= 3)])
```

## שום דבר שעלול לחכות לדיסק אינו רץ על הלולאה

דיסק איטי או נקודת עיגון רשת מתה אסור שיקפיאו את המסך. קריאה, כתיבה ורישום תוכן תיקיות עוברים לתהליכון; הלולאה
רק מקבלת את התשובה. קריאות מערכת בודדות וזולות על נתיב שהמשתמש זה עתה ציין הן היוצא מן הכלל.

לקריאה קטנה של ווידג'ט השתמשו ב-[`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` קורא ל-`func(*args)` בתהליכון, ואז ל-`done(outcome)` על הלולאה, ומעיר את
היישום כדי שהשינוי יצויר. כשאין יישום רץ, הוא עונה מיד.

<!-- test -->
```python
from pathlib import Path

from navkit.application import Application
from navkit.reactive import reactive
from navkit.widget import Widget
from navml.background import Background
from navigator.testing import FakeTerminal, Until, run_app

READS = Background("preview", workers=2)


class Preview(Widget):
    text: str = reactive("")

    def __init__(self, path, **kwargs):
        super().__init__(**kwargs)
        self.path = path

    def load(self):  # from a handler, an effect or mounted()
        READS.run(self, Path.read_text, self.path, done=self._arrived)

    def _arrived(self, outcome):  # on the loop
        try:
            self.text = outcome.result()
        except OSError as error:
            self.text = str(error)

    def render(self, surface):
        surface.draw_text(0, 0, self.text or "Reading...", self.style)


Path("notes.txt").write_text("first line")
preview = Preview(Path("notes.txt"))
run_app(Application(preview, terminal=FakeTerminal()),
        [lambda app: preview.load(), Until(lambda app: preview.text)])
assert preview.text == "first line"
```

התהליכון רשאי לגעת בערכים פשוטים בלבד, לעולם לא בתכונה ריאקטיבית או בווידג'ט: העבירו את התוצאה ל-`done`.

לפעולה ארוכה עם תיבת התקדמות יש ל-Navigator את
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). הוא מריץ את `func`
בתהליכון ופותח את התיבה רק אם העבודה נמשכת יותר מרגע; הכפתור *ביטול* של התיבה עוצר את
ה-[`Job`](../../reference/navigator/lib/system/job.md#job), שהעובד בודק.

```python
from navigator.lib.system.job import Job, Stopped
from navigator.lib.system.progress import run_with_progress
from navigator.widgets.editor.loading import progress_box


async def _count_lines(self, path):  # spawned from a handler
    job = Job()
    job.position = job.total = 0  # what progress_box shows; a FileJob keeps them up to date
    job.cancellable = True

    def work():
        count = 0
        with open(path, "rb") as file:
            for count, _ in enumerate(file, 1):
                if job.stopped:
                    raise Stopped
        return count

    try:
        lines = await run_with_progress(self.application, work, job, lambda: progress_box(job, "Counting"))
    except Stopped:
        return
    ...
```

בתוך משימה שהופעלה ב-spawn, `await asyncio.to_thread(func)` היא הצורה הפשוטה כשאין צורך בתיבה.

## כשמשהו נכשל

חריגה ממטפל, מאפקט, מטיימר, ממשימה שהופעלה ב-spawn או מ-`render()` של ווידג'ט מגיעה אל
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). כברירת מחדל היישום נעצר
ו-[`run()`](../../reference/navkit/application.md#applicationrun) זורק את השגיאה אחרי שהמסוף שוחזר. דרסו את
[`report_error()`](../../reference/navkit/application.md#applicationreport_error) כדי להציג אותה, והחזירו `True` כדי
להמשיך, כפי ש-Navigator עושה עם תיבת השגיאה שלו.
