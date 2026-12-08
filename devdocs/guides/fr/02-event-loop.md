<!-- source: 211bd575d6ff -->
# La boucle d'événements

Tout s'exécute sur une seule boucle asyncio, qui appartient à
[`Application`](../../reference/navkit/application.md#application). Gestionnaires, effets, minuteries et dessin y
passent chacun leur tour ; seul le travail sur disque et sur le réseau part dans des threads.

## Démarrer et arrêter

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

[`run()`](../../reference/navkit/application.md#applicationrun) bloque jusqu'à l'appel de
[`exit(result)`](../../reference/navkit/application.md#applicationexit) et renvoie `result`.
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) fait la même chose sous forme de
coroutine, pour un appelant qui a déjà une boucle.

## Un tour de boucle

Chaque tour prend **tous les événements en file d'attente** (un lot), les distribue l'un après l'autre, exécute les
effets réactifs qu'ils ont mis en file, puis dessine **une seule** trame. La trame est comparée à la précédente, si
bien que seules les cellules modifiées sont écrites. Un collage ou un glisser de souris coûte un seul redessin, pas
un par événement.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Un widget demande à être redessiné avec [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate) ;
assigner l'un de ses attributs réactifs le fait pour vous.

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

## Poster des événements

[`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) met un événement en file comme si le terminal
l'avait envoyé. Il rejoint le lot en cours. Depuis un autre thread, utilisez plutôt
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Les gestionnaires sont `async def`

Chaque méthode `on_*` est attendue (`await`), elle doit donc être `async def` ; un simple `def` est refusé dès la
création de la classe.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Les hooks de cycle de vie qui ne peuvent pas être attendus là où ils sont appelés n'ont pas de nom en `on_` :
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) et
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) sont des méthodes ordinaires.

## Un gestionnaire lance le travail ; il ne l'attend pas

La boucle ne dessine qu'après le retour du gestionnaire. Un gestionnaire qui attend quelque chose qu'un appui de
touche ultérieur résoudrait -- la réponse d'une boîte de dialogue -- bloque la boucle : la boîte de dialogue n'est
jamais dessinée et la touche n'arrive jamais. Lancez ce genre de travail avec
[`spawn()`](../../reference/navkit/widget.md#widgetspawn) et rendez la main.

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

`Dialog.execute()` lève une exception s'il est attendu à l'intérieur d'un gestionnaire, au lieu de rester bloqué.
Une tâche lancée par `spawn()` est conservée par l'application, annulée à son arrêt, et une exception qui en sort est
signalée comme celle d'un gestionnaire.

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

## Minuteries

[`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) attend un callback
`async` toutes les *seconds* secondes ; [`call_later()`](../../reference/navkit/application.md#applicationcall_later)
une seule fois. Les deux renvoient un [`Repeat`](../../reference/navkit/application.md#repeat) à annuler avec
`cancel()`. Chaque tic s'exécute dans un lot, comme un événement : les effets sont vidés et une trame est dessinée
après lui.

Démarrez la minuterie d'un widget dans `mounted()` et annulez-la dans `unmounting()` :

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

## Rien de ce qui peut attendre un disque ne s'exécute sur la boucle

Un disque lent ou un montage réseau mort ne doit pas figer l'écran. Lectures, écritures et listages partent dans un
thread ; la boucle ne fait que recevoir la réponse. Les appels système uniques et peu coûteux sur un chemin que
l'utilisateur vient de nommer font exception.

Pour une petite lecture d'un widget, utilisez
[`navml.background.Background`](../../reference/navml/background.md#background) : `run(widget, func, *args, done=...)`
appelle `func(*args)` dans un thread, puis `done(outcome)` sur la boucle, et réveille l'application pour que le
changement soit dessiné. Sans application en cours d'exécution, il répond tout de suite.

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

Le thread ne peut toucher que des valeurs simples, jamais un attribut réactif ni un widget : passez le résultat à
`done`.

Pour une opération longue avec une boîte de progression, Navigator a
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Elle exécute `func` dans
un thread et n'ouvre la boîte que si le travail dure plus d'un instant ; le bouton Annuler de la boîte arrête le
[`Job`](../../reference/navigator/lib/system/job.md#job), que le travail vérifie.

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

Dans une tâche lancée par `spawn()`, `await asyncio.to_thread(func)` est la forme simple quand aucune boîte n'est
voulue.

## Quand quelque chose échoue

Une exception levée par un gestionnaire, un effet, une minuterie, une tâche lancée par `spawn()` ou le `render()`
d'un widget est transmise à [`Application.fail()`](../../reference/navkit/application.md#applicationfail). Par défaut,
l'application s'arrête et [`run()`](../../reference/navkit/application.md#applicationrun) relève l'erreur une fois le
terminal remis en état. Redéfinissez
[`report_error()`](../../reference/navkit/application.md#applicationreport_error) pour l'afficher, et renvoyez `True`
pour continuer, comme le fait Navigator avec sa boîte d'erreur.
