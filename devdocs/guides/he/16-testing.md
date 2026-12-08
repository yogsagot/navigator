<!-- source: f02053352a6d -->
# בדיקות

הבדיקות של Navigator מריצות את היישום האמיתי ללא מסך (headless): מסוף מדומה רושם את מה שהיה מצויר, ואירועים נשלחים ללולאה במקום שיוקלדו. כל מה שמתואר כאן נמצא ב-[`navigator.testing`](../../reference/navigator/testing.md), ש-`tests/conftest.py` מייצא מחדש ותוספים מייבאים ישירות.

## הרצת הבדיקות

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` יוצא עם 0 בלי קשר לתוצאה: קראו את שורת הסיכום.

## Navigator ללא מסך

בנו `Navigator` עם [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) והעבירו אותו ל-[`run_app()`](../../reference/navigator/testing.md#run_app) עם רשימת פעולות. `run_app` מפעיל את הלולאה, מבצע את הפעולות לפי הסדר, ואז יוצא מהיישום וחוזר.

<!-- test -->
```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, Until, run_app

files = Path("listing").resolve()
files.mkdir()
for name in ("a.txt", "b.txt", "c.txt"):
    (files / name).write_text(name)

with Sandbox(Path("home").resolve()):        # settings, database, XDG dirs: all throwaway
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    seen = {}
    run_app(app, [
        Until(lambda a: a.manager.left.items),  # the directory is read
        KeyEvent("end"),
        KeyEvent("insert"),                     # tag it
        lambda a: seen.update(cursor=a.manager.left.selected.name, marked=a.manager.left.marked),
    ])

assert seen == {"cursor": "c.txt", "marked": frozenset({"c.txt"})}
assert not app.is_running and app.terminal.frames
```

בתוך חבילת הבדיקות של Navigator עצמו, ה-fixtures האוטומטיים (autouse) ב-`tests/conftest.py` כבר עושים את מה ש-`Sandbox` עושה (מסד `:memory:` ריק, הגדרות ברירת מחדל, תיקיות XDG תחת `tmp_path`, אין מנויים ל-hooks), כך שבדיקה שם רק בונה את היישום:

```python
from conftest import LISTED, FakeTerminal, run_app
from navkit.events import KeyEvent
from navigator.__main__ import Navigator


def test_ctrl_h_hides_dot_files(tmp_path):
    (tmp_path / ".hidden").write_text("x")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24))
    seen = []
    run_app(app, [KeyEvent("h", ctrl=True), LISTED,
                  lambda a: seen.extend(entry.name for entry in a.manager.left.items)])
    assert ".hidden" not in seen
```

## פעולות

כל פעולה היא אחת מאלה:

| פעולה | מה `run_app` עושה |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | שולח אותו, ואז ממתין עד שהוא מטופל ומצויר |
| פונקציה שמקבלת את היישום | קורא לה בלולאה, ואז ממתין באותו אופן |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | ממתין עד ש-`predicate(app)` מתקיים; מכשיל את הבדיקה כשהזמן עובר |

מקשים נקראים בשמות כמו בטבלאות מקשים: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. תו מוקלד צריך את הטקסט שלו: `KeyEvent("n", "n")`.

אירועים שנשלחים מפונקציה אחת נוחתים באצווה אחת, וכך נבדק "פריים אחד לכל אצווה". חריגה בפעולה מכשילה את הבדיקה עם אותה חריגה. `run_app` מחזיר את מה שניתן ל-`app.exit(result)`.

## המתנה לעבודה בתהליכון

`run_app` ממתין לאירועים שנשלחו, לא לעבודה שאירוע רק התחיל: קריאת קובץ, העתקה, תיבת דו-שיח שמטפל הפעיל. המתינו לתוצאה עם `Until`, לעולם לא עם מספר צעדים ריקים שנוחש.

```python
from navigator.testing import IDLE, LISTED, Until

run_app(app, [
    KeyEvent("f7"),
    Until(lambda a: a.modal is not None),          # a box a handler spawned is up
    PasteEvent("reports"),
    KeyEvent("enter"),
    Until(lambda a: (place / "reports").is_dir()), # the result itself
    IDLE,                                          # every spawned task finished (a save, a copy)
    lambda a: a.manager.left.reload(),
    LISTED,                                        # no panel has a directory read in flight
    lambda a: seen.extend(e.name for e in a.manager.left.items),
])
```

- [`IDLE`](../../reference/navigator/testing.md#idle): כל משימה ש-`spawn` התחיל הסתיימה. לא לתיבת דו-שיח שנשארה פתוחה, שלעולם אינה מסתיימת מעצמה.
- [`LISTED`](../../reference/navigator/testing.md#listed): הרשימה של כל לוח הגיעה. השתמשו בו אחרי הזזת לוח, מיון מחדש שלו או מילויו בתוצאות חיפוש.
- `app.modal` היא תיבת הדו-שיח העליונה, או None.

## להריץ את הלולאה בעצמכם

לשיחה ארוכה יותר עם היישום, הריצו את `run_async()` בתוך coroutine משלכם והמתינו עם [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) ו-[`handled()`](../../reference/navigator/testing.md#handled):

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.events import KeyEvent, PasteEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, started, wait_until

files = Path("made").resolve()
files.mkdir()


async def main() -> None:
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    task = asyncio.create_task(app.run_async())
    await started(app, app.manager.left)           # running, painted, the panel listed
    try:
        app.post_event(KeyEvent("f7"))             # Make directory
        await wait_until(lambda: app.modal is not None)
        app.post_event(PasteEvent("reports"))
        app.post_event(KeyEvent("enter"))
        await wait_until(lambda: "reports" in [entry.name for entry in app.manager.left.items])
    finally:
        app.exit()
        await task


with Sandbox(Path("home").resolve()):
    asyncio.run(main())

assert (files / "reports").is_dir()
```

