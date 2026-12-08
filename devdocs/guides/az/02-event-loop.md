<!-- source: 211bd575d6ff -->
# Hadisə dövrü

Hər şey [`Application`](../../reference/navkit/application.md#application)-a məxsus bir asyncio dövründə işləyir.
Emaledicilər, effektlər, taymerlər və çəkmə növbə ilə onda işləyir; yalnız disk və şəbəkə işi axınlara (thread)
gedir.

## Başlatmaq və dayandırmaq

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun)
[`exit(result)`](../../reference/navkit/application.md#applicationexit) çağırılana qədər bloklayır və `result`-u
qaytarır. [`run_async()`](../../reference/navkit/application.md#applicationrun_async) artıq dövrü olan çağırıcı üçün
korutin şəklində eyni şeydir.

## Dövrün bir dövrəsi

Hər dövrə **növbədə olan bütün hadisələri** (paketi) götürür, onları bir-birinin ardınca ötürür, onların növbəyə
qoyduğu reaktiv effektləri işlədir və sonra **bir** kadr çəkir. Kadr əvvəlki ilə müqayisə olunur, buna görə yalnız
dəyişmiş xanalar yazılır. Yapışdırma və ya siçanla sürükləmə hər hadisə üçün deyil, bir dəfə yenidən çəkilməyə başa
gəlir.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Vidcet [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) ilə yenidən çəkilməyi istəyir; onun
reaktiv atributlarından birinə qiymət mənimsətmək bunu sizin əvəzinizə edir.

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

## Hadisələri göndərmək

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) hadisəni terminal göndərmiş kimi növbəyə
qoyur. O, cari paketə qoşulur. Başqa axından bunun əvəzinə
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) istifadə edin.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Emaledicilər `async def`-dir

Hər `on_*` metodu gözlənilir (await), buna görə o, `async def` olmalıdır; adi `def` sinif yaradılanda rədd edilir.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Çağırıldıqları yerdə gözlənilə bilməyən həyat dövrü qarmaqlarının `on_` adı yoxdur:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) və
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) adi metodlardır.

## Emaledici işi başladır, onu gözləmir

Dövr yalnız emaledici qayıtdıqdan sonra çəkir. Sonrakı düymə basılmasının həll edəcəyi bir şeyi -- dialoqun
cavabını -- gözləyən emaledici dövrü saxlayır: dialoq heç vaxt çəkilmir, düymə isə heç vaxt gəlmir. Belə işi
[`spawn()`](../../reference/navkit/widget.md#widgetspawn) ilə başladın və qayıdın.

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

`Dialog.execute()` emaledicinin içində gözlənilsə, donub qalmaq əvəzinə istisna atır. Başladılmış tapşırığı tətbiq
saxlayır, tətbiq dayananda onu ləğv edir, ondan gələn istisna isə emaledicininki kimi bildirilir.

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

## Taymerlər

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) `async` geri çağırma
funksiyasını (callback) hər *seconds* saniyədən bir gözləyir;
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) isə bir dəfə. Hər ikisi `cancel()`
üçün [`Repeat`](../../reference/navkit/application.md#repeat) qaytarır. Hər tıqqıltı hadisə kimi paketin içində
işləyir, buna görə ondan sonra effektlər icra olunur və bir kadr çəkilir.

Vidcetin taymerini `mounted()`-də başladın və `unmounting()`-də ləğv edin:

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

## Diski gözləyə bilən heç nə dövrdə işləmir

Yavaş disk və ya cavab verməyən şəbəkə qoşulması ekranı dondurmamalıdır. Oxuma, yazma və siyahıya alma axına gedir;
dövr yalnız cavabı götürür. İstifadəçinin yenicə adını verdiyi yol üzərində tək, ucuz sistem çağırışları istisnadır.

Vidcetin kiçik oxuması üçün [`navml.background.Background`](../../reference/navml/background.md#background)
istifadə edin: `run(widget, func, *args, done=...)` `func(*args)`-ı axında, sonra `done(outcome)`-u dövrdə çağırır
və dəyişikliyin çəkilməsi üçün tətbiqi oyadır. Heç bir tətbiq işləmirsə, dərhal cavab verir.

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

Axın yalnız adi qiymətlərə toxuna bilər, heç vaxt reaktiv atributa və ya vidcetə yox: nəticəni `done`-a ötürün.

Gedişat pəncərəsi olan uzun əməliyyat üçün Navigator-da
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) var. O, `func`-ı axında
işlədir və pəncərəni yalnız iş bir andan uzun çəkərsə açır; pəncərənin *Ləğv et* düyməsi işçinin yoxladığı
[`Job`](../../reference/navigator/lib/system/job.md#job)-u dayandırır.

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

Başladılmış tapşırığın içində pəncərə lazım deyilsə, sadə forma `await asyncio.to_thread(func)`-dır.

## Nəsə uğursuz olanda

Emaledicidən, effektdən, taymerdən, başladılmış tapşırıqdan və ya vidcetin `render()`-indən gələn istisna
[`Application.fail()`](../../reference/navkit/application.md#applicationfail)-a gedir. Susmaya görə tətbiq dayanır
və terminal bərpa olunduqdan sonra [`run()`](../../reference/navkit/application.md#applicationrun) xətanı atır.
Onu göstərmək və `True` qaytarıb işə davam etmək üçün
[`report_error()`](../../reference/navkit/application.md#applicationreport_error) metodunu yenidən təyin edin,
Navigator öz xəta pəncərəsi ilə belə edir.
