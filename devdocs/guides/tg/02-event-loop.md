<!-- source: 211bd575d6ff -->
# Даври ҳодисаҳо

Ҳама чиз дар як даври asyncio иҷро мешавад, ки соҳибаш [`Application`](../../reference/navkit/application.md#application)
аст. Коркардкунандаҳо, эффектҳо, таймерҳо ва кашидан дар он навбат ба навбат кор мекунанд; танҳо кор бо диск ва
шабака ба риштаҳо меравад.

## Оғоз ва қатъ

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) то даъвати
[`exit(result)`](../../reference/navkit/application.md#applicationexit) интизор мешавад ва `result`-ро бармегардонад.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) ҳамин аст, вале ҳамчун корутина, барои
даъваткунандае, ки аллакай даври худро дорад.

## Як гардиши давр

Ҳар гардиш **ҳамаи ҳодисаҳои дар навбатбуда**-ро мегирад (даста), онҳоро паси ҳам тақсим мекунад, эффектҳои
реактивиеро, ки онҳо ба навбат гузоштанд, иҷро мекунад ва баъд **як** кадр мекашад. Кадр бо кадри қаблӣ муқоиса
мешавад, бинобар ин танҳо ҳуҷайраҳои тағйирёфта навишта мешаванд. Гузоштан (paste) ё кашидани муш ба як аз нав
кашидан арзиш дорад, на ба як кашидан барои ҳар ҳодиса.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Виҷет бо [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) аз нав кашиданро талаб мекунад;
таъин кардани яке аз атрибутҳои реактивии он инро худ ба ҷои шумо мекунад.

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

## Фиристодани ҳодисаҳо

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) ҳодисаро ба навбат мегузорад, гӯё терминал
онро фиристода бошад. Он ба дастаи ҷорӣ ҳамроҳ мешавад. Аз риштаи дигар ба ҷои он
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread)-ро истифода баред.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Коркардкунандаҳо `async def` мебошанд

Ҳар методи `on_*` интизор (await) карда мешавад, бинобар ин бояд `async def` бошад; `def`-и оддӣ ҳангоми сохтани
синф рад карда мешавад.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Хукҳои давраи ҳаёт, ки дар ҷои даъваташон интизор карда намешаванд, номи `on_` надоранд:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) ва
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) методҳои оддӣ мебошанд.

## Коркардкунанда корро оғоз мекунад; интизори он намешавад

Давр танҳо пас аз бозгашти коркардкунанда мекашад. Коркардкунандае, ки интизори чизест, ки онро пахши минбаъдаи
тугма ҳал мекунад -- ҷавоби равзанаи гуфтугӯ --, даврро нигоҳ медорад: равзанаи гуфтугӯ ҳеҷ гоҳ кашида намешавад ва
тугма ҳеҷ гоҳ намерасад. Чунин корро бо [`spawn()`](../../reference/navkit/widget.md#widgetspawn) оғоз кунед ва
баргардед.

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

`Dialog.execute()` агар дар дохили коркардкунанда интизор карда шавад, ба ҷои овезон шудан истисно мебарорад.
Вазифаи оғозкардашударо барнома нигоҳ медорад, ҳангоми қатъи барнома бекор карда мешавад ва истиснои он мисли
истиснои коркардкунанда гузориш дода мешавад.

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

## Таймерҳо

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) функсияи бозхонди
`async`-ро ҳар *seconds* сония интизор мекунад; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
як бор. Ҳар ду [`Repeat`](../../reference/navkit/application.md#repeat)-ро бармегардонанд, ки бо `cancel()` бекор
мешавад. Ҳар тик мисли ҳодиса дар дохили даста иҷро мешавад, бинобар ин баъд аз он эффектҳо иҷро мешаванд ва як кадр
кашида мешавад.

Таймери виҷетро дар `mounted()` оғоз кунед ва дар `unmounting()` бекор кунед:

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

## Ҳеҷ чизе, ки метавонад интизори диск шавад, дар давр иҷро намешавад

Диски суст ё пайвасти шабакавии мурда набояд экранро ях кунонад. Хондан, навиштан ва рӯйхат кардан ба ришта
мераванд; давр танҳо ҷавобро мегирад. Истисно даъватҳои системавии арзони ягона барои роҳест, ки корбар ҳоло номбар
кард.

Барои хондани хурди виҷет [`navml.background.Background`](../../reference/navml/background.md#background)-ро
истифода баред: `run(widget, func, *args, done=...)` `func(*args)`-ро дар ришта, баъд `done(outcome)`-ро дар давр
даъват мекунад ва барномаро бедор мекунад, то тағйир кашида шавад. Агар барнома иҷро нашавад, он фавран ҷавоб
медиҳад.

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

Ришта метавонад танҳо ба қиматҳои оддӣ даст расонад, ҳеҷ гоҳ ба атрибути реактивӣ ё виҷет: натиҷаро ба `done`
супоред.

Барои амали дароз бо равзанаи пешрафт Navigator
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)-ро дорад. Он `func`-ро
дар ришта иҷро мекунад ва равзанаро танҳо вақте мекушояд, ки кор аз як лаҳза дарозтар тӯл кашад; тугмаи *Бекор*-и
равзана [`Job`](../../reference/navigator/lib/system/job.md#job)-ро қатъ мекунад, ки коргар онро месанҷад.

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

Дар дохили вазифаи оғозкардашуда `await asyncio.to_thread(func)` шакли оддӣ аст, вақте ки равзана лозим нест.

## Вақте ки чизе хато мекунад

Истисно аз коркардкунанда, эффект, таймер, вазифаи оғозкардашуда ё `render()`-и виҷет ба
[`Application.fail()`](../../reference/navkit/application.md#applicationfail) меравад. Ба таври пешфарз барнома қатъ
мешавад ва [`run()`](../../reference/navkit/application.md#applicationrun) пас аз барқарор шудани терминал хаторо
мебарорад. [`report_error()`](../../reference/navkit/application.md#applicationreport_error)-ро бознавис кунед, то
онро нишон диҳед, ва барои давом додан `True` баргардонед, чунон ки Navigator бо равзанаи хатои худ мекунад.
