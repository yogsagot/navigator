<!-- source: 211bd575d6ff -->
# Zanka dogodkov

Vse teče na eni zanki asyncio, ki jo ima v lasti [`Application`](../../reference/navkit/application.md#application). Obravnavalniki, učinki, časovniki in izris se na njej izmenjujejo; le delo z diskom in omrežjem gre v niti.

## Zagon in ustavitev

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) blokira, dokler se ne pokliče [`exit(result)`](../../reference/navkit/application.md#applicationexit), in vrne `result`. [`run_async()`](../../reference/navkit/application.md#applicationrun_async) je isto v obliki korutine, za klicatelja, ki zanko že ima.

## En obhod zanke

Vsak obhod vzame **vse dogodke v vrsti** (paket), jih enega za drugim razpošlje, izvede reaktivne učinke, ki so jih ti postavili v vrsto, nato pa izriše **eno** sličico. Sličica se primerja s prejšnjo, zato se zapišejo le spremenjene celice. Lepljenje ali vlečenje z miško stane en izris, ne enega za vsak dogodek.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Gradnik zahteva ponovni izris z [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate); prireditev enemu od njegovih reaktivnih atributov to naredi namesto vas.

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

## Pošiljanje dogodkov

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) postavi dogodek v vrsto, kot bi ga poslal terminal. Pridruži se trenutnemu paketu. Iz druge niti uporabite [`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Obravnavalniki so `async def`

Na vsako metodo `on_*` se čaka (await), zato mora biti `async def`; navaden `def` je zavrnjen že ob ustvarjanju razreda.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Kavlja življenjskega cikla, na katera na mestu klica ni mogoče čakati, nimata imena z `on_`: [`mounted()`](../../reference/navkit/widget.md#widgetmounted) in [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) sta navadni metodi.

## Obravnavalnik delo začne, ne čaka nanj

Zanka izriše šele, ko obravnavalnik vrne. Obravnavalnik, ki čaka na nekaj, kar bi razrešil šele poznejši pritisk tipke -- na odgovor pogovornega okna --, zadrži zanko: pogovorno okno se nikoli ne izriše in tipka nikoli ne prispe. Tako delo začnite s [`spawn()`](../../reference/navkit/widget.md#widgetspawn) in vrnite.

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

`Dialog.execute()` sproži izjemo, če se nanj čaka znotraj obravnavalnika, namesto da bi obvisel. Zagnano opravilo hrani aplikacija, ob njeni ustavitvi se prekliče, njegova izjema pa se sporoči enako kot izjema obravnavalnika.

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

## Časovniki

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) vsakih *seconds* sekund pokliče in počaka na povratni klic `async`; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) enkrat. Oba vrneta [`Repeat`](../../reference/navkit/application.md#repeat), ki ga prekličete s `cancel()`. Vsak tik teče znotraj paketa kot dogodek, zato se po njem izvedejo učinki in izriše ena sličica.

Časovnik gradnika zaženite v `mounted()` in ga prekličite v `unmounting()`:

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

## Nič, kar lahko čaka na disk, ne teče na zanki

Počasen disk ali mrtev omrežni priklop ne sme zamrzniti zaslona. Branje, pisanje in izpisovanje vsebine map gredo v nit; zanka le prevzame odgovor. Izjema so posamezni poceni sistemski klici na poti, ki jo je uporabnik pravkar navedel.

Za majhno branje gradnika uporabite [`navml.background.Background`](../../reference/navml/background.md#background): `run(widget, func, *args, done=...)` pokliče `func(*args)` v niti, nato `done(outcome)` na zanki, in zbudi aplikacijo, da se sprememba izriše. Kadar ne teče nobena aplikacija, odgovori takoj.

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

Nit sme uporabljati le navadne vrednosti, nikoli reaktivnega atributa ali gradnika: rezultat predajte `done`.

Za dolgo operacijo z oknom napredka ima Navigator [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Ta požene `func` v niti in okno odpre le, če delo traja dlje kot trenutek; gumb *Prekliči* v oknu ustavi [`Job`](../../reference/navigator/lib/system/job.md#job), ki ga delavec preverja.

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

Znotraj zagnanega opravila je `await asyncio.to_thread(func)` preprosta oblika, kadar okno ni potrebno.

## Ko gre kaj narobe

Izjema iz obravnavalnika, učinka, časovnika, zagnanega opravila ali metode `render()` gradnika gre v [`Application.fail()`](../../reference/navkit/application.md#applicationfail). Privzeto se aplikacija ustavi in [`run()`](../../reference/navkit/application.md#applicationrun) sproži napako, ko je terminal povrnjen. Prepišite [`report_error()`](../../reference/navkit/application.md#applicationreport_error), da jo prikažete, in vrnite `True`, da se delo nadaljuje, kot to počne Navigator s svojim oknom z napako.
