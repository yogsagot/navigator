<!-- source: 211bd575d6ff -->
# Ang event loop

Tumatakbo ang lahat sa iisang asyncio loop, na pag-aari ng
[`Application`](../../reference/navkit/application.md#application). Nagsasalitan dito ang mga handler, mga effect,
mga timer at ang pag-paint; ang gawain lang sa disk at sa network ang napupunta sa mga thread.

## Pagsisimula at paghinto

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

Naghihintay ang [`run()`](../../reference/navkit/application.md#applicationrun) hanggang tawagin ang
[`exit(result)`](../../reference/navkit/application.md#applicationexit), at ibinabalik nito ang `result`.
Ang [`run_async()`](../../reference/navkit/application.md#applicationrun_async) ay ang parehong bagay bilang
coroutine, para sa tumatawag na may loop na.

## Isang ikot ng loop

Sa bawat ikot, kinukuha ang **bawat event na nakapila** (isang batch), dini-dispatch ang mga ito nang isa-isa,
pinapatakbo ang mga reactive effect na ipinila ng mga ito, at saka nagpi-paint ng **isang** frame. Dini-diff ang
frame laban sa nauna, kaya ang mga nagbagong cell lang ang isinusulat. Isang repaint lang ang halaga ng isang paste o
ng pag-drag ng mouse, hindi isa bawat event.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Humihingi ang isang widget ng repaint sa pamamagitan ng
[`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); ginagawa ito para sa iyo kapag nag-assign ka sa
isa sa mga reactive attribute nito.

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

## Pag-post ng mga event

Ipinipila ng [`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) ang isang event na parang
ipinadala ito ng terminal. Sumasali ito sa kasalukuyang batch. Mula sa ibang thread, gamitin sa halip ang
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Ang mga handler ay `async def`

Ina-await ang bawat `on_*` method, kaya dapat itong `async def`; tinatanggihan ang isang karaniwang `def` sa oras na
gawin ang class.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Walang pangalang `on_` ang mga lifecycle hook na hindi maa-await sa lugar kung saan tinatawag ang mga ito:
ang [`mounted()`](../../reference/navkit/widget.md#widgetmounted) at ang
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ay mga karaniwang method.

## Sinisimulan ng handler ang gawain; hindi nito ito hinihintay

Nagpi-paint lang ang loop pagkatapos bumalik ng handler. Ang handler na nag-a-await ng isang bagay na lulutasin ng
isang susunod na pagpindot ng key -- ang sagot ng isang dialog box -- ay pumipigil sa loop: hindi kailanman
naiguguhit ang dialog box at hindi kailanman dumarating ang key. Simulan ang ganitong gawain sa pamamagitan ng
[`spawn()`](../../reference/navkit/widget.md#widgetspawn) at bumalik.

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

Nagre-raise ng exception ang `Dialog.execute()` kapag ina-await ito sa loob ng isang handler, sa halip na mabitin.
Iniingatan ng application ang isang task na na-spawn, kinakansela ito kapag huminto ang application, at iniuulat ang
exception mula rito tulad ng sa isang handler.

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

## Mga timer

Ina-await ng [`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) ang
isang `async` na callback tuwing *seconds*; ang [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
ay minsan lang. Pareho silang nagbabalik ng [`Repeat`](../../reference/navkit/application.md#repeat) na
maaaring i-`cancel()`. Tumatakbo ang bawat tick sa loob ng isang batch tulad ng isang event, kaya pinapatakbo ang mga
effect at isang frame ang iginuguhit pagkatapos nito.

Simulan ang timer ng isang widget sa `mounted()` at kanselahin ito sa `unmounting()`:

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

## Walang tumatakbo sa loop na maaaring maghintay sa disk

Hindi dapat ma-freeze ng mabagal na disk o ng patay na network mount ang screen. Napupunta sa isang thread ang
pagbasa, pagsulat at paglista; ang sagot lang ang kinukuha ng loop. Ang mga iisa at murang syscall sa isang path na
kapapangalan lang ng user ang eksepsiyon.

Para sa maliit na pagbasa ng isang widget, gamitin ang
[`navml.background.Background`](../../reference/navml/background.md#background):
tinatawag ng `run(widget, func, *args, done=...)` ang `func(*args)` sa isang thread, pagkatapos ay ang
`done(outcome)` sa loop, at ginigising nito ang application upang maiguhit ang pagbabago. Kapag walang tumatakbong
application, sumasagot ito agad.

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

Mga karaniwang value lang ang maaaring galawin ng thread, hindi kailanman ang isang reactive attribute o isang
widget: ibigay ang resulta sa `done`.

Para sa mahabang operasyon na may progress box, mayroon ang Navigator ng
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Pinapatakbo nito ang
`func` sa isang thread at binubuksan lang ang box kung tumagal ang gawain nang higit sa isang sandali; pinahihinto ng
button na Kansela ng box ang [`Job`](../../reference/navigator/lib/system/job.md#job), na sinusuri ng worker.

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

Sa loob ng isang task na na-spawn, ang `await asyncio.to_thread(func)` ang simpleng anyo kapag walang box na kailangan.

## Kapag may pumalya

Napupunta sa [`Application.fail()`](../../reference/navkit/application.md#applicationfail) ang exception mula sa
isang handler, isang effect, isang timer, isang task na na-spawn o sa `render()` ng isang widget. Bilang default,
humihinto ang application at nire-raise ng [`run()`](../../reference/navkit/application.md#applicationrun) ang
error kapag naibalik na sa dati ang terminal. I-override ang
[`report_error()`](../../reference/navkit/application.md#applicationreport_error) upang ipakita ito, at ibalik ang
`True` upang magpatuloy, gaya ng ginagawa ng Navigator sa error box nito.
