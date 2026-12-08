<!-- source: f02053352a6d -->
# Pengujian

Tes Navigator menjalankan aplikasi yang sebenarnya secara headless (tanpa layar): terminal tiruan merekam apa yang
akan digambar, dan peristiwa dikirim ke loop alih-alih diketik. Semua yang dibahas di sini ada di
[`navigator.testing`](../../reference/navigator/testing.md), yang diekspor ulang oleh `tests/conftest.py` dan diimpor
langsung oleh plugin.

## Menjalankan tes

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` keluar dengan status 0 apa pun hasilnya: bacalah baris ringkasannya.

## Navigator headless

Bangun `Navigator` dengan sebuah [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) dan serahkan
kepada [`run_app()`](../../reference/navigator/testing.md#run_app) beserta daftar aksi. `run_app` memulai loop,
menerapkan aksi-aksi itu secara berurutan, lalu mengakhiri aplikasi dan kembali.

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

Di dalam rangkaian tes Navigator sendiri, fixture autouse di `tests/conftest.py` sudah melakukan apa yang dilakukan
`Sandbox` (basis data `:memory:` yang kosong, pengaturan bawaan, direktori XDG di bawah `tmp_path`, tanpa pelanggan
hook), sehingga tes di sana cukup membangun aplikasinya:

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

## Aksi

Setiap aksi adalah salah satu dari:

| Aksi | Yang dilakukan `run_app` |
|---|---|
| sebuah `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | mengirimnya, lalu menunggu sampai peristiwa itu ditangani dan digambar |
| callable yang menerima app | memanggilnya di loop, lalu menunggu dengan cara yang sama |
| sebuah [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | menunggu sampai `predicate(app)` terpenuhi; menggagalkan tes setelah batas waktu |

Tombol dinamai seperti dalam tabel tombol: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`.
Karakter yang diketik memerlukan teksnya: `KeyEvent("n", "n")`.

Peristiwa yang dikirim dari satu callable masuk dalam satu batch, dan begitulah "satu frame per batch" diuji. Eksepsi
dalam sebuah aksi menggagalkan tes dengan eksepsi itu. `run_app` mengembalikan apa yang diberikan kepada
`app.exit(result)`.

## Menunggu pekerjaan pada thread

`run_app` menunggu peristiwa yang dikirim, bukan pekerjaan yang hanya dimulai oleh sebuah peristiwa: pembacaan berkas,
penyalinan, kotak dialog yang dijalankan (spawn) oleh handler. Tunggulah hasilnya dengan `Until`, jangan pernah dengan
sejumlah langkah kosong hasil tebakan.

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

- [`IDLE`](../../reference/navigator/testing.md#idle): setiap task yang dimulai `spawn` sudah berakhir. Bukan untuk
  kotak dialog yang dibiarkan terbuka, yang tidak pernah berakhir dengan sendirinya.
- [`LISTED`](../../reference/navigator/testing.md#listed): daftar berkas setiap panel sudah tiba. Gunakan setelah
  memindahkan panel, mengurutkannya ulang, atau mengisinya dengan hasil pencarian.
- `app.modal` adalah kotak dialog teratas, atau None.

## Menjalankan loop sendiri

Untuk percakapan yang lebih panjang dengan aplikasi, jalankan `run_async()` dalam coroutine Anda sendiri dan tunggu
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

`handled(app)` menunggu sampai setiap peristiwa yang dikirim ditangani dan digambar: itulah yang ditunggu bila sebuah
tombol dimaksudkan untuk tidak mengubah apa pun yang terlihat.

## Menguji widget atau model secara langsung

Tanpa loop yang berjalan, tidak ada yang mengosongkan antrean efek reaktif. Tes yang mengubah model sebuah widget
secara langsung memanggil [`settle()`](../../reference/navigator/testing.md#settle) di antara bertindak dan memeriksa,
seperti yang dilakukan loop di antara batch:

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

Efek sebuah widget dimulai di `mounted()`, jadi widget itu harus berada di pohon yang hidup terlebih dahulu: jadikan
ia akar sebuah `Application` pada terminal tiruan.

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

Tes yang melalui `run_app` tidak pernah memerlukan `settle()`. Untuk memanggil satu handler async secara langsung,
`awaited(coro)` menjalankannya sampai selesai.

## Frame atau render

`FakeTerminal.frames` mendapat satu entri per flush yang menulis sesuatu; `FakeTerminal.painted` adalah semuanya yang
digabungkan. Jumlah render milik widget sendiri adalah jumlah lintasan penggambaran. Lintasan yang tidak mengubah sel
apa pun tidak menulis apa-apa, sehingga keduanya berbeda: periksalah (assert) yang Anda maksud.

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

`FakeTerminal` juga merekam apa yang diminta aplikasi dari terminal: `bells`, `clipboard`, `notifications`, `title`.

## Basis data dalam tes

Setiap tes mendapat basis data `:memory:` yang kosong (fixture `_fresh_database`; `Sandbox` melakukan hal yang
sama). Model dipakai seperti dalam aplikasi, melalui kelasnya:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Tidak ada yang ditulis sebuah tes yang sampai ke `~/.local/state/navigator/navigator.db`; hanya `main()` yang membuka
berkas.

## Memancing race condition

Dua variabel lingkungan membuat pewaktuan thread menjadi tidak bersahabat, sehingga tes yang bergantung pada
keberuntungan gagal setiap kali, bukan sekali dalam seratus kali jalan:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` menunda semua yang dikirim ke thread pool (`asyncio.to_thread`, `Background`) dan
  setiap thread milik navkit, navml, atau Navigator. Jalankan setelah menulis tes yang membuka, membaca, menyimpan,
  atau mendaftar apa pun.
- `NAVIGATOR_SLOW_SCANS=1` menambahkan pemindaian direktori oleh panel. Tes yang hanya gagal dengan variabel ini
  memerlukan `LISTED`.

## Pada terminal sungguhan

Apa yang tidak dapat ditunjukkan terminal tiruan (mode raw, kode escape yang benar-benar dikirim, `SIGWINCH`) diuji
dengan menjalankan `python -m navigator` pada sebuah pty. `tests/test_pty_end_to_end.py` melakukannya dan dilewati
kecuali diminta:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Polanya: fork pada pty, setel ukurannya, tulis byte tombol, baca apa yang kembali dan berikan kepada `pyte`.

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

Berikan proses anak `--database` dan `--config` miliknya sendiri, serta lingkungan yang `HOME` dan `XDG_*`-nya
menunjuk ke direktori sementara, agar ia tidak menyentuh apa pun milik Anda.