`handled(app)` ממתין עד שכל אירוע שנשלח מטופל ומצויר: למה להמתין כשמקש אמור לא לשנות שום דבר שרואים.

## בדיקת ווידג'ט או מודל ישירות

בלי לולאה רצה, אף אחד אינו מרוקן את תור האפקטים הריאקטיביים. בדיקה שמשנה ישירות את המודל של ווידג'ט קוראת ל-[`settle()`](../../reference/navigator/testing.md#settle) בין הפעולה לבדיקת התוצאה, כפי שהלולאה הייתה עושה בין אצוות:

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Counter:
    value = reactive(0)


counter = Counter()
seen = []
effect(counter, lambda c: seen.append(c.value))   # runs once now

counter.value = 1
assert seen == [0]                                 # queued, not run yet
settle()
assert seen == [0, 1]
```

האפקטים של ווידג'ט מתחילים ב-`mounted()`, ולכן עליו להיות קודם בעץ חי: הפכו אותו לשורש של `Application` על מסוף מדומה.

<!-- test -->
```python
from pathlib import Path

from navkit.application import Application
from navigator.lib.appearance.scheme import default_scheme
from navigator.testing import FakeTerminal, Sandbox, settle
from navigator.widgets.manager.panel.panel import Panel

files = Path("panel").resolve()
(files / "sub").mkdir(parents=True)
(files / "a.txt").write_text("a")

with Sandbox(Path("home").resolve()):
    panel = Panel(files, width=40, height=12)
    panel.stylesheet = default_scheme()
    Application(panel, terminal=FakeTerminal(40, 12))   # mounted: its effects run
    settle()
    assert [entry.name for entry in panel.items] == ["..", "sub", "a.txt"]

    panel.cursor = 99
    settle()                                            # the panel clamps it in an effect
    assert panel.selected.name == "a.txt"
```

בדיקות שעוברות דרך `run_app` לעולם אינן צריכות את `settle()`. כדי לקרוא ישירות למטפל async אחד, `awaited(coro)` מריץ אותו עד סופו.

## פריימים או רינדורים

`FakeTerminal.frames` מקבל רשומה אחת לכל flush שכתב משהו; `FakeTerminal.painted` הוא כולם מחוברים יחד. מונה הרינדורים של הווידג'ט עצמו הוא מספר מעברי הציור. מעבר שאינו משנה אף תא אינו כותב דבר, ולכן השניים שונים: בדקו את זה שאליו אתם מתכוונים.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Pad(Widget):
    renders = 0

    async def on_key(self, event) -> bool:
        self.invalidate()                 # asks for a repaint that paints the same cells
        return True

    def render(self, surface) -> None:
        self.renders += 1
        surface.fill(0, 0, self.width, self.height, "#", self.style)


def burst(app) -> None:
    for key in "abc":                     # three events, one batch
        app.post_event(KeyEvent(key, key))


terminal = FakeTerminal(20, 5)
pad = Pad()
run_app(Application(pad, terminal=terminal), [KeyEvent("x", "x"), burst])

assert pad.renders == 3                   # the first paint, after "x", after the batch
assert len(terminal.frames) == 1          # only the first changed anything
assert "#" in terminal.painted
```

`FakeTerminal` רושם גם את מה שיישום מבקש ממסוף: `bells`, `clipboard`, `notifications`, `title`.

## מסד הנתונים בבדיקות

כל בדיקה מקבלת מסד `:memory:` ריק (ה-fixture `_fresh_database`; `Sandbox` עושה אותו דבר). משתמשים במודלים כמו ביישום, דרך המחלקה שלהם:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

שום דבר שבדיקה כותבת אינו מגיע ל-`~/.local/state/navigator/navigator.db`; רק `main()` פותח קובץ.

## חשיפת מרוצי תהליכונים

שני משתני סביבה הופכים את התזמון של התהליכונים לעוין, כך שבדיקה שסומכת על מזל נכשלת בכל פעם במקום פעם אחת במאה הרצות:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` משהה כל מה שנשלח למאגר תהליכונים (`asyncio.to_thread`, `Background`) וכל תהליכון של navkit, של navml או של Navigator. הריצו אותו אחרי כתיבת בדיקה שפותחת, קוראת, שומרת או מציגה רשימה של משהו.
- `NAVIGATOR_SLOW_SCANS=1` מוסיף את סריקות התיקיות של הלוחות. בדיקה שנכשלת רק איתו צריכה `LISTED`.

## במסוף אמיתי

מה שמסוף מדומה אינו יכול להראות (מצב raw, קודי ה-escape שנשלחים בפועל, `SIGWINCH`) נבדק בהרצת `python -m navigator` על pty. `tests/test_pty_end_to_end.py` עושה זאת ומדולג אלא אם מבקשים אותו:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

התבנית: fork על pty, קביעת הגודל שלו, כתיבת בתים של מקשים, קריאת מה שחוזר והזנתו ל-`pyte`.

```python
import fcntl
import os
import pty
import struct
import sys
import termios

pid, fd = pty.fork()
if pid == 0:                                       # the child: the pty is its tty
    os.execvp(sys.executable, [sys.executable, "-m", "navigator", "--database", "/tmp/t.db",
                               "--config", "/tmp/t.ini", "--on-error", "crash"])
fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", 30, 100, 0, 0))  # rows, columns
os.write(fd, b"\x1bx")                             # Alt+X
output = os.read(fd, 65536)                        # what it painted
```

תנו לתהליך הבן `--database` ו-`--config` משלו, וסביבה שה-`HOME` וה-`XDG_*` שלה מצביעים לתוך תיקייה זמנית, כדי שלא ייגע בשום דבר שלכם.
