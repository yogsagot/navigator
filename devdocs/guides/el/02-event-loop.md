<!-- source: 211bd575d6ff -->
# Ο βρόχος συμβάντων

Τα πάντα εκτελούνται σε έναν βρόχο asyncio, που ανήκει στην
[`Application`](../../reference/navkit/application.md#application). Οι χειριστές, τα εφέ, οι χρονοδιακόπτες και η
σχεδίαση εκτελούνται εκ περιτροπής σε αυτόν· μόνο η δουλειά με τον δίσκο και το δίκτυο πηγαίνει σε νήματα.

## Εκκίνηση και τερματισμός

```python
from navkit.application import Application


class MyApp(Application):
    async def on_start(self):
        ...  # the terminal is ready; the first frame has not been painted yet

    async def on_stop(self):
        ...  # the loop has ended; the terminal is not restored yet


result = MyApp(root_widget, title="My app").run()
```

Η [`run()`](../../reference/navkit/application.md#applicationrun) μπλοκάρει μέχρι να κληθεί η
[`exit(result)`](../../reference/navkit/application.md#applicationexit) και επιστρέφει το `result`. Η
[`run_async()`](../../reference/navkit/application.md#applicationrun_async) είναι το ίδιο ως coroutine, για κώδικα που
καλεί και έχει ήδη βρόχο.

## Ένας γύρος του βρόχου

Κάθε γύρος παίρνει **όλα τα συμβάντα που βρίσκονται στην ουρά** (μια δέσμη), τα διανέμει το ένα μετά το άλλο,
εκτελεί τα αντιδραστικά εφέ που αυτά έβαλαν στην ουρά και κατόπιν σχεδιάζει **ένα** καρέ. Το καρέ συγκρίνεται με το
προηγούμενο, οπότε γράφονται μόνο τα κελιά που άλλαξαν. Μια επικόλληση ή ένα σύρσιμο με το ποντίκι κοστίζει μία
επανασχεδίαση, όχι μία ανά συμβάν.

```text
wait for an event
  -> dispatch it, and every other event already queued   (handlers run)
  -> flush reactive effects                              (effects run)
  -> paint once, if anything asked for it                (render() runs)
```

Ένα widget ζητά επανασχεδίαση με την [`invalidate()`](../../reference/navkit/widget.md#widgetinvalidate)· η ανάθεση
τιμής σε ένα από τα αντιδραστικά χαρακτηριστικά του το κάνει για εσάς.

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

## Αποστολή συμβάντων

Η [`post_event()`](../../reference/navkit/app/focus.md#focuspost_event) βάζει ένα συμβάν στην ουρά σαν να το είχε
στείλει το τερματικό. Εντάσσεται στην τρέχουσα δέσμη. Από άλλο νήμα χρησιμοποιήστε αντί γι' αυτήν την
[`call_from_thread()`](../../reference/navkit/app/focus.md#focuscall_from_thread).

```python
app.post_event(KeyEvent("f10"))
app.call_from_thread(panel.reload)  # from a watcher thread: runs on the loop, then paints
```

## Οι χειριστές είναι `async def`

Κάθε μέθοδος `on_*` εκτελείται με await, άρα πρέπει να είναι `async def`· ένα απλό `def` απορρίπτεται όταν
δημιουργείται η κλάση.

```python
class Bad(Widget):
    def on_key(self, event):  # TypeError: Bad.on_key must be `async def`
        return True
```

Τα άγκιστρα του κύκλου ζωής που δεν μπορούν να εκτελεστούν με await εκεί όπου καλούνται δεν έχουν όνομα `on_`: οι
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) και
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) είναι απλές μέθοδοι.

## Ένας χειριστής ξεκινά τη δουλειά· δεν την περιμένει

Ο βρόχος σχεδιάζει μόνο αφού επιστρέψει ο χειριστής. Ένας χειριστής που περιμένει με await κάτι που θα έλυνε ένα
μεταγενέστερο πάτημα πλήκτρου -- την απάντηση ενός διαλόγου -- κρατά τον βρόχο: ο διάλογος δεν σχεδιάζεται ποτέ και
το πλήκτρο δεν φτάνει ποτέ. Ξεκινήστε μια τέτοια δουλειά με τη [`spawn()`](../../reference/navkit/widget.md#widgetspawn)
και επιστρέψτε.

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

Η `Dialog.execute()` εγείρει εξαίρεση αν εκτελεστεί με await μέσα σε χειριστή, αντί να κολλήσει. Μια εργασία που
ξεκίνησε με spawn κρατιέται από την εφαρμογή, ακυρώνεται όταν αυτή σταματά, και μια εξαίρεσή της αναφέρεται όπως
και ενός χειριστή.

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

## Χρονοδιακόπτες

Η [`call_every(seconds, callback)`](../../reference/navkit/application.md#applicationcall_every) εκτελεί με await μια
`async` συνάρτηση επανάκλησης (callback) κάθε *seconds* δευτερόλεπτα· η
[`call_later()`](../../reference/navkit/application.md#applicationcall_later) μία φορά. Και οι δύο επιστρέφουν ένα
[`Repeat`](../../reference/navkit/application.md#repeat) για `cancel()`. Κάθε χτύπος εκτελείται μέσα σε δέσμη όπως
ένα συμβάν, οπότε μετά από αυτόν εκτελούνται τα εφέ και σχεδιάζεται ένα καρέ.

Ξεκινήστε τον χρονοδιακόπτη ενός widget στη `mounted()` και ακυρώστε τον στην `unmounting()`:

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

## Τίποτα που μπορεί να περιμένει τον δίσκο δεν εκτελείται στον βρόχο

Ένας αργός δίσκος ή ένα νεκρό δικτυακό σημείο προσάρτησης δεν πρέπει να παγώνουν την οθόνη. Η ανάγνωση, η εγγραφή
και η απαρίθμηση καταλόγων πηγαίνουν σε νήμα· ο βρόχος παίρνει μόνο την απάντηση. Εξαίρεση είναι μεμονωμένες φθηνές
κλήσεις συστήματος σε μια διαδρομή που μόλις έδωσε ο χρήστης.

Για μια μικρή ανάγνωση ενός widget, χρησιμοποιήστε το
[`navml.background.Background`](../../reference/navml/background.md#background): η `run(widget, func, *args, done=...)`
καλεί τη `func(*args)` σε νήμα, μετά τη `done(outcome)` στον βρόχο, και ξυπνά την εφαρμογή ώστε να σχεδιαστεί η
αλλαγή. Χωρίς εφαρμογή σε λειτουργία απαντά αμέσως.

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

Το νήμα μπορεί να αγγίζει μόνο απλές τιμές, ποτέ ένα αντιδραστικό χαρακτηριστικό ή ένα widget: δώστε το αποτέλεσμα
στη `done`.

Για μια μακρά λειτουργία με πλαίσιο προόδου, το Navigator έχει τη
[`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress). Εκτελεί τη `func` σε νήμα
και ανοίγει το πλαίσιο μόνο αν η δουλειά διαρκέσει περισσότερο από μια στιγμή· το κουμπί *Άκυρο* του πλαισίου
σταματά το [`Job`](../../reference/navigator/lib/system/job.md#job), το οποίο ελέγχει ο κώδικας του νήματος.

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

Μέσα σε μια εργασία που ξεκίνησε με spawn, το `await asyncio.to_thread(func)` είναι η απλή μορφή όταν δεν χρειάζεται
πλαίσιο.

## Όταν κάτι αποτυγχάνει

Μια εξαίρεση από χειριστή, εφέ, χρονοδιακόπτη, εργασία που ξεκίνησε με spawn ή από τη `render()` ενός widget πηγαίνει
στην [`Application.fail()`](../../reference/navkit/application.md#applicationfail). Από προεπιλογή η εφαρμογή
σταματά και η [`run()`](../../reference/navkit/application.md#applicationrun) εγείρει το σφάλμα μόλις αποκατασταθεί το
τερματικό. Υπερκαλύψτε τη [`report_error()`](../../reference/navkit/application.md#applicationreport_error) για να το
εμφανίσετε και επιστρέψτε `True` για να συνεχίσει η εφαρμογή, όπως κάνει το Navigator με το πλαίσιο σφάλματός του.
