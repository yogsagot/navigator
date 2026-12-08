<!-- source: 211bd575d6ff -->
# Իրադարձությունների ցիկլը

Ամեն ինչ աշխատում է մեկ asyncio ցիկլի վրա, որը պատկանում է [`Application`](../../reference/navkit/application.md#application)-ին։ Մշակիչները, էֆեկտները, ժամաչափերը և նկարումը հերթով են աշխատում դրա վրա. հոսքերին են տրվում միայն սկավառակի և ցանցի հետ աշխատանքը։

## Գործարկում և կանգնեցում

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun)-ն արգելափակում է կատարումը, մինչև կանչվի [`exit(result)`](../../reference/navkit/application.md#applicationexit), և վերադարձնում է `result`-ը։ [`run_async()`](../../reference/navkit/application.md#applicationrun_async)-ը նույնն է՝ կորուտինի տեսքով, այն կանչողի համար, որն արդեն ցիկլ ունի։

## Ցիկլի մեկ պտույտը

Յուրաքանչյուր պտույտ վերցնում է **հերթում գտնվող բոլոր իրադարձությունները** (խմբաքանակ), դրանք մեկը մյուսի հետևից ուղարկում մշակման, գործարկում է դրանց հերթագրած ռեակտիվ էֆեկտները, իսկ հետո նկարում է **մեկ** կադր։ Կադրը համեմատվում է նախորդի հետ, ուստի գրվում են միայն փոխված բջիջները։ Տեղադրումը (paste) կամ մկնիկով քաշելը արժե մեկ վերանկարում, ոչ թե մեկը՝ յուրաքանչյուր իրադարձության համար։

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Վիջեթը վերանկարում է խնդրում [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate)-ով. նրա ռեակտիվ ատրիբուտներից որևէ մեկին արժեք վերագրելը դա անում է ձեր փոխարեն։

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

## Իրադարձությունների ուղարկում

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event)-ը իրադարձությունը հերթագրում է այնպես, կարծես այն ուղարկել է տերմինալը։ Այն միանում է ընթացիկ խմբաքանակին։ Մեկ այլ հոսքից դրա փոխարեն օգտագործեք [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread)։

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Մշակիչները `async def` են

Յուրաքանչյուր `on_*` մեթոդ սպասվում է (await), ուստի այն պետք է լինի `async def`. սովորական `def`-ը մերժվում է դասի ստեղծման պահին։

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Կյանքի ցիկլի հուկերը, որոնք հնարավոր չէ սպասել այնտեղ, որտեղ կանչվում են, `on_` անուն չունեն. [`mounted()`](../../reference/navkit/widget.md#widgetmounted)-ը և [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting)-ը սովորական մեթոդներ են։

## Մշակիչը սկսում է աշխատանքը, բայց չի սպասում դրան

Ցիկլը նկարում է միայն մշակիչի վերադառնալուց հետո։ Մշակիչը, որը սպասում է մի բանի, որը պետք է լուծեր ստեղնի ավելի ուշ սեղմումը (օրինակ՝ երկխոսության պատուհանի պատասխանը), պահում է ցիկլը. երկխոսության պատուհանը երբեք չի նկարվում, իսկ ստեղնը երբեք չի հասնում։ Նման աշխատանքը սկսեք [`spawn()`](../../reference/navkit/widget.md#widgetspawn)-ով և վերադարձեք։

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

`Dialog.execute()`-ը կախվելու փոխարեն բացառություն է նետում, եթե այն սպասվում է մշակիչի ներսում։ Գործարկված առաջադրանքը պահվում է հավելվածի կողմից, չեղարկվում է նրա կանգնելիս, և դրանից եկած բացառության մասին հաղորդվում է այնպես, ինչպես մշակիչից եկածի մասին։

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

## Ժամաչափեր

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every)-ն `async` հետկանչի ֆունկցիան սպասում է ամեն *seconds* վայրկյանը մեկ, [`call_later()`](../../reference/navkit/application.md#applicationcall_later)-ը՝ մեկ անգամ։ Երկուսն էլ վերադարձնում են [`Repeat`](../../reference/navkit/application.md#repeat), որը կարելի է չեղարկել `cancel()`-ով։ Յուրաքանչյուր տիկ աշխատում է խմբաքանակի ներսում՝ իրադարձության պես, ուստի դրանից հետո էֆեկտները գործարկվում են, և նկարվում է մեկ կադր։

Վիջեթի ժամաչափը սկսեք `mounted()`-ում և չեղարկեք `unmounting()`-ում.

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

## Սկավառակին սպասել կարող ոչինչ չի աշխատում ցիկլի վրա

Դանդաղ սկավառակը կամ չաշխատող ցանցային մոնտաժման կետը չպետք է սառեցնեն էկրանը։ Կարդալը, գրելը և ցուցակագրելը տրվում են հոսքի, իսկ ցիկլը միայն ստանում է պատասխանը։ Բացառություն են այն մեկական էժան համակարգային կանչերը (syscall), որոնք կատարվում են օգտատիրոջ նոր նշած ճանապարհի վրա։

Վիջեթի փոքր ընթերցման համար օգտագործեք [`navml.background.Background`](../../reference/navml/background.md#background). `run(widget, func, *args, done=...)`-ը կանչում է `func(*args)`-ը հոսքում, հետո `done(outcome)`-ը՝ ցիկլի վրա, և արթնացնում է հավելվածը, որպեսզի փոփոխությունը նկարվի։ Երբ ոչ մի հավելված չի աշխատում, այն պատասխանում է անմիջապես։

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

Հոսքը կարող է դիպչել միայն սովորական արժեքներին, երբեք՝ ռեակտիվ ատրիբուտի կամ վիջեթի. արդյունքը փոխանցեք `done`-ին։

Առաջընթացի պատուհանով երկար գործողության համար Navigator-ն ունի [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)։ Այն `func`-ը գործարկում է հոսքում և պատուհանը բացում է միայն այն դեպքում, եթե աշխատանքը մի պահից երկար է տևում. պատուհանի *Չեղարկել* կոճակը կանգնեցնում է [`Job`](../../reference/navigator/lib/system/job.md#job)-ը, որը ստուգում է աշխատող հոսքը։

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

Գործարկված առաջադրանքի ներսում `await asyncio.to_thread(func)`-ը պարզ տարբերակն է, երբ պատուհան պետք չէ։

## Երբ ինչ-որ բան ձախողվում է

Մշակիչից, էֆեկտից, ժամաչափից, գործարկված առաջադրանքից կամ վիջեթի `render()`-ից եկած բացառությունը գնում է [`Application.fail()`](../../reference/navkit/application.md#applicationfail)։ Լռելյայն հավելվածը կանգնում է, և [`run()`](../../reference/navkit/application.md#applicationrun)-ը նետում է սխալը տերմինալը վերականգնելուց հետո։ Վերասահմանեք [`report_error()`](../../reference/navkit/application.md#applicationreport_error)-ը՝ այն ցույց տալու համար, և վերադարձրեք `True`՝ շարունակելու համար, ինչպես անում է Navigator-ը իր սխալի պատուհանով։
