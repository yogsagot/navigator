<!-- source: f02053352a6d -->
# Δοκιμές

Τα τεστ του Navigator τρέχουν την πραγματική εφαρμογή χωρίς οθόνη (headless): ένα ψεύτικο τερματικό καταγράφει ό,τι
θα σχεδιαζόταν, και τα συμβάντα αποστέλλονται στον βρόχο αντί να πληκτρολογούνται. Όλα όσα αναφέρονται εδώ
βρίσκονται στο [`navigator.testing`](../../reference/navigator/testing.md), το οποίο επανεξάγει το
`tests/conftest.py` και εισάγουν απευθείας τα πρόσθετα.

## Εκτέλεση των τεστ

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

Η `pytest | tail` τερματίζει με κωδικό 0 όποιο κι αν είναι το αποτέλεσμα: διαβάστε τη γραμμή σύνοψης.

## Ένας Navigator χωρίς οθόνη

Φτιάξτε τον `Navigator` με ένα [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) και δώστε τον
στην [`run_app()`](../../reference/navigator/testing.md#run_app) μαζί με μια λίστα ενεργειών. Η `run_app` ξεκινά τον
βρόχο, εφαρμόζει τις ενέργειες με τη σειρά, μετά τερματίζει την εφαρμογή και επιστρέφει.

<!-- test -->
```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, Until, run_app

files = Path("listing").resolve()
files.mkdir()
for name in ("a.txt", "b.txt", "c.txt"):
    (files / name).write_text(name)

with Sandbox(Path("home").resolve()):        # settings, database, XDG dirs: all throwaway
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    seen = {}
    run_app(app, [
        Until(lambda a: a.manager.left.items),  # the directory is read
        KeyEvent("end"),
        KeyEvent("insert"),                     # tag it
        lambda a: seen.update(cursor=a.manager.left.selected.name, marked=a.manager.left.marked),
    ])

assert seen == {"cursor": "c.txt", "marked": frozenset({"c.txt"})}
assert not app.is_running and app.terminal.frames
```

Μέσα στη σουίτα του ίδιου του Navigator τα autouse fixture του `tests/conftest.py` κάνουν ήδη ό,τι κάνει το
`Sandbox` (μια κενή βάση δεδομένων `:memory:`, προεπιλεγμένες ρυθμίσεις, καταλόγους XDG κάτω από το `tmp_path`,
κανέναν συνδρομητή αγκίστρων), οπότε ένα τεστ εκεί απλώς φτιάχνει την εφαρμογή:

```python
from conftest import LISTED, FakeTerminal, run_app
from navkit.events import KeyEvent
from navigator.__main__ import Navigator


def test_ctrl_h_hides_dot_files(tmp_path):
    (tmp_path / ".hidden").write_text("x")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24))
    seen = []
    run_app(app, [KeyEvent("h", ctrl=True), LISTED,
                  lambda a: seen.extend(entry.name for entry in a.manager.left.items)])
    assert ".hidden" not in seen
```

## Ενέργειες

Κάθε ενέργεια είναι ένα από τα εξής:

| Ενέργεια | Τι κάνει η `run_app` |
|---|---|
| ένα `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | το αποστέλλει, και μετά περιμένει μέχρι να το χειριστεί και να σχεδιάσει |
| ένα callable που δέχεται την εφαρμογή | το καλεί στον βρόχο, και μετά περιμένει με τον ίδιο τρόπο |
| ένα [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | περιμένει μέχρι να ισχύσει το `predicate(app)`· αποτυγχάνει το τεστ μετά το χρονικό όριο |

Τα πλήκτρα ονομάζονται όπως στους πίνακες πλήκτρων: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`,
`KeyEvent("x", alt=True)`. Ένας πληκτρολογημένος χαρακτήρας χρειάζεται το κείμενό του: `KeyEvent("n", "n")`.

Τα συμβάντα που αποστέλλονται από ένα callable καταλήγουν σε μία δέσμη, και έτσι ελέγχεται το «ένα καρέ ανά δέσμη».
Μια εξαίρεση σε μια ενέργεια αποτυγχάνει το τεστ με αυτή την εξαίρεση. Η `run_app` επιστρέφει ό,τι δόθηκε στην
`app.exit(result)`.

## Αναμονή για δουλειά σε νήμα

Η `run_app` περιμένει τα συμβάντα που αποστάλθηκαν, όχι τη δουλειά που ένα συμβάν απλώς ξεκίνησε: μια ανάγνωση
αρχείου, μια αντιγραφή, έναν διάλογο που ξεκίνησε ένας χειριστής. Περιμένετε το αποτέλεσμα με `Until`, ποτέ με έναν
μαντεμένο αριθμό κενών βημάτων.

```python
from navigator.testing import IDLE, LISTED, Until

run_app(app, [
    KeyEvent("f7"),
    Until(lambda a: a.modal is not None),          # a box a handler spawned is up
    PasteEvent("reports"),
    KeyEvent("enter"),
    Until(lambda a: (place / "reports").is_dir()), # the result itself
    IDLE,                                          # every spawned task finished (a save, a copy)
    lambda a: a.manager.left.reload(),
    LISTED,                                        # no panel has a directory read in flight
    lambda a: seen.extend(e.name for e in a.manager.left.items),
])
```

- [`IDLE`](../../reference/navigator/testing.md#idle): κάθε εργασία που ξεκίνησε η `spawn` έχει τελειώσει. Όχι για
  διάλογο που έμεινε ανοιχτός, ο οποίος δεν τελειώνει ποτέ μόνος του.
- [`LISTED`](../../reference/navigator/testing.md#listed): η λίστα κάθε πλαισίου έχει φτάσει. Χρησιμοποιήστε το μετά
  τη μετακίνηση ενός πλαισίου, την αναταξινόμησή του ή το γέμισμά του με μια αναζήτηση.
- Η `app.modal` είναι ο διάλογος στην κορυφή, ή None.

## Οδηγώντας τον βρόχο μόνοι σας

Για μια μακρύτερη συνομιλία με την εφαρμογή, τρέξτε την `run_async()` στη δική σας coroutine και περιμένετε με τις
[`started()`](../../reference/navigator/testing.md#started),
[`wait_until()`](../../reference/navigator/testing.md#wait_until) και
[`handled()`](../../reference/navigator/testing.md#handled):

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.events import KeyEvent, PasteEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, started, wait_until

files = Path("made").resolve()
files.mkdir()


async def main() -> None:
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    task = asyncio.create_task(app.run_async())
    await started(app, app.manager.left)           # running, painted, the panel listed
    try:
        app.post_event(KeyEvent("f7"))             # Make directory
        await wait_until(lambda: app.modal is not None)
        app.post_event(PasteEvent("reports"))
        app.post_event(KeyEvent("enter"))
        await wait_until(lambda: "reports" in [entry.name for entry in app.manager.left.items])
    finally:
        app.exit()
        await task


with Sandbox(Path("home").resolve()):
    asyncio.run(main())

assert (files / "reports").is_dir()
```

Η `handled(app)` περιμένει μέχρι να έχει γίνει ο χειρισμός και η σχεδίαση κάθε συμβάντος που αποστάλθηκε: αυτό
περιμένετε όταν ένα πλήκτρο δεν πρέπει να αλλάξει τίποτα ορατό.

## Τεστ ενός widget ή ενός μοντέλου απευθείας

Χωρίς βρόχο σε λειτουργία, τίποτα δεν αδειάζει την ουρά των αντιδραστικών εφέ. Ένα τεστ που αλλάζει απευθείας το
μοντέλο ενός widget καλεί την [`settle()`](../../reference/navigator/testing.md#settle) ανάμεσα στην ενέργεια και
στον έλεγχο, όπως θα έκανε ο βρόχος ανάμεσα στις δέσμες:

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Counter:
    value = reactive(0)


counter = Counter()
seen = []
effect(counter, lambda c: seen.append(c.value))   # runs once now

counter.value = 1
assert seen == [0]                                 # queued, not run yet
settle()
assert seen == [0, 1]
```

Τα εφέ ενός widget ξεκινούν στη `mounted()`, οπότε πρέπει πρώτα να βρίσκεται σε ζωντανό δέντρο: κάντε το ρίζα μιας
`Application` σε ψεύτικο τερματικό.

<!-- test -->
```python
from pathlib import Path

from navkit.application import Application
from navigator.lib.appearance.scheme import default_scheme
from navigator.testing import FakeTerminal, Sandbox, settle
from navigator.widgets.manager.panel.panel import Panel

files = Path("panel").resolve()
(files / "sub").mkdir(parents=True)
(files / "a.txt").write_text("a")

with Sandbox(Path("home").resolve()):
    panel = Panel(files, width=40, height=12)
    panel.stylesheet = default_scheme()
    Application(panel, terminal=FakeTerminal(40, 12))   # mounted: its effects run
    settle()
    assert [entry.name for entry in panel.items] == ["..", "sub", "a.txt"]

    panel.cursor = 99
    settle()                                            # the panel clamps it in an effect
    assert panel.selected.name == "a.txt"
```

Τα τεστ που περνούν από τη `run_app` δεν χρειάζονται ποτέ την `settle()`. Για να καλέσετε απευθείας έναν ασύγχρονο
χειριστή, η `awaited(coro)` τον τρέχει ως την ολοκλήρωση.

## Καρέ ή αποδόσεις

Το `FakeTerminal.frames` παίρνει μία καταχώριση ανά εκκένωση (flush) που έγραψε κάτι· το `FakeTerminal.painted` είναι
όλες τους ενωμένες. Ο μετρητής αποδόσεων (render) ενός widget είναι ο αριθμός των περασμάτων σχεδίασης. Ένα πέρασμα
που δεν αλλάζει κανένα κελί δεν γράφει τίποτα, οπότε οι δύο διαφέρουν: ελέγξτε αυτό που εννοείτε.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Pad(Widget):
    renders = 0

    async def on_key(self, event) -> bool:
        self.invalidate()                 # asks for a repaint that paints the same cells
        return True

    def render(self, surface) -> None:
        self.renders += 1
        surface.fill(0, 0, self.width, self.height, "#", self.style)


def burst(app) -> None:
    for key in "abc":                     # three events, one batch
        app.post_event(KeyEvent(key, key))


terminal = FakeTerminal(20, 5)
pad = Pad()
run_app(Application(pad, terminal=terminal), [KeyEvent("x", "x"), burst])

assert pad.renders == 3                   # the first paint, after "x", after the batch
assert len(terminal.frames) == 1          # only the first changed anything
assert "#" in terminal.painted
```

Το `FakeTerminal` καταγράφει επίσης ό,τι ζητά μια εφαρμογή από ένα τερματικό: `bells`, `clipboard`,
`notifications`, `title`.

## Η βάση δεδομένων στα τεστ

Κάθε τεστ παίρνει μια κενή βάση δεδομένων `:memory:` (το fixture `_fresh_database`· το `Sandbox` κάνει το ίδιο).
Τα μοντέλα χρησιμοποιούνται όπως στην εφαρμογή, μέσω της κλάσης τους:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

Τίποτα από όσα γράφει ένα τεστ δεν φτάνει στο `~/.local/state/navigator/navigator.db`· μόνο η `main()` ανοίγει
αρχείο.

## Ξεσκεπάζοντας συνθήκες ανταγωνισμού

Δύο μεταβλητές περιβάλλοντος κάνουν τον χρονισμό των νημάτων εχθρικό, ώστε ένα τεστ που βασίζεται στην τύχη να
αποτυγχάνει κάθε φορά αντί για μία στις εκατό εκτελέσεις:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- Η `NAVIGATOR_SLOW_THREADS=SECONDS` καθυστερεί ό,τι στέλνεται σε δεξαμενή νημάτων (`asyncio.to_thread`,
  `Background`) και κάθε νήμα του navkit, του navml ή του Navigator. Τρέξτε την αφού γράψετε ένα τεστ που ανοίγει,
  διαβάζει, αποθηκεύει ή παραθέτει οτιδήποτε.
- Η `NAVIGATOR_SLOW_SCANS=1` προσθέτει τις σαρώσεις καταλόγων των πλαισίων. Ένα τεστ που αποτυγχάνει μόνο με αυτήν
  χρειάζεται ένα `LISTED`.

## Σε πραγματικό τερματικό

Ό,τι δεν μπορεί να δείξει ένα ψεύτικο τερματικό (η ακατέργαστη λειτουργία, οι κωδικοί διαφυγής που πραγματικά
στέλνονται, το `SIGWINCH`) ελέγχεται τρέχοντας το `python -m navigator` σε ένα pty. Το
`tests/test_pty_end_to_end.py` το κάνει αυτό και παραλείπεται εκτός αν ζητηθεί:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

Το μοτίβο: fork σε ένα pty, ορισμός του μεγέθους του, εγγραφή των bytes των πλήκτρων, ανάγνωση όσων επιστρέφουν και
τροφοδότησή τους στο `pyte`.

```python
import fcntl
import os
import pty
import struct
import sys
import termios

pid, fd = pty.fork()
if pid == 0:                                       # the child: the pty is its tty
    os.execvp(sys.executable, [sys.executable, "-m", "navigator", "--database", "/tmp/t.db",
                               "--config", "/tmp/t.ini", "--on-error", "crash"])
fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", 30, 100, 0, 0))  # rows, columns
os.write(fd, b"\x1bx")                             # Alt+X
output = os.read(fd, 65536)                        # what it painted
```

Δώστε στη θυγατρική διεργασία δικά της `--database` και `--config`, και ένα περιβάλλον του οποίου τα `HOME` και
`XDG_*` δείχνουν μέσα σε έναν προσωρινό κατάλογο, ώστε να μην αγγίζει τίποτα δικό σας.
