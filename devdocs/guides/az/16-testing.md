<!-- source: f02053352a6d -->
# Testləşdirmə

Navigator-un testləri həqiqi tətbiqi ekransız (headless) işlədir: saxta terminal çəkiləcək olanı yazıb saxlayır, hadisələr isə klaviaturada yazılmaq əvəzinə dövrə göndərilir. Buradakı hər şey [`navigator.testing`](../../reference/navigator/testing.md) modulundadır; `tests/conftest.py` onu yenidən ixrac edir, plaginlər isə birbaşa idxal edir.

## Testlərin işə salınması

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` nəticədən asılı olmayaraq 0 ilə çıxır: yekun sətri oxuyun.

## Ekransız Navigator

`Navigator` obyektini bir [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) ilə qurun və onu hərəkətlər (actions) siyahısı ilə [`run_app()`](../../reference/navigator/testing.md#run_app) funksiyasına verin. `run_app` dövrü işə salır, hərəkətləri sırayla tətbiq edir, sonra tətbiqdən çıxır və qayıdır.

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

Navigator-un öz test dəstində `tests/conftest.py` faylındakı autouse fiksturları `Sandbox`-ın etdiyini artıq edir (boş `:memory:` verilənlər bazası, defolt parametrlər, `tmp_path` altında XDG qovluqları, qarmaq abunəçilərinin olmaması), ona görə orada test yalnız tətbiqi qurur:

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

## Hərəkətlər

Hər hərəkət bunlardan biridir:

| Hərəkət | `run_app` nə edir |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | onu göndərir, sonra emal olunub çəkilənə qədər gözləyir |
| tətbiqi arqument kimi qəbul edən çağırıla bilən obyekt (callable) | onu dövrdə çağırır, sonra eyni cür gözləyir |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)` doğru olana qədər gözləyir; vaxt bitəndən sonra testi uğursuz edir |

Düymələr düymə cədvəllərindəki kimi adlandırılır: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`. Yazılan simvola onun mətni də lazımdır: `KeyEvent("n", "n")`.

Bir çağırıla bilən obyektdən göndərilən hadisələr bir paketə düşür; "paket başına bir kadr" davranışı belə test olunur. Hərəkətdəki istisna testi həmin istisna ilə uğursuz edir. `run_app` `app.exit(result)` çağırışına verilən qiyməti qaytarır.

## Axındakı işin gözlənilməsi

`run_app` göndərilmiş hadisələri gözləyir, hadisənin yalnız başlatdığı işi isə gözləmir: fayl oxunması, kopyalama, emaledicinin işə saldığı dialoq. Nəticənin özünü `Until` ilə gözləyin, heç vaxt təxmin edilmiş sayda boş addımla yox.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn` ilə başladılan hər tapşırıq bitib. Açıq qalmış dialoq üçün deyil, o özbaşına heç vaxt bitmir.
- [`LISTED`](../../reference/navigator/testing.md#listed): hər panelin siyahısı gəlib çatıb. Paneli başqa yerə keçirdikdən, yenidən çeşidlədikdən və ya axtarışla doldurduqdan sonra işlədin.
- `app.modal` ən üstdəki dialoqdur və ya None.

## Dövrü özünüz idarə etmək

Tətbiqlə daha uzun "söhbət" üçün `run_async()` metodunu öz korutininizdə işə salın və [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) və [`handled()`](../../reference/navigator/testing.md#handled) ilə gözləyin:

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

`handled(app)` göndərilmiş hər hadisə emal olunub çəkilənə qədər gözləyir: düymə görünən heç nəyi dəyişməməli olanda gözlənilməli olan budur.

## Vidcetin və ya modelin birbaşa test edilməsi

İşləyən dövr olmadan reaktiv effektlərin növbəsini heç nə boşaltmır. Vidcetin modelini birbaşa dəyişən test hərəkətlə yoxlama arasında [`settle()`](../../reference/navigator/testing.md#settle) çağırır, dövrün paketlər arasında etdiyi kimi:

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

Vidcetin effektləri `mounted()` içində başlayır, ona görə vidcet əvvəlcə canlı ağacda olmalıdır: onu saxta terminaldakı bir `Application` obyektinin kökü edin.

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

`run_app` vasitəsilə gedən testlərə heç vaxt `settle()` lazım olmur. Bir async emaledicini birbaşa çağırmaq üçün `awaited(coro)` onu sona qədər icra edir.

## Kadrlar və ya render-lər

`FakeTerminal.frames` nəsə yazan hər flush üçün bir element alır; `FakeTerminal.painted` onların hamısının birləşməsidir. Vidcetin öz render sayı çəkmə keçidlərinin sayıdır. Heç bir xananı dəyişməyən keçid heç nə yazmır, ona görə ikisi fərqlənir: nəzərdə tutduğunuzu yoxlayın.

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

`FakeTerminal` tətbiqin terminaldan istədiklərini də qeyd edir: `bells`, `clipboard`, `notifications`, `title`.

## Testlərdə verilənlər bazası

Hər test boş `:memory:` verilənlər bazası alır (`_fresh_database` fiksturu; `Sandbox` da eynisini edir). Modellər tətbiqdəki kimi, sinifləri vasitəsilə işlədilir:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Testin yazdığı heç nə `~/.local/state/navigator/navigator.db` faylına çatmır; faylı yalnız `main()` açır.

## Yarış vəziyyətlərinin üzə çıxarılması

İki mühit dəyişəni axınların vaxtını qəsdən əlverişsiz edir ki, şansa güvənən test yüz işə salınmadan birində deyil, hər dəfə uğursuz olsun:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` axın hovuzuna göndərilən hər şeyi (`asyncio.to_thread`, `Background`) və navkit-in, navml-in və ya Navigator-un hər axınını gecikdirir. Nəyisə açan, oxuyan, saxlayan və ya siyahıya alan test yazdıqdan sonra onu işə salın.
- `NAVIGATOR_SLOW_SCANS=1` buna panellərin qovluq skanlarını da əlavə edir. Yalnız onunla uğursuz olan testə `LISTED` lazımdır.

## Həqiqi terminalda

Saxta terminalın göstərə bilmədiyini (raw rejimi, həqiqətən göndərilən escape kodları, `SIGWINCH`) `python -m navigator` əmrini pty üzərində işə salmaqla test edirlər. `tests/test_pty_end_to_end.py` bunu edir və xüsusi istənilmədikcə ötürülür:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Üsul belədir: pty üzərində fork edin, onun ölçüsünü təyin edin, düymə baytlarını yazın, geri gələni oxuyun və `pyte`-yə ötürün.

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

Uşaq prosesə öz `--database` və `--config` parametrlərini, həmçinin `HOME` və `XDG_*` dəyişənləri müvəqqəti qovluğa yönələn mühit verin ki, o, sizin heç nəyinizə toxunmasın.
