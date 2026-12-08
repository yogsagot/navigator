<!-- source: 211bd575d6ff -->
# Gelung peristiwa

Segala-galanya berjalan pada satu gelung asyncio, yang dimiliki oleh
[`Application`](../../reference/navkit/application.md#application). Pengendali, kesan, pemasa dan lukisan semuanya
bergilir-gilir padanya; hanya kerja cakera dan rangkaian pergi ke thread.

## Memulakan dan menghentikan

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) menyekat sehingga
[`exit(result)`](../../reference/navkit/application.md#applicationexit) dipanggil, lalu memulangkan `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) ialah perkara yang sama dalam bentuk
koroutin, untuk pemanggil yang sudah mempunyai gelung.

## Satu pusingan gelung

Setiap pusingan mengambil **setiap peristiwa yang sedang beratur** (satu kelompok), mengagihkannya satu demi satu,
menjalankan kesan reaktif yang dibariskan olehnya, dan kemudian melukis **satu** bingkai. Bingkai itu dibezakan
dengan bingkai terakhir, jadi hanya sel yang berubah ditulis. Tampalan atau seretan tetikus hanya memerlukan satu
lukisan semula, bukan satu bagi setiap peristiwa.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Widget meminta lukisan semula dengan [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); memberikan
nilai kepada salah satu atribut reaktifnya melakukannya untuk anda.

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

## Menghantar peristiwa

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) membariskan peristiwa seolah-olah terminal yang
menghantarnya. Ia menyertai kelompok semasa. Daripada thread lain, gunakan
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) sebaliknya.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Pengendali ialah `async def`

Setiap kaedah `on_*` ditunggu (awaited), jadi ia mesti `async def`; `def` biasa ditolak semasa kelas dicipta.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Cangkuk kitaran hayat yang tidak boleh ditunggu di tempat ia dipanggil tidak mempunyai nama `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) dan
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ialah kaedah biasa.

## Pengendali memulakan kerja; ia tidak menunggunya

Gelung melukis hanya selepas pengendali kembali. Pengendali yang menunggu sesuatu yang hanya akan diselesaikan oleh
tekanan kekunci kemudian -- jawapan kotak dialog -- menahan gelung: kotak dialog itu tidak pernah dilukis dan kekunci
itu tidak pernah tiba. Mulakan kerja sedemikian dengan [`spawn()`](../../reference/navkit/widget.md#widgetspawn) dan
kembali.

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

`Dialog.execute()` menimbulkan ralat jika ia ditunggu di dalam pengendali, dan bukannya tergantung. Tugasan yang
dilancarkan disimpan oleh aplikasi, dibatalkan apabila aplikasi berhenti, dan pengecualian daripadanya dilaporkan
seperti pengecualian pengendali.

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

## Pemasa

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) menunggu panggil balik
`async` setiap *seconds* saat; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) sekali
sahaja. Kedua-duanya memulangkan [`Repeat`](../../reference/navkit/application.md#repeat) untuk `cancel()`. Setiap
detik berjalan di dalam kelompok seperti peristiwa, jadi kesan dijalankan dan satu bingkai dilukis selepasnya.

Mulakan pemasa widget dalam `mounted()` dan batalkannya dalam `unmounting()`:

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

## Tiada apa-apa yang boleh menunggu cakera berjalan pada gelung

Cakera yang perlahan atau lekapan rangkaian yang mati tidak boleh membekukan skrin. Membaca, menulis dan
menyenaraikan pergi ke thread; gelung hanya menerima jawapannya. Panggilan sistem tunggal yang murah pada laluan yang
baru dinamakan oleh pengguna ialah pengecualian.

Untuk bacaan kecil sesebuah widget, gunakan
[`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)`
memanggil `func(*args)` pada thread, kemudian `done(outcome)` pada gelung, dan menyedarkan aplikasi supaya perubahan
itu dilukis. Tanpa aplikasi yang berjalan, ia menjawab serta-merta.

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

Thread itu hanya boleh menyentuh nilai biasa, tidak sekali-kali atribut reaktif atau widget: serahkan hasilnya
kepada `done`.

Untuk operasi panjang dengan kotak kemajuan, Navigator mempunyai
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Ia menjalankan `func`
pada thread dan membuka kotak itu hanya jika kerja mengambil masa lebih lama daripada seketika; butang Batal pada
kotak itu menghentikan [`Job`](../../reference/navigator/lib/system/job.md#job), yang diperiksa oleh pekerja.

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

Di dalam tugasan yang dilancarkan, `await asyncio.to_thread(func)` ialah bentuk biasa apabila kotak tidak
dikehendaki.

## Apabila sesuatu gagal

Pengecualian daripada pengendali, kesan, pemasa, tugasan yang dilancarkan atau `render()` sesebuah widget pergi ke
[`Application.fail()`](../../reference/navkit/application.md#applicationfail). Secara lalai, aplikasi berhenti dan
[`run()`](../../reference/navkit/application.md#applicationrun) menimbulkan ralat itu sebaik sahaja terminal
dipulihkan. Gantikan [`report_error()`](../../reference/navkit/application.md#applicationreport_error) untuk
memaparkannya dan pulangkan `True` untuk meneruskan, seperti yang dilakukan oleh Navigator dengan kotak ralatnya.
