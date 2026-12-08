<!-- source: f02053352a6d -->
# Test

Navigator'ın testleri gerçek uygulamayı ekransız (headless) çalıştırır: sahte bir terminal çizilecek olanı kaydeder ve
olaylar yazılmak yerine döngüye gönderilir. Buradaki her şey, `tests/conftest.py`'nin yeniden dışa aktardığı ve
eklentilerin doğrudan içe aktardığı [`navigator.testing`](../../reference/navigator/testing.md) içindedir.

## Testleri çalıştırmak

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` sonuç ne olursa olsun 0 ile çıkar: özet satırını okuyun.

## Ekransız bir Navigator

`Navigator`'ı bir [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) ile oluşturun ve bir eylem
listesiyle birlikte [`run_app()`](../../reference/navigator/testing.md#run_app)'e verin. `run_app` döngüyü başlatır,
eylemleri sırayla uygular, ardından uygulamadan çıkar ve döner.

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

Navigator'ın kendi test takımında `tests/conftest.py` içindeki autouse fikstürleri `Sandbox`'ın yaptığını zaten yapar
(boş bir `:memory:` veritabanı, varsayılan ayarlar, `tmp_path` altında XDG dizinleri, kanca abonesi yok); bu yüzden
oradaki bir test yalnızca uygulamayı oluşturur:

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

## Eylemler

Her eylem şunlardan biridir:

| Eylem | `run_app`'in yaptığı |
|---|---|
| bir `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | onu gönderir, ardından işlenip çizilene kadar bekler |
| uygulamayı alan bir çağrılabilir | onu döngü üzerinde çağırır, ardından aynı şekilde bekler |
| bir [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)` sağlanana kadar bekler; süre dolunca testi başarısız sayar |

Tuşlar, tuş tablolarındaki gibi adlandırılır: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Yazılan bir karakterin metni de verilmelidir: `KeyEvent("n", "n")`.

Tek bir çağrılabilirden gönderilen olaylar tek bir gruba düşer; "grup başına bir kare" davranışı böyle test edilir. Bir
eylemdeki istisna, testi o istisnayla başarısız kılar. `run_app`, `app.exit(result)`'a verilen değeri döndürür.

## Bir iş parçacığındaki işi beklemek

`run_app` gönderilen olayları bekler, bir olayın yalnızca başlattığı işi değil: bir dosya okuması, bir kopyalama, bir
işleyicinin başlattığı bir iletişim kutusu. Sonucu `Until` ile bekleyin, asla tahmin edilmiş sayıda boş adımla değil.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn`'ın başlattığı her görev bitmiştir. Kendiliğinden hiç
  bitmeyen, açık bırakılmış bir iletişim kutusu için değildir.
- [`LISTED`](../../reference/navigator/testing.md#listed): her panelin listesi gelmiştir. Bir paneli taşıdıktan,
  yeniden sıraladıktan ya da bir aramayla doldurduktan sonra kullanın.
- `app.modal` en üstteki iletişim kutusudur ya da None'dır.

## Döngüyü kendiniz sürmek

Uygulamayla daha uzun bir etkileşim için `run_async()`'i kendi eş yordamınızda (coroutine) çalıştırın ve
[`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until)
ve [`handled()`](../../reference/navigator/testing.md#handled) ile bekleyin:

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

`handled(app)`, gönderilen her olay işlenip çizilene kadar bekler: bir tuşun görebileceğiniz hiçbir şeyi
değiştirmemesi beklendiğinde beklenecek olan budur.

## Bir widget'ı ya da modeli doğrudan test etmek

Çalışan bir döngü olmadan reaktif efektlerin kuyruğunu boşaltan hiçbir şey yoktur. Bir widget'ın modelini doğrudan
değiştiren bir test, döngünün gruplar arasında yapacağı gibi, eylem ile doğrulama arasında
[`settle()`](../../reference/navigator/testing.md#settle) çağırır:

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

Bir widget'ın efektleri `mounted()` içinde başlar; bu yüzden önce canlı bir ağaçta olması gerekir: onu sahte bir
terminal üzerindeki bir `Application`'ın kökü yapın.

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

`run_app` üzerinden giden testler hiçbir zaman `settle()` gerektirmez. Tek bir async işleyiciyi doğrudan çağırmak için
`awaited(coro)` onu sonuna kadar çalıştırır.

## Kareler mi, çizimler mi

`FakeTerminal.frames`, bir şey yazan her boşaltma (flush) için bir girdi alır; `FakeTerminal.painted` hepsinin
birleşimidir. Bir widget'ın kendi çizim sayısı, çizim geçişlerinin sayısıdır. Hiçbir hücreyi değiştirmeyen bir geçiş
hiçbir şey yazmaz; bu yüzden ikisi farklıdır: kastettiğinizi doğrulayın.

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

`FakeTerminal`, bir uygulamanın terminalden istediklerini de kaydeder: `bells`, `clipboard`, `notifications`, `title`.

## Testlerde veritabanı

Her test boş bir `:memory:` veritabanı alır (`_fresh_database` fikstürü; `Sandbox` da aynısını yapar). Modeller
uygulamadaki gibi, sınıfları üzerinden kullanılır:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Bir testin yazdığı hiçbir şey `~/.local/state/navigator/navigator.db`'ye ulaşmaz; yalnızca `main()` bir dosya açar.

## Yarış durumlarını ortaya çıkarmak

İki ortam değişkeni iş parçacıklarının zamanlamasını düşmanca yapar; böylece şansa güvenen bir test yüz çalıştırmada
bir kez değil, her seferinde başarısız olur:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS`, bir iş parçacığı havuzuna gönderilen her şeyi (`asyncio.to_thread`, `Background`)
  ve navkit'in, navml'in ya da Navigator'ın her iş parçacığını geciktirir. Bir şey açan, okuyan, kaydeden ya da
  listeleyen bir test yazdıktan sonra çalıştırın.
- `NAVIGATOR_SLOW_SCANS=1`, panellerin dizin taramalarını da ekler. Yalnızca bununla başarısız olan bir testin bir
  `LISTED`'a ihtiyacı vardır.

## Gerçek bir terminalde

Sahte bir terminalin gösteremediği şeyler (raw mod, gerçekten gönderilen kaçış kodları, `SIGWINCH`), `python -m navigator`
bir pty üzerinde çalıştırılarak test edilir. `tests/test_pty_end_to_end.py` bunu yapar ve istenmedikçe atlanır:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Kalıp şudur: bir pty üzerinde fork edin, boyutunu ayarlayın, tuş baytlarını yazın, geri geleni okuyun ve `pyte`'ye
verin.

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

Alt sürece kendi `--database` ve `--config` değerlerini ve `HOME` ile `XDG_*` değişkenleri geçici bir dizini gösteren
bir ortam verin; böylece sizin hiçbir şeyinize dokunmaz.
