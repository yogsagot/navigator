<!-- source: 211bd575d6ff -->
# Kitanzi cha matukio

Kila kitu huendeshwa kwenye kitanzi kimoja cha asyncio, kinachomilikiwa na
[`Application`](../../reference/navkit/application.md#application). Vishughulikiaji, athari, vipima muda na uchoraji
vyote hupokezana juu yake; ni kazi ya diski na mtandao tu inayopelekwa kwenye nyuzi.

## Kuanzisha na kusimamisha

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) huzuia hadi
[`exit(result)`](../../reference/navkit/application.md#applicationexit) iitwe, kisha hurudisha `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) ni hiyo hiyo kama coroutine, kwa mwitaji
ambaye tayari ana kitanzi.

## Mzunguko mmoja wa kitanzi

Kila mzunguko huchukua **kila tukio lililo kwenye foleni** (kundi), huyasambaza moja baada ya jingine, huendesha
athari tendaji walizoweka kwenye foleni, kisha huchora fremu **moja**. Fremu hulinganishwa na ile iliyotangulia, kwa
hivyo seli zilizobadilika tu ndizo huandikwa. Ubandikaji au kuburuta kwa kipanya hugharimu mchoro mmoja, si mmoja kwa
kila tukio.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Wijeti huomba kuchorwa upya kwa [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); kugawa thamani
kwa mojawapo ya atribuuti zake tendaji hukufanyia hivyo.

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

## Kutuma matukio

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) huweka tukio kwenye foleni kana kwamba kituo
ndicho kimelituma. Hujiunga na kundi la sasa. Kutoka kwenye uzi mwingine tumia
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread) badala yake.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Vishughulikiaji ni `async def`

Kila mbinu ya `on_*` husubiriwa (awaited), kwa hivyo lazima iwe `async def`; `def` ya kawaida hukataliwa darasa
linapoundwa.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Hook za mzunguko wa maisha ambazo haziwezi kusubiriwa pale zinapoitwa hazina jina la `on_`:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) na
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ni mbinu za kawaida.

## Kishughulikiaji huanzisha kazi; hakiisubiri

Kitanzi huchora tu baada ya kishughulikiaji kurudi. Kishughulikiaji kinachosubiri kitu ambacho mbonyezo wa kitufe
unaofuata ungekitatua -- jibu la kisanduku cha mazungumzo -- hushikilia kitanzi: kisanduku hakichorwi kamwe na
kitufe hakifiki kamwe. Anzisha kazi kama hiyo kwa [`spawn()`](../../reference/navkit/widget.md#widgetspawn) na
urudi.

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

`Dialog.execute()` hutupa hitilafu (exception) ikisubiriwa ndani ya kishughulikiaji, badala ya kukwama. Kazi (task)
iliyoanzishwa kwa `spawn()` huhifadhiwa na programu, hughairiwa programu inaposimama, na hitilafu kutoka kwake
huripotiwa kama ya kishughulikiaji.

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

## Vipima muda

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) husubiri callback ya
`async` kila baada ya sekunde *seconds*; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
mara moja. Zote mbili hurudisha [`Repeat`](../../reference/navkit/application.md#repeat) ya kuitwa `cancel()`. Kila
mpigo huendeshwa ndani ya kundi kama tukio, kwa hivyo athari hutekelezwa na fremu moja huchorwa baada yake.

Anzisha kipima muda cha wijeti katika `mounted()` na ukighairi katika `unmounting()`:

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

## Hakuna kinachoweza kusubiri diski kinachoendeshwa kwenye kitanzi

Diski ya polepole au sehemu ya mtandao iliyokufa isiigandishe skrini. Kusoma, kuandika na kuorodhesha hupelekwa
kwenye uzi; kitanzi hupokea jibu tu. Simu moja nafuu ya mfumo (syscall) kwenye njia ambayo mtumiaji ameitaja hivi
punde ndiyo isipokuwa.

Kwa usomaji mdogo wa wijeti, tumia
[`navml.background.Background`](../../reference/navml/background.md#background):
`run(widget, func, *args, done=...)` huita `func(*args)` kwenye uzi, kisha `done(outcome)` kwenye kitanzi, na
huiamsha programu ili badiliko lichorwe. Bila programu inayoendeshwa hujibu papo hapo.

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

Uzi unaweza kugusa thamani za kawaida tu, kamwe si atribuuti tendaji wala wijeti: kabidhi matokeo kwa `done`.

Kwa operesheni ndefu yenye kisanduku cha maendeleo, Navigator ina
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Huendesha `func` kwenye
uzi na hufungua kisanduku tu ikiwa kazi inachukua zaidi ya muda mfupi; kitufe cha Ghairi cha kisanduku husimamisha
[`Job`](../../reference/navigator/lib/system/job.md#job), ambayo mfanyakazi (worker) huikagua.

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

Ndani ya kazi iliyoanzishwa kwa `spawn()`, `await asyncio.to_thread(func)` ndiyo njia rahisi wakati kisanduku
hakihitajiki.

## Kitu kinaposhindwa

Hitilafu kutoka kwa kishughulikiaji, athari, kipima muda, kazi iliyoanzishwa kwa `spawn()` au `render()` ya wijeti
huenda kwa [`Application.fail()`](../../reference/navkit/application.md#applicationfail). Kwa chaguo-msingi programu
husimama na [`run()`](../../reference/navkit/application.md#applicationrun) hutupa hitilafu hiyo mara kituo
kinaporejeshwa. Batilisha [`report_error()`](../../reference/navkit/application.md#applicationreport_error) ili
kuionyesha na urudishe `True` ili kuendelea, kama Navigator inavyofanya kwa kisanduku chake cha hitilafu.
