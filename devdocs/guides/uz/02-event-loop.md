<!-- source: 211bd575d6ff -->
# Hodisalar sikli

Hamma narsa [`Application`](../../reference/navkit/application.md#application) egalik qiladigan bitta asyncio
siklida ishlaydi. Ishlovchilar, effektlar, taymerlar va chizish unda navbat bilan bajariladi; faqat disk va tarmoq
ishlari oqimlarga beriladi.

## Ishga tushirish va toʻxtatish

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
[`exit(result)`](../../reference/navkit/application.md#applicationexit) chaqirilguncha bloklaydi va `result` ni
qaytaradi. [`run_async()`](../../reference/navkit/application.md#applicationrun_async) -- xuddi shuning oʻzi,
lekin korutina koʻrinishida, allaqachon sikli bor chaqiruvchi uchun.

## Siklning bitta aylanishi

Har bir aylanish **navbatdagi barcha hodisalarni** (paketni) oladi, ularni birin-ketin yetkazadi, ular navbatga
qoʻygan reaktiv effektlarni ishga tushiradi va keyin **bitta** kadr chizadi. Kadr oldingisi bilan solishtiriladi,
shuning uchun faqat oʻzgargan katakchalar yoziladi. Qoʻyish (paste) yoki sichqoncha bilan sudrash har bir hodisa
uchun emas, bitta qayta chizishga tushadi.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Vidjet qayta chizishni [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) bilan soʻraydi; uning
reaktiv atributlaridan biriga qiymat berish buni siz uchun bajaradi.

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

## Hodisalarni yuborish

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) hodisani xuddi terminal yuborgandek navbatga
qoʻyadi. U joriy paketga qoʻshiladi. Boshqa oqimdan uning oʻrniga
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) dan foydalaning.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Ishlovchilar `async def`

Har bir `on_*` metodi kutiladi (await), shuning uchun u `async def` boʻlishi shart; oddiy `def` sinf yaratilayotganda
rad etiladi.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Chaqiriladigan joyida kutib boʻlmaydigan hayot sikli hooklarining `on_` nomi yoʻq:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) va
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) oddiy metodlar.

## Ishlovchi ishni boshlaydi, uni kutmaydi

Sikl faqat ishlovchi qaytgandan keyin chizadi. Keyingi tugma bosilishi hal qiladigan narsani -- muloqot oynasining
javobini -- kutadigan ishlovchi siklni ushlab qoladi: muloqot oynasi hech qachon chizilmaydi va tugma hech qachon
kelmaydi. Bunday ishni [`spawn()`](../../reference/navkit/widget.md#widgetspawn) bilan boshlang va qayting.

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

`Dialog.execute()` ishlovchi ichida kutilsa, osilib qolish oʻrniga istisno chiqaradi. Ishga tushirilgan vazifani
ilova saqlab turadi, u toʻxtaganda bekor qiladi, vazifadagi istisno esa ishlovchinikidek xabar qilinadi.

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

## Taymerlar

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) `async` qayta
chaqiruv funksiyasini (callback) har *seconds* soniyada kutadi;
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) -- bir marta. Ikkalasi ham `cancel()`
qilish uchun [`Repeat`](../../reference/navkit/application.md#repeat) qaytaradi. Har bir tik hodisa kabi paket
ichida bajariladi, shuning uchun undan keyin effektlar ishga tushiriladi va bitta kadr chiziladi.

Vidjet taymerini `mounted()` da ishga tushiring va `unmounting()` da bekor qiling:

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

## Diskni kutishi mumkin boʻlgan hech narsa siklda bajarilmaydi

Sekin disk yoki ishlamay qolgan tarmoq ulanishi ekranni muzlatib qoʻymasligi kerak. Oʻqish, yozish va roʻyxatni
olish oqimga beriladi; sikl faqat javobni oladi. Foydalanuvchi hozirgina koʻrsatgan yoʻldagi bitta arzon tizim
chaqiruvlari (syscall) bundan istisno.

Vidjetning kichik oʻqishi uchun [`navml.background.Background`](../../reference/navml/background.md#background) dan
foydalaning: `run(widget, func, *args, done=...)` `func(*args)` ni oqimda, keyin `done(outcome)` ni siklda chaqiradi
va oʻzgarish chizilishi uchun ilovani uygʻotadi. Ilova ishlamayotgan boʻlsa, darhol javob beradi.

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

Oqim faqat oddiy qiymatlarga tegishi mumkin, hech qachon reaktiv atributga yoki vidjetga emas: natijani `done` ga
bering.

Progress oynasi bilan uzoq amal uchun Navigatorda
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) bor. U `func` ni oqimda
ishga tushiradi va oynani faqat ish bir lahzadan uzoqroq davom etsagina ochadi; oynadagi *Bekor* tugmasi
[`Job`](../../reference/navigator/lib/system/job.md#job) ni toʻxtatadi, ishchi esa uni tekshirib turadi.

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

Ishga tushirilgan vazifa ichida, oyna kerak boʻlmasa, `await asyncio.to_thread(func)` -- oddiy shakl.

## Biror narsa muvaffaqiyatsiz boʻlganda

Ishlovchi, effekt, taymer, ishga tushirilgan vazifa yoki vidjetning `render()` idagi istisno
[`Application.fail()`](../../reference/navkit/application.md#applicationfail) ga boradi. Standart holatda ilova
toʻxtaydi va terminal avvalgi holiga keltirilgach,
[`run()`](../../reference/navkit/application.md#applicationrun) xatoni chiqaradi. Uni koʻrsatish va ishni davom
ettirish uchun [`report_error()`](../../reference/navkit/application.md#applicationreport_error) ni qayta aniqlang
va `True` qaytaring, Navigator oʻzining xato oynasi bilan shunday qiladi.
