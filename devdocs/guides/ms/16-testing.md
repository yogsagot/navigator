<!-- source: f02053352a6d -->
# Pengujian

Ujian Navigator menjalankan aplikasi sebenar tanpa skrin (headless): terminal palsu merekodkan apa yang akan dilukis,
dan peristiwa dihantar ke gelung dan bukannya ditaip. Semua di sini terdapat dalam
[`navigator.testing`](../../reference/navigator/testing.md), yang dieksport semula oleh `tests/conftest.py` dan
diimport terus oleh pemalam.

## Menjalankan ujian

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` keluar dengan 0 tanpa mengira keputusannya: baca baris ringkasan.

## Navigator tanpa skrin

Bina `Navigator` dengan [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) dan serahkannya kepada
[`run_app()`](../../reference/navigator/testing.md#run_app) bersama senarai tindakan. `run_app` memulakan gelung,
menggunakan tindakan mengikut urutan, kemudian keluar daripada aplikasi dan kembali.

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

Dalam suite Navigator sendiri, fixture autouse dalam `tests/conftest.py` sudah melakukan apa yang dilakukan oleh
`Sandbox` (pangkalan data `:memory:` yang kosong, tetapan lalai, direktori XDG di bawah `tmp_path`, tiada pelanggan
cangkuk), jadi ujian di sana hanya membina aplikasi:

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

## Tindakan

Setiap tindakan ialah salah satu daripada:

| Tindakan | Apa yang dilakukan oleh `run_app` |
|---|---|
| sebuah `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | menghantarnya, kemudian menunggu sehingga ia dikendalikan dan dilukis |
| boleh panggil (callable) yang menerima aplikasi | memanggilnya pada gelung, kemudian menunggu dengan cara yang sama |
| sebuah [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | menunggu sehingga `predicate(app)` benar; menggagalkan ujian selepas tamat masa |

Kekunci dinamakan seperti dalam jadual kekunci: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Aksara yang ditaip memerlukan teksnya: `KeyEvent("n", "n")`.

Peristiwa yang dihantar daripada satu boleh panggil masuk ke dalam satu kelompok, dan begitulah "satu bingkai bagi
setiap kelompok" diuji. Pengecualian dalam sesuatu tindakan menggagalkan ujian dengan pengecualian itu. `run_app`
memulangkan apa yang diberikan kepada `app.exit(result)`.

## Menunggu kerja pada thread

`run_app` menunggu peristiwa yang dihantar, bukan kerja yang hanya dimulakan oleh sesuatu peristiwa: bacaan fail,
salinan, kotak dialog yang dimulakan oleh pengendali. Tunggu hasilnya dengan `Until`, jangan sekali-kali dengan
bilangan langkah kosong yang diteka.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): setiap tugasan yang dimulakan oleh `spawn` telah tamat. Bukan
  untuk kotak dialog yang dibiarkan terbuka, yang tidak pernah tamat dengan sendirinya.
- [`LISTED`](../../reference/navigator/testing.md#listed): senarai setiap panel telah tiba. Gunakannya selepas
  mengalihkan panel, mengisihnya semula atau mengisinya dengan carian.
- `app.modal` ialah kotak dialog yang paling atas, atau None.

## Memandu gelung sendiri

Untuk perbualan yang lebih panjang dengan aplikasi, jalankan `run_async()` dalam coroutine anda sendiri dan tunggu
dengan [`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) dan
[`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` menunggu sehingga setiap peristiwa yang dihantar dikendalikan dan dilukis: itulah yang perlu ditunggu
apabila sesuatu kekunci sepatutnya tidak mengubah apa-apa yang boleh dilihat.

## Menguji widget atau model secara terus

Tanpa gelung yang berjalan, tiada apa yang mengosongkan baris gilir kesan reaktif. Ujian yang mengubah model widget
secara terus memanggil [`settle()`](../../reference/navigator/testing.md#settle) antara bertindak dan menegaskan,
seperti yang dilakukan oleh gelung antara kelompok:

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

Kesan sesuatu widget bermula dalam `mounted()`, jadi ia mesti berada dalam pepohon yang hidup dahulu: jadikannya akar
sebuah `Application` pada terminal palsu.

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

Ujian yang melalui `run_app` tidak pernah memerlukan `settle()`. Untuk memanggil satu pengendali async secara terus,
`awaited(coro)` menjalankannya hingga selesai.

## Bingkai atau render

`FakeTerminal.frames` mendapat satu entri bagi setiap flush yang menulis sesuatu; `FakeTerminal.painted` ialah
kesemuanya dicantumkan. Kiraan render widget sendiri ialah bilangan laluan lukisan. Laluan yang tidak mengubah
sebarang sel tidak menulis apa-apa, jadi kedua-duanya berbeza: tegaskan yang anda maksudkan.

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

`FakeTerminal` juga merekodkan apa yang diminta oleh aplikasi daripada terminal: `bells`, `clipboard`,
`notifications`, `title`.

## Pangkalan data dalam ujian

Setiap ujian mendapat pangkalan data `:memory:` yang kosong (fixture `_fresh_database`; `Sandbox` melakukan perkara
yang sama). Model digunakan seperti dalam aplikasi, melalui kelasnya:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Tiada apa yang ditulis oleh ujian sampai ke `~/.local/state/navigator/navigator.db`; hanya `main()` membuka fail.

## Mendedahkan keadaan perlumbaan

Dua pemboleh ubah persekitaran menjadikan pemasaan thread memusuhi, jadi ujian yang bergantung pada nasib gagal
setiap kali dan bukannya sekali dalam seratus larian:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` melambatkan segala yang dihantar ke kumpulan thread (`asyncio.to_thread`,
  `Background`) dan setiap thread milik navkit, navml atau Navigator. Jalankannya selepas menulis ujian yang membuka,
  membaca, menyimpan atau menyenaraikan apa-apa.
- `NAVIGATOR_SLOW_SCANS=1` turut melambatkan imbasan direktori panel. Ujian yang gagal hanya dengannya memerlukan
  `LISTED`.

## Pada terminal sebenar

Apa yang tidak dapat ditunjukkan oleh terminal palsu (mod mentah, kod escape yang benar-benar dihantar, `SIGWINCH`)
diuji dengan menjalankan `python -m navigator` pada pty. `tests/test_pty_end_to_end.py` melakukannya dan dilangkau
melainkan diminta:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Coraknya: fork pada pty, tetapkan saiznya, tulis bait kekunci, baca apa yang kembali dan suapkannya kepada `pyte`.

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

Berikan proses anak `--database` dan `--config` sendiri, serta persekitaran yang `HOME` dan `XDG_*`nya menghala ke
dalam direktori sementara, supaya ia tidak menyentuh apa-apa milik anda.
