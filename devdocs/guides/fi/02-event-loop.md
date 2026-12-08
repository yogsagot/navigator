<!-- source: 211bd575d6ff -->
# Tapahtumasilmukka

Kaikki ajetaan yhdessä asyncio-silmukassa, jonka omistaa
[`Application`](../../reference/navkit/application.md#application). Käsittelijät, efektit, ajastimet ja piirtäminen
vuorottelevat siinä; vain levy- ja verkkotyö menee säikeisiin.

## Käynnistys ja pysäytys

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) on estävä, kunnes
[`exit(result)`](../../reference/navkit/application.md#applicationexit) kutsutaan, ja palauttaa `result`-arvon.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) on sama korutiinina kutsujalle, jolla
on jo silmukka.

## Silmukan yksi kierros

Kukin kierros ottaa **kaikki jonossa olevat tapahtumat** (erän), välittää ne yksi kerrallaan, ajaa niiden jonoon
laittamat reaktiiviset efektit ja piirtää sitten **yhden** ruudun. Ruutua verrataan edelliseen, joten vain
muuttuneet solut kirjoitetaan. Liittäminen tai hiiren vetäminen maksaa yhden uudelleenpiirron, ei yhtä tapahtumaa
kohden.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Widget pyytää uudelleenpiirtoa [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate)-metodilla;
jonkin sen reaktiivisen attribuutin asettaminen tekee sen puolestasi.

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

## Tapahtumien lähettäminen

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) laittaa tapahtuman jonoon ikään kuin pääte
olisi lähettänyt sen. Se liittyy meneillään olevaan erään. Toisesta säikeestä käytä sen sijaan
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread)-metodia.

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Käsittelijät ovat `async def`

Jokaista `on_*`-metodia odotetaan (await), joten sen täytyy olla `async def`; tavallinen `def` hylätään jo luokkaa
luotaessa.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Elinkaarikoukuilla, joita ei voi odottaa kutsukohdassaan, ei ole `on_`-nimeä:
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) ja
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ovat tavallisia metodeja.

## Käsittelijä aloittaa työn; se ei odota sitä

Silmukka piirtää vasta, kun käsittelijä palaa. Käsittelijä, joka odottaa jotain, minkä myöhempi näppäinpainallus
ratkaisisi -- valintaikkunan vastausta --, pitää silmukan kiinni: valintaikkunaa ei koskaan piirretä eikä
näppäinpainallus koskaan saavu. Aloita tällainen työ [`spawn()`](../../reference/navkit/widget.md#widgetspawn)-metodilla
ja palaa.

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

`Dialog.execute()` nostaa poikkeuksen, jos sitä odotetaan käsittelijän sisällä, sen sijaan että jäisi jumiin.
Sovellus pitää käynnistetyn tehtävän tallessa ja peruu sen pysähtyessään, ja tehtävän poikkeus raportoidaan kuten
käsittelijän.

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

## Ajastimet

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) odottaa `async`-takaisinkutsua
*seconds* sekunnin välein; [`call_later()`](../../reference/navkit/application.md#applicationcall_later) kerran.
Molemmat palauttavat [`Repeat`](../../reference/navkit/application.md#repeat)-olion, jonka voi perua `cancel()`-metodilla.
Jokainen tikitys ajetaan erän sisällä kuten tapahtuma, joten efektit ajetaan ja sen jälkeen piirretään yksi ruutu.

Käynnistä widgetin ajastin `mounted()`-metodissa ja peru se `unmounting()`-metodissa:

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

## Silmukassa ei ajeta mitään, mikä voi jäädä odottamaan levyä

Hidas levy tai kuollut verkkoliitos ei saa jäädyttää näyttöä. Lukeminen, kirjoittaminen ja listaaminen menevät
säikeeseen; silmukka ottaa vain vastauksen. Poikkeus ovat yksittäiset halvat järjestelmäkutsut polulle, jonka
käyttäjä juuri nimesi.

Widgetin pieneen lukuun käytä [`navml.background.Background`](../../reference/navml/background.md#background)-luokkaa:
`run(widget, func, *args, done=...)` kutsuu `func(*args)` säikeessä, sitten `done(outcome)` silmukassa, ja herättää
sovelluksen, jotta muutos piirretään. Kun mikään sovellus ei ole käynnissä, se vastaa heti.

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

Säie saa koskea vain tavallisiin arvoihin, ei koskaan reaktiiviseen attribuuttiin eikä widgetiin: anna tulos
`done`-funktiolle.

Pitkää, edistymisikkunan kanssa ajettavaa toimintoa varten Navigatorissa on
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Se ajaa `func`-funktion
säikeessä ja avaa ikkunan vain, jos työ kestää hetkeä pidempään; ikkunan Peruuta-painike pysäyttää
[`Job`](../../reference/navigator/lib/system/job.md#job)-olion, jota työsäie tarkistaa.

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

Käynnistetyn tehtävän sisällä `await asyncio.to_thread(func)` on yksinkertainen muoto, kun ikkunaa ei haluta.

## Kun jokin epäonnistuu

Käsittelijän, efektin, ajastimen, käynnistetyn tehtävän tai widgetin `render()`-metodin poikkeus menee
[`Application.fail()`](../../reference/navkit/application.md#applicationfail)-metodille. Oletuksena sovellus
pysähtyy ja [`run()`](../../reference/navkit/application.md#applicationrun) nostaa virheen, kun pääte on palautettu
ennalleen. Ylikirjoita [`report_error()`](../../reference/navkit/application.md#applicationreport_error) näyttämään
virhe ja palauta `True` jatkaaksesi, kuten Navigator tekee virheikkunallaan.
