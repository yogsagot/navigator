<!-- source: 211bd575d6ff -->
# Үйл явдлын давталт

Бүх зүйл [`Application`](../../reference/navkit/application.md#application)-ын эзэмшдэг нэг asyncio давталт (event
loop) дээр ажилладаг. Боловсруулагчид, эффектүүд, таймерууд ба зурах үйлдэл бүгд ээлжлэн түүн дээр ажиллана; зөвхөн
диск ба сүлжээний ажил урсгал (thread) руу очдог.

## Эхлүүлэх ба зогсоох

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) нь
[`exit(result)`](../../reference/navkit/application.md#applicationexit) дуудагдтал блоклон хүлээж, дараа нь `result`-ыг буцаана.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) нь аль хэдийн давталттай дуудагчид
зориулсан, корутин хэлбэрийн яг ижил зүйл.

## Давталтын нэг эргэлт

Эргэлт бүр **дараалалд байгаа бүх үйл явдлыг** (багцыг) авч, тэдгээрийг нэг нэгээр нь хуваарилж, тэдгээрийн
дараалалд оруулсан реактив эффектүүдийг ажиллуулаад, **нэг** кадр зурна. Кадрыг өмнөхтэй нь харьцуулдаг тул зөвхөн
өөрчлөгдсөн нүднүүд бичигдэнэ. Буулгах үйлдэл эсвэл хулганаар чирэх нь үйл явдал бүрд нэг биш, нэг л удаа дахин
зурна.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Виджет [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate)-ээр дахин зурахыг хүсдэг; түүний реактив
атрибутуудын аль нэгэнд утга оноох нь үүнийг таны оронд хийнэ.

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

## Үйл явдал илгээх

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) нь үйл явдлыг терминал илгээсэн мэт дараалалд
оруулна. Энэ нь одоогийн багцад нэгдэнэ. Өөр урсгалаас оронд нь
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread)-ыг ашиглана уу.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Боловсруулагчид `async def` байна

`on_*` метод бүрийг await хийдэг тул `async def` байх ёстой; энгийн `def`-ийг класс үүсгэх үед хүлээн авахгүй.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Дуудагдах газраа await хийгдэх боломжгүй амьдралын мөчлөгийн хукуудад `on_` нэр байхгүй:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) ба
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) нь энгийн методууд.

## Боловсруулагч ажлыг эхлүүлдэг; түүнийг хүлээдэггүй

Давталт зөвхөн боловсруулагч буцсаны дараа зурдаг. Дараагийн товч дарахад шийдэгдэх зүйлийг -- харилцах цонхны
хариуг -- await хийдэг боловсруулагч давталтыг барьж байдаг: харилцах цонх хэзээ ч зурагдахгүй, товч хэзээ ч
ирэхгүй. Ийм ажлыг [`spawn()`](../../reference/navkit/widget.md#widgetspawn)-оор эхлүүлээд буцна уу.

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

`Dialog.execute()`-ийг боловсруулагч дотор await хийвэл гацахын оронд онцгой тохиолдол (exception) үүсгэнэ.
Эхлүүлсэн даалгаврыг (task) програм хадгалж, зогсох үед нь цуцалдаг бөгөөд түүнээс гарсан онцгой тохиолдлыг
боловсруулагчийнх шиг мэдээлнэ.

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

## Таймерууд

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) нь `async` буцаан
дуудах функцийг (callback) *seconds* тутамд await хийнэ;
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) нэг удаа. Хоёулаа `cancel()` хийх
[`Repeat`](../../reference/navkit/application.md#repeat) буцаана. Цохилт бүр үйл явдлын адил багц дотор ажилладаг тул
түүний дараа эффектүүд ажиллаж, нэг кадр зурагдана.

Виджетийн таймерыг `mounted()` дотор эхлүүлж, `unmounting()` дотор цуцална уу:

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

## Диск хүлээж болох юу ч давталт дээр ажиллахгүй

Удаан диск эсвэл тасарсан сүлжээний холболт дэлгэцийг хөлдөөх ёсгүй. Унших, бичих, жагсаах нь урсгал руу очдог;
давталт зөвхөн хариуг авна. Хэрэглэгчийн дөнгөж нэрлэсэн зам дээрх ганц хямд системийн дуудлага бол үл хамаарах
зүйл.

Виджетийн жижиг уншилтад [`navml.background.Background`](../../reference/navml/background.md#background)-ыг
ашиглана уу: `run(widget, func, *args, done=...)` нь `func(*args)`-ыг урсгал дээр, дараа нь `done(outcome)`-ыг
давталт дээр дуудаж, өөрчлөлт зурагдахаар програмыг сэрээнэ. Програм ажиллаагүй үед шууд хариулна.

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

Урсгал зөвхөн энгийн утгуудад хүрч болно, реактив атрибут эсвэл виджетэд хэзээ ч хүрэхгүй: үр дүнг `done`-д
дамжуулна уу.

Явцын цонхтой урт үйлдэлд Navigator-т
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) бий. Энэ нь `func`-ийг
урсгал дээр ажиллуулж, ажил хэсэг хугацаанаас удаан үргэлжилбэл л цонхыг нээнэ; цонхны *Болих* нь ажилчны шалгадаг
[`Job`](../../reference/navigator/lib/system/job.md#job)-ыг зогсооно.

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

Эхлүүлсэн даалгавар дотор цонх хэрэггүй бол `await asyncio.to_thread(func)` нь энгийн хэлбэр.

## Ямар нэг зүйл бүтэлгүйтэхэд

Боловсруулагч, эффект, таймер, эхлүүлсэн даалгавар эсвэл виджетийн `render()`-ээс гарсан онцгой тохиолдол
[`Application.fail()`](../../reference/navkit/application.md#applicationfail) руу очно. Анхдагчаар програм зогсож,
терминал сэргээгдсэний дараа [`run()`](../../reference/navkit/application.md#applicationrun) алдааг үүсгэнэ.
Алдааг харуулж, үргэлжлүүлэхийн тулд `True` буцаахаар
[`report_error()`](../../reference/navkit/application.md#applicationreport_error)-ыг дахин тодорхойлно уу; Navigator
алдааны цонхоороо яг ингэдэг.
