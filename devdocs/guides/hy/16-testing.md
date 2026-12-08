<!-- source: f02053352a6d -->
# Թեստավորում

Navigator-ի թեստերը գործարկում են իրական հավելվածը առանց էկրանի (headless). կեղծ տերմինալը գրանցում է այն, ինչ
կնկարվեր, իսկ իրադարձությունները ոչ թե մուտքագրվում են, այլ ուղարկվում են ցիկլին։ Այստեղ նկարագրված ամեն ինչ
գտնվում է [`navigator.testing`](../../reference/navigator/testing.md) մոդուլում, որը `tests/conftest.py` ֆայլը
վերաարտահանում է, իսկ հավելումներն ուղղակիորեն ներմուծում են։

## Թեստերի գործարկումը

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` հրամանն ավարտվում է 0 կոդով՝ անկախ արդյունքից. կարդացեք ամփոփիչ տողը։

## Navigator առանց էկրանի

Կառուցեք `Navigator` [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) օբյեկտով և այն հանձնեք
[`run_app()`](../../reference/navigator/testing.md#run_app) ֆունկցիային գործողությունների ցուցակի հետ միասին։ `run_app`
ֆունկցիան գործարկում է ցիկլը, հերթով կիրառում գործողությունները, հետո փակում է հավելվածը և վերադառնում։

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

Navigator-ի սեփական թեստային հավաքածուում `tests/conftest.py` ֆայլի autouse ֆիքստուրաներն արդեն անում են այն, ինչ
անում է `Sandbox` դասը (դատարկ `:memory:` տվյալների բազա, լռելյայն կարգավորումներ, XDG թղթապանակներ `tmp_path`
թղթապանակում, հուկերի բաժանորդների բացակայություն), ուստի այնտեղ թեստը միայն կառուցում է հավելվածը.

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

## Գործողություններ

Յուրաքանչյուր գործողություն հետևյալներից մեկն է.

| Գործողություն | Ինչ է անում `run_app` ֆունկցիան |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | ուղարկում է այն, ապա սպասում, մինչև այն մշակվի և նկարվի |
| հավելվածն ընդունող կանչելի օբյեկտ | կանչում է այն ցիկլում, ապա սպասում նույն ձևով |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | սպասում է, մինչև `predicate(app)` պայմանը ճշմարիտ լինի. ժամանակի սպառումից հետո թեստը ձախողվում է |

Ստեղները անվանվում են այնպես, ինչպես ստեղների աղյուսակներում. `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`։ Մուտքագրված նիշին անհրաժեշտ է իր տեքստը. `KeyEvent("n", "n")`։

Մեկ կանչելի օբյեկտից ուղարկված իրադարձությունները հայտնվում են մեկ խմբաքանակում. հենց այդպես է թեստավորվում «մեկ
կադր մեկ խմբաքանակի համար» վարքը։ Գործողության մեջ նետված բացառությունը ձախողում է թեստը այդ բացառությամբ։ `run_app`
ֆունկցիան վերադարձնում է այն, ինչ տրվել է `app.exit(result)` կանչին։

## Հոսքում կատարվող աշխատանքի սպասումը

`run_app` ֆունկցիան սպասում է ուղարկված իրադարձություններին, բայց ոչ այն աշխատանքին, որը իրադարձությունը միայն
սկսել է. ֆայլի ընթերցում, պատճենում, մշակիչի գործարկած երկխոսության պատուհան։ Արդյունքին սպասեք `Until`
օբյեկտով, երբեք՝ դատարկ քայլերի գուշակված քանակով։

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

- [`IDLE`](../../reference/navigator/testing.md#idle). `spawn` մեթոդով սկսված յուրաքանչյուր առաջադրանք ավարտվել է։
  Նախատեսված չէ բաց մնացած երկխոսության պատուհանի համար, որն ինքն իրեն երբեք չի ավարտվում։
- [`LISTED`](../../reference/navigator/testing.md#listed). յուրաքանչյուր վահանակի ցուցակն արդեն տեղում է։
  Օգտագործեք այն վահանակը տեղափոխելուց, վերադասավորելուց կամ որոնմամբ լրացնելուց հետո։
- `app.modal` հատկությունը վերևում գտնվող երկխոսության պատուհանն է կամ None։

## Ցիկլը ինքնուրույն կառավարելը

Հավելվածի հետ ավելի երկար «զրույցի» համար գործարկեք `run_async()` մեթոդը ձեր սեփական կորուտինում և սպասեք
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) և
[`handled()`](../../reference/navigator/testing.md#handled) ֆունկցիաներով.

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

`handled(app)` ֆունկցիան սպասում է, մինչև ուղարկված բոլոր իրադարձությունները մշակվեն և նկարվեն. սա այն է, ինչին
պետք է սպասել, երբ ստեղնը ենթադրաբար տեսանելի ոչինչ չպետք է փոխի։

## Վիջեթի կամ մոդելի ուղղակի թեստավորումը

Առանց աշխատող ցիկլի ոչինչ չի դատարկում ռեակտիվ էֆեկտների հերթը։ Թեստը, որն ուղղակիորեն փոխում է վիջեթի մոդելը,
գործողության և ստուգման միջև կանչում է [`settle()`](../../reference/navigator/testing.md#settle) ֆունկցիան, ինչպես
ցիկլը կաներ խմբաքանակների միջև.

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

Վիջեթի էֆեկտները սկսվում են `mounted()` մեթոդում, ուստի այն նախ պետք է լինի կենդանի ծառում. դարձրեք այն
`Application` օբյեկտի արմատը կեղծ տերմինալի վրա։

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

`run_app` ֆունկցիայով անցնող թեստերին `settle()` երբեք պետք չէ։ Մեկ async մշակիչ ուղղակիորեն կանչելու համար
`awaited(coro)` ֆունկցիան այն կատարում է մինչև վերջ։

## Կադրեր, թե նկարման անցումներ

`FakeTerminal.frames` ցուցակը ստանում է մեկ տարր յուրաքանչյուր դատարկման (flush) համար, որը ինչ-որ բան է գրել.
`FakeTerminal.painted` հատկությունը դրանց բոլորի միացումն է։ Վիջեթի սեփական նկարումների հաշվիչը նկարման անցումների
քանակն է։ Անցումը, որը ոչ մի բջիջ չի փոխում, ոչինչ չի գրում, ուստի երկուսը տարբերվում են. ստուգեք այն, որը նկատի
ունեք։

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

`FakeTerminal` դասը գրանցում է նաև այն, ինչ հավելվածը խնդրում է տերմինալից. `bells`, `clipboard`,
`notifications`, `title`։

## Տվյալների բազան թեստերում

Յուրաքանչյուր թեստ ստանում է դատարկ `:memory:` տվյալների բազա (`_fresh_database` ֆիքստուրան. `Sandbox` դասն անում է
նույնը)։ Մոդելներն օգտագործվում են այնպես, ինչպես հավելվածում՝ իրենց դասի միջոցով.

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Թեստի գրածից ոչինչ չի հասնում `~/.local/state/navigator/navigator.db` ֆայլին. ֆայլ բացում է միայն `main()`
ֆունկցիան։

## Մրցավազքերի բացահայտումը

Միջավայրի երկու փոփոխականը հոսքերի ժամանակացույցը թշնամական են դարձնում, այնպես որ հաջողության վրա հույս դնող թեստը
ձախողվում է ամեն անգամ, այլ ոչ թե հարյուր գործարկումից մեկում.

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` փոփոխականը հետաձգում է հոսքերի լողավազան (thread pool) ուղարկված ամեն ինչ
  (`asyncio.to_thread`, `Background`) և navkit-ի, navml-ի կամ Navigator-ի յուրաքանչյուր հոսք։ Գործարկեք այն այնպիսի
  թեստ գրելուց հետո, որը ինչ-որ բան բացում, կարդում, պահպանում կամ ցուցակագրում է։
