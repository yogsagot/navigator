<!-- source: 211bd575d6ff -->
# Olay döngüsü

Her şey, [`Application`](../../reference/navkit/application.md#application) nesnesinin sahip olduğu tek bir asyncio
döngüsünde çalışır. İşleyiciler, efektler, zamanlayıcılar ve çizim bu döngüde sırayla çalışır; yalnızca disk ve ağ
işleri iş parçacıklarına (thread) gider.

## Başlatmak ve durdurmak

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun),
[`exit(result)`](../../reference/navkit/application.md#applicationexit) çağrılana kadar bekler ve `result` değerini
döndürür. [`run_async()`](../../reference/navkit/application.md#applicationrun_async) aynı şeyin eşyordam (coroutine)
halidir; zaten bir döngüsü olan çağıran içindir.

## Döngünün bir turu

Her tur **kuyruktaki bütün olayları** (bir olay grubu) alır, onları birbiri ardına dağıtır, bu olayların kuyruğa
koyduğu reaktif efektleri çalıştırır ve ardından **tek** bir kare çizer. Kare bir öncekiyle karşılaştırılır, böylece
yalnızca değişen hücreler yazılır. Bir yapıştırma ya da fareyle sürükleme, olay başına bir değil, tek bir yeniden
çizime mal olur.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Bir widget yeniden çizim isteğini [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) ile yapar;
reaktif özniteliklerinden birine değer atamak bunu sizin yerinize yapar.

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

## Olay göndermek

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) bir olayı, terminal göndermiş gibi kuyruğa
koyar. Olay geçerli gruba katılır. Başka bir iş parçacığından bunun yerine
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) kullanın.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## İşleyiciler `async def` olur

Her `on_*` metodu await ile beklenir, bu yüzden `async def` olmalıdır; düz bir `def` sınıf oluşturulurken
reddedilir.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Çağrıldıkları yerde beklenemeyen yaşam döngüsü kancalarının `on_` adı yoktur:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) ve
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) düz metotlardır.

## Bir işleyici işi başlatır, beklemez

Döngü ancak işleyici döndükten sonra çizer. Sonraki bir tuşa basışın çözeceği bir şeyi -- bir iletişim kutusunun
yanıtını -- bekleyen bir işleyici döngüyü tutar: iletişim kutusu hiç çizilmez ve tuş hiç gelmez. Böyle bir işi
[`spawn()`](../../reference/navkit/widget.md#widgetspawn) ile başlatın ve dönün.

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

`Dialog.execute()`, bir işleyicinin içinde beklenirse takılıp kalmak yerine istisna fırlatır. Başlatılan bir
görevi uygulama saklar, uygulama durduğunda iptal eder ve görevden gelen bir istisna, bir işleyicininki gibi
bildirilir.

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

## Zamanlayıcılar

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) bir `async` geri
çağırmayı (callback) her *seconds* saniyede bir bekler;
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) ise bir kez. İkisi de `cancel()`
edilebilecek bir [`Repeat`](../../reference/navkit/application.md#repeat) döndürür. Her tik bir olay gibi bir grubun
içinde çalışır, böylece ardından efektler işlenir ve bir kare çizilir.

Bir widget'ın zamanlayıcısını `mounted()` içinde başlatın ve `unmounting()` içinde iptal edin:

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

## Diski bekleyebilecek hiçbir şey döngüde çalışmaz

Yavaş bir disk ya da ölü bir ağ bağlama noktası ekranı dondurmamalıdır. Okuma, yazma ve listeleme bir iş
parçacığına gider; döngü yalnızca yanıtı alır. Kullanıcının az önce adını verdiği bir yol üzerindeki tek ve ucuz
sistem çağrıları bunun istisnasıdır.

Bir widget'ın küçük bir okuması için
[`navml.background.Background`](../../reference/navml/background.md#background) kullanın:
`run(widget, func, *args, done=...)`, `func(*args)` çağrısını bir iş parçacığında yapar, ardından döngüde
`done(outcome)` çağrısını yapar ve değişikliğin çizilmesi için uygulamayı uyandırır. Çalışan bir uygulama yoksa
hemen yanıt verir.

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

İş parçacığı yalnızca düz değerlere dokunabilir, asla bir reaktif özniteliğe ya da bir widget'a dokunmaz: sonucu
`done` geri çağırmasına verin.

İlerleme kutusu olan uzun bir işlem için Navigator'da
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) vardır. `func` işlevini
bir iş parçacığında çalıştırır ve kutuyu yalnızca iş bir andan uzun sürerse açar; kutunun İptal düğmesi, işçinin
denetlediği [`Job`](../../reference/navigator/lib/system/job.md#job) nesnesini durdurur.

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

Başlatılmış bir görevin içinde, kutu istenmiyorsa düz biçim `await asyncio.to_thread(func)` olur.

## Bir şey başarısız olduğunda

Bir işleyiciden, bir efektten, bir zamanlayıcıdan, başlatılmış bir görevden ya da bir widget'ın `render()`
metodundan gelen istisna [`Application.fail()`](../../reference/navkit/application.md#applicationfail) metoduna gider.
Varsayılan olarak uygulama durur ve [`run()`](../../reference/navkit/application.md#applicationrun), terminal eski
haline getirildikten sonra hatayı fırlatır. Hatayı göstermek için
[`report_error()`](../../reference/navkit/application.md#applicationreport_error) metodunu geçersiz kılın ve devam
etmek için `True` döndürün; Navigator kendi hata kutusuyla böyle yapar.
