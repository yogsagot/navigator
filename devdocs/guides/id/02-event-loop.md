<!-- source: 211bd575d6ff -->
# Event loop

Semuanya berjalan pada satu loop asyncio, yaitu event loop (perulangan peristiwa) milik
[`Application`](../../reference/navkit/application.md#application). Handler (penangan peristiwa), efek, timer dan
penggambaran bergiliran di atasnya; hanya pekerjaan disk dan jaringan yang dikirim ke thread.

## Memulai dan menghentikan

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) memblokir sampai
[`exit(result)`](../../reference/navkit/application.md#applicationexit) dipanggil, lalu mengembalikan `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) adalah hal yang sama dalam bentuk
coroutine, untuk pemanggil yang sudah memiliki loop.

## Satu putaran loop

Setiap putaran mengambil **semua peristiwa yang sedang antre** (sebuah batch), mengirimkannya satu per satu,
menjalankan efek reaktif yang mereka antrekan, lalu menggambar **satu** frame. Frame itu dibandingkan dengan frame
sebelumnya, sehingga hanya sel yang berubah yang ditulis. Sebuah tempelan (paste) atau seretan mouse hanya memerlukan
satu kali penggambaran ulang, bukan satu per peristiwa.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Widget meminta penggambaran ulang dengan [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate);
menetapkan salah satu atribut reaktifnya melakukan hal itu untuk Anda.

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

## Mengirim peristiwa

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) mengantrekan peristiwa seolah-olah terminal yang
mengirimkannya. Peristiwa itu bergabung dengan batch yang sedang berjalan. Dari thread lain, gunakan
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) sebagai gantinya.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Handler adalah `async def`

Setiap metode `on_*` di-await, jadi harus berupa `async def`; `def` biasa ditolak ketika kelasnya dibuat.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Hook siklus hidup yang tidak dapat di-await di tempat pemanggilannya tidak memiliki nama `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) dan
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) adalah metode biasa.

## Handler memulai pekerjaan; ia tidak menunggunya

Loop baru menggambar setelah handler kembali. Handler yang menunggu (await) sesuatu yang baru akan diselesaikan oleh
penekanan tombol berikutnya -- jawaban sebuah kotak dialog -- menahan loop: kotak dialog itu tidak pernah digambar dan
tombolnya tidak pernah tiba. Mulailah pekerjaan semacam itu dengan
[`spawn()`](../../reference/navkit/widget.md#widgetspawn), lalu kembalilah.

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

`Dialog.execute()` memunculkan eksepsi jika di-await di dalam handler, alih-alih membuat program menggantung. Task
yang di-spawn disimpan oleh aplikasi, dibatalkan ketika aplikasi berhenti, dan eksepsi darinya dilaporkan seperti
eksepsi dari handler.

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

## Timer

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) meng-await callback
`async` setiap *seconds* detik; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) sekali
saja. Keduanya mengembalikan [`Repeat`](../../reference/navkit/application.md#repeat) yang dapat di-`cancel()`. Setiap
detakan berjalan di dalam sebuah batch seperti peristiwa, sehingga efek dijalankan dan satu frame digambar sesudahnya.

Mulailah timer sebuah widget di `mounted()` dan batalkan di `unmounting()`:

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

## Tidak ada yang dapat menunggu disk berjalan di loop

Disk yang lambat atau mount jaringan yang mati tidak boleh membekukan layar. Membaca, menulis dan mendaftar isi
direktori dikirim ke thread; loop hanya menerima jawabannya. Syscall tunggal yang murah pada path yang baru saja
disebutkan pengguna adalah pengecualian.

Untuk pembacaan kecil sebuah widget, gunakan
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
memanggil `func(*args)` di sebuah thread, lalu `done(outcome)` di loop, dan membangunkan aplikasi agar perubahannya
digambar. Jika tidak ada aplikasi yang berjalan, ia langsung menjawab.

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

Thread hanya boleh menyentuh nilai biasa, tidak pernah atribut reaktif atau widget: serahkan hasilnya kepada `done`.

Untuk operasi panjang dengan kotak kemajuan, Navigator memiliki
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Fungsi ini menjalankan
`func` di sebuah thread dan hanya membuka kotak itu jika pekerjaan berlangsung lebih lama dari sesaat; tombol Batal
pada kotak itu menghentikan [`Job`](../../reference/navigator/lib/system/job.md#job), yang diperiksa oleh pekerja
(worker).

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

Di dalam task yang di-spawn, `await asyncio.to_thread(func)` adalah bentuk sederhananya jika tidak diperlukan kotak.

## Ketika sesuatu gagal

Eksepsi dari handler, efek, timer, task yang di-spawn atau `render()` sebuah widget diteruskan ke
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Secara bawaan aplikasi berhenti dan
[`run()`](../../reference/navkit/application.md#applicationrun) memunculkan galat itu setelah terminal dipulihkan.
Timpa [`report_error()`](../../reference/navkit/application.md#applicationreport_error) untuk menampilkannya dan
kembalikan `True` untuk melanjutkan, seperti yang dilakukan Navigator dengan kotak galatnya.