- `NAVIGATOR_SLOW_SCANS=1` փոփոխականը դրանց ավելացնում է վահանակների թղթապանակների սկանավորումները։ Թեստին, որը
  ձախողվում է միայն դրա հետ, անհրաժեշտ է `LISTED`։

## Իրական տերմինալի վրա

Այն, ինչ կեղծ տերմինալը չի կարող ցույց տալ (raw ռեժիմ, իրականում ուղարկված escape կոդերը, `SIGWINCH`), թեստավորվում է
`python -m navigator` հրամանը pty-ի վրա գործարկելով։ `tests/test_pty_end_to_end.py` ֆայլն անում է հենց դա և բաց է
թողնվում, քանի դեռ այն չեն խնդրել.

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Օրինաչափությունը. fork արեք pty-ի վրա, սահմանեք դրա չափը, գրեք ստեղների բայթերը, կարդացեք վերադարձվածը և այն
փոխանցեք `pyte` գրադարանին։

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

Երեխա պրոցեսին տվեք իր սեփական `--database` և `--config` ընտրանքները, և միջավայր, որի `HOME` և `XDG_*`
փոփոխականները ցույց են տալիս ժամանակավոր թղթապանակի ներսը, որպեսզի այն ձեր ոչ մի բանին չդիպչի։
