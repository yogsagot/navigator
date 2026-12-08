<!-- source: f02053352a6d -->
# Testlash

Navigatorning testlari haqiqiy ilovani ekransiz (headless) ishga tushiradi: soxta terminal nima chizilishi
kerakligini yozib oladi, hodisalar esa terilmaydi, siklga yuboriladi. Bu yerdagi hamma narsa
[`navigator.testing`](../../reference/navigator/testing.md) da boʻlib, uni `tests/conftest.py` qayta eksport qiladi,
plaginlar esa toʻgʻridan-toʻgʻri import qiladi.

## Testlarni ishga tushirish

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` natija qanday boʻlishidan qatʼi nazar 0 bilan chiqadi: yakuniy satrni oʻqing.

## Ekransiz Navigator

`Navigator` ni [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) bilan quring va uni amallar
roʻyxati bilan birga [`run_app()`](../../reference/navigator/testing.md#run_app) ga bering. `run_app` siklni ishga
tushiradi, amallarni tartib bilan qoʻllaydi, keyin ilovadan chiqadi va qaytadi.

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

Navigatorning oʻz test toʻplamida `tests/conftest.py` dagi autouse fixturelar `Sandbox` qiladigan ishni allaqachon
bajaradi (boʻsh `:memory:` maʼlumotlar bazasi, standart sozlamalar, `tmp_path` ostidagi XDG jildlari, hookka obuna
boʻlganlar yoʻq), shuning uchun u yerdagi test faqat ilovani quradi:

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

## Amallar

Har bir amal quyidagilardan biri:

| Amal | `run_app` nima qiladi |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | uni yuboradi, keyin u bajarilib, chizilguncha kutadi |
| ilovani qabul qiladigan chaqiriladigan obyekt | uni siklda chaqiradi, keyin xuddi shunday kutadi |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)` bajarilguncha kutadi; vaqt tugagach testni muvaffaqiyatsiz qiladi |

Tugmalar tugmalar jadvallaridagidek nomlanadi: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Terilgan belgi oʻz matniga muhtoj: `KeyEvent("n", "n")`.

Bitta chaqiriladigan obyektdan yuborilgan hodisalar bitta paketga tushadi, «har bir paketga bitta kadr» shu yoʻl bilan
testlanadi. Amaldagi istisno testni oʻsha istisno bilan muvaffaqiyatsiz qiladi. `run_app` `app.exit(result)` ga
berilgan qiymatni qaytaradi.

## Oqimdagi ishni kutish

`run_app` yuborilgan hodisalarni kutadi, hodisa faqat boshlab bergan ishni emas: fayl oʻqish, nusxalash, ishlovchi
ishga tushirgan muloqot oynasi. Natijani `Until` bilan kuting, hech qachon taxminiy sondagi boʻsh qadamlar bilan emas.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn` boshlagan har bir vazifa tugagan. Ochiq qoldirilgan
  muloqot oynasi uchun emas, u oʻz-oʻzidan hech qachon tugamaydi.
- [`LISTED`](../../reference/navigator/testing.md#listed): har bir panelning roʻyxati yetib kelgan. Undan panelni
  boshqa joyga oʻtkazgandan, qayta saralagandan yoki qidiruv natijasi bilan toʻldirgandan keyin foydalaning.
- `app.modal` eng ustdagi muloqot oynasi yoki None.

## Siklni oʻzingiz boshqarish

Ilova bilan uzoqroq muloqot uchun `run_async()` ni oʻz korutinangizda ishga tushiring va
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) va
[`handled()`](../../reference/navigator/testing.md#handled) bilan kuting:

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

`handled(app)` har bir yuborilgan hodisa bajarilib, chizilguncha kutadi: tugma koʻrinadigan hech narsani
oʻzgartirmasligi kerak boʻlganda kutish kerak boʻlgan narsa shu.

## Vidjet yoki modelni toʻgʻridan-toʻgʻri testlash

Ishlab turgan sikl boʻlmasa, reaktiv effektlar navbatini hech narsa boʻshatmaydi. Vidjetning modelini
toʻgʻridan-toʻgʻri oʻzgartiradigan test harakat va tekshirish orasida
[`settle()`](../../reference/navigator/testing.md#settle) ni chaqiradi, xuddi sikl paketlar orasida qilganidek:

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

Vidjetning effektlari `mounted()` da boshlanadi, shuning uchun u avval jonli daraxtda boʻlishi kerak: uni soxta
terminaldagi `Application` ning ildizi qiling.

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

`run_app` orqali oʻtadigan testlarga `settle()` hech qachon kerak emas. Bitta async ishlovchini toʻgʻridan-toʻgʻri
chaqirish uchun `awaited(coro)` uni oxirigacha bajaradi.

## Kadrlar yoki render

`FakeTerminal.frames` biror narsa yozgan har bir flush uchun bitta yozuv oladi; `FakeTerminal.painted` ularning
hammasi birlashtirilganidir. Vidjetning oʻz render hisoblagichi chizish oʻtishlari sonidir. Hech bir katakni
oʻzgartirmaydigan oʻtish hech narsa yozmaydi, shuning uchun ikkalasi farq qiladi: qaysi biri nazarda tutilgan boʻlsa,
oʻshani tekshiring.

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

`FakeTerminal` ilova terminaldan nima soʻraganini ham yozib oladi: `bells`, `clipboard`, `notifications`, `title`.

## Testlardagi maʼlumotlar bazasi

Har bir test boʻsh `:memory:` maʼlumotlar bazasini oladi (`_fresh_database` fixture; `Sandbox` ham xuddi shunday
qiladi). Modellardan ilovadagidek, sinf orqali foydalaniladi:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Test yozgan hech narsa `~/.local/state/navigator/navigator.db` ga yetib bormaydi; faylni faqat `main()` ochadi.

## Poygalarni (race) aniqlash

Ikki muhit oʻzgaruvchisi oqimlar vaqtini noqulay qiladi, shunda omadga tayanadigan test yuz marta ishga tushirishda
bir marta emas, har safar muvaffaqiyatsiz boʻladi:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` oqimlar puliga yuborilgan hamma narsani (`asyncio.to_thread`, `Background`) va
  navkit, navml yoki Navigatorning har bir oqimini kechiktiradi. Biror narsani ochadigan, oʻqiydigan, saqlaydigan
  yoki roʻyxatlaydigan test yozgandan keyin uni ishga tushiring.
- `NAVIGATOR_SLOW_SCANS=1` bunga panellarning jildlarni skanerlashini qoʻshadi. Faqat u bilan muvaffaqiyatsiz
  boʻladigan testga `LISTED` kerak.

## Haqiqiy terminalda

Soxta terminal koʻrsata olmaydigan narsa (raw rejim, haqiqatda yuborilgan escape kodlar, `SIGWINCH`)
`python -m navigator` ni pty da ishga tushirib testlanadi. `tests/test_pty_end_to_end.py` shuni qiladi va soʻralmasa
oʻtkazib yuboriladi:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Usul: pty da fork qiling, uning oʻlchamini oʻrnating, tugma baytlarini yozing, qaytib kelganini oʻqing va uni `pyte`
ga bering.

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

Bola jarayonga oʻzining `--database` va `--config` qiymatlarini hamda `HOME` va `XDG_*` vaqtinchalik jildga ishora qiladigan
muhitni bering, shunda u sizga tegishli hech narsaga tegmaydi.
