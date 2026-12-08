<!-- source: c908dedc028d -->
# Μέσα στον Navigator

Ο διαχειριστής αρχείων είναι μια εφαρμογή navkit της οποίας το ριζικό widget είναι ένα συστατικό navml. Αυτή η
σελίδα δείχνει πού βρίσκεται το καθετί και περνά από τις αλλαγές που γίνονται συχνότερα: μια εντολή, μια ρύθμιση,
μια λειτουργία αρχείων.

## Πού βρίσκεται το καθετί

| Διαδρομή | Τι |
|---|---|
| `navigator/__main__.py` | η `main()`, η γραμμή εντολών και ο [`Navigator`](../../reference/navigator/__main__.md#navigator), η εφαρμογή |
| `navigator/widgets/shell/shell/` | το [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), το ριζικό widget: κονσόλα, επιφάνεια εργασίας, γραμμή μενού, γραμμή εντολών, γραμμή πλήκτρων |
| `navigator/widgets/manager/manager/` | ο [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), το παράθυρο με τα δύο πλαίσια, χωρισμένο σε mixin ανά λειτουργία |
| `navigator/widgets/manager/panel/` | το [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), μία λίστα αρχείων |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | οι εντολές, ομαδοποιημένες μαζί με τα widget που τις χειρίζονται |
| `navigator/settings.py` | το [`SETTINGS`](../../reference/navigator/settings.md), κάθε ενότητα του `navigator.ini` |
| `navigator/lib/` | τα μοντέλα: μονάδες, λειτουργίες αρχείων, προβολέας, επεξεργαστής, διαμόρφωση |
| `navigator/models/` | οι πίνακες της βάσης δεδομένων, ένα έγγραφο μοντέλου ο καθένας |

**Μην εισάγετε ποτέ ένα widget από το `navigator.__main__`.** Αυτό το άρθρωμα είναι ήδη φορτωμένο ως `__main__`, και
η εισαγωγή του με το όνομά του χτίζει ένα δεύτερο αντίγραφο κάθε κλάσης. Εισάγετε κάθε widget από το δικό του
άρθρωμα:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Εκκίνηση

Η `main()` κάνει ό,τι αγγίζει τον δίσκο, με αυτή τη σειρά, και μετά χτίζει την εφαρμογή και την τρέχει:

```python
load_settings(args.config)              # navigator.ini, written with defaults when missing
errorlog.open_log(...)                  # errors.log beside the database
seed_associations()                     # extensions.ini, viewers.ini, menu.ini...
load_keybindings()                      # keybindings.ini over the code's key tables
open_database(args.database)            # navigator.db
language.install(...)                   # the catalogues
plugins = load_plugins(...)             # found and registered, not started yet
app = Navigator(left, right, scheme, terminal=terminal)
app.plugins = plugins
app.run()
```

Ο `Navigator.__init__` δεν αγγίζει τον δίσκο, γι' αυτό ένα τεστ μπορεί να φτιάξει έναν απευθείας. Φτιάχνει το
`Shell`, που φτιάχνει τη γραμμή μενού, την επιφάνεια εργασίας και τον πρώτο `Manager`. Η
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) στη συνέχεια επαναφέρει μια
αποθηκευμένη επιφάνεια εργασίας, ξεκινά τους χρονομετρητές και ξεκινά τελευταία τα πρόσθετα, χωρίς να τα περιμένει.

Από την εφαρμογή, τα κύρια αντικείμενα απέχουν ένα χαρακτηριστικό:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Πλαίσια

Ένα πλαίσιο δείχνει έναν κατάλογο. Η θέση του είναι η
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), ένα `Location`, που
λειτουργεί για οποιαδήποτε μονάδα· η `Panel.path` είναι το ίδιο ως τοπικό `Path` και εγείρει εξαίρεση σε κάθε άλλη
μονάδα.

```python
panel = app.manager.active_panel
panel.location             # Location: where the listing is
panel.items                # list of DirEntry, ".." first
panel.selected             # the DirEntry under the cursor
panel.marked               # frozenset of tagged names
panel.marked_entries       # the tagged DirEntry objects
app.manager.selection(panel)   # tagged entries, else the one at the cursor

panel.path = some_directory    # go there (a navigation, not a binding)
panel.reload()                 # read the directory again, keeping the cursor
```

Η λίστα διαβάζεται σε νήμα. Κώδικας που μετακινεί ένα πλαίσιο και μετά διαβάζει τα `items` πρέπει να περιμένει την
ανάγνωση (στα τεστ, [`LISTED`](16-testing.md#αναμονή-για-δουλειά-σε-νήμα)).

## Εντολές

Μια εντολή είναι μια μικρή κλάση, υποκλάση του `Event`, με το όνομα της εντολής `cm*` του DN όπου υπήρχε. Δεν
περιέχει κώδικα· ο χειριστής είναι μια μέθοδος `on_*` με το όνομά της σε snake case, στο widget που της απαντά.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):           # handled by on_make_directory
    title = "MkDir"                     # its caption on the key bar


@dataclass(frozen=True, slots=True)
class Delete(Command):                  # fields make variants: Delete(by_key=True)
    title = "Del"
    by_key: bool = False
```

Ένα πλήκτρο, ένα στοιχείο μενού, η γραμμή πλήκτρων και η παλέτα εντολών εκπέμπουν όλα την εντολή από το widget που
έχει την εστίαση· την εκτελεί το πλησιέστερο widget με χειριστή. Μια εντολή που δεν τη χειρίζεται κανείς εμφανίζεται
γκριζαρισμένη. Δείτε τον μηχανισμό στο [Συμβάντα, εντολές και πλήκτρα](05-events-commands-keys.md).

## Προσθήκη μιας εντολής, από την αρχή ως το τέλος

Το παράδειγμα προσθέτει στον διαχειριστή αρχείων το *Πλαίσιο > Μέγεθος επιλογής* στο Alt+Z.

**1. Η εντολή**, στο `navigator/widgets/manager/commands.py` (και στο `__all__` του):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Ο χειριστής.** Μια μέθοδος mixin ξεκινά τη δουλειά και επιστρέφει αμέσως· ένας χειριστής δεν περιμένει ποτέ
(await) έναν διάλογο.

```python
from navkit.i18n import tr, tr_n
from navml.widgets.dialog.dialog import Dialog


class Totals(_Base):                    # a Manager mixin, beside manager.py
    async def on_show_selection_size(self, event: ShowSelectionSize) -> bool:
        self.spawn(self.show_selection_size(self.active_panel))
        return True

    async def show_selection_size(self, panel) -> None:
        entries = self.selection(panel)
        size = sum(entry.size for entry in entries if not entry.is_dir)
        text = tr_n("{n} file, {size} bytes", "{n} files, {size} bytes", len(entries), size=size)
        await Dialog(title=tr("Selection"), prompt=text, buttons="ok").execute(self.application)
```

Μια εντολή μίας γραμμής μπορεί να μπει αντί γι' αυτό στην ενότητα `commands:` της σήμανσης, όπως οι περισσότερες
του `manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Πότε μπορεί να εκτελεστεί.** Η `refusal()` επιστρέφει τον λόγο για τον οποίο όχι, ή `""`· ένα στοιχείο μενού
εμφανίζει τον λόγο ως συμβουλή οθόνης (tooltip).

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Το πλήκτρο και το στοιχείο μενού**, στο `manager.nml`: μια γραμμή στο `keys:` και ένα στοιχείο στο μενού
Πλαίσιο.

```nml
from navigator.widgets.manager.commands import ShowSelectionSize
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

Manager(Window):
    keys:
        alt+z: ShowSelectionSize

    SubMenu: text='~P~anel', after='Utilities'
        id: panel_menu
        MenuItem: text='Selection si~z~e', command=ShowSelectionSize
            tooltip: "How many bytes the tagged files hold"
```

Το στοιχείο εμφανίζει το πλήκτρο που αντιστοιχίζει ο πίνακας· το `key='Alt-Z'` είναι μόνο για εντολή που δεν
αντιστοιχίζει κανένας πίνακας. Μια εντολή για ολόκληρη την εφαρμογή μπαίνει αντί γι' αυτό στο `Navigator.keys` και
στο `main_menu.nml`.

**5. Παραγωγή ξανά και έλεγχος:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Η γραμμή της εντολής στο `keybindings.ini` είναι το όνομα της κλάσης της σε snake case, οπότε η μετονομασία της
κλάσης μετονομάζει και την αντιστοίχιση του χρήστη.

## Ρυθμίσεις

Κάθε ρύθμιση είναι ένα πεδίο μιας [`Section`](../../reference/navigator/settings.md#section) στο κοινό `SETTINGS`.
Μια τιμή είναι αντιδραστική: κώδικας που τη διαβάζει σε ένα εφέ ή μια σύνδεση ακολουθεί την αλλαγή της.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Στη σήμανση, συνδέεστε σε αυτήν: `visible: SETTINGS.editor.show_options`.

**Η προσθήκη μιας ρύθμισης** σημαίνει ένα [`Setting`](../../reference/navigator/settings.md#setting) στην ενότητα,
μαζί με τον κώδικα που το διαβάζει. Ο τύπος της προεπιλογής καθορίζει πώς αναλύεται το κείμενο του αρχείου· το
`doc` είναι το σχόλιο στο αρχείο και η συμβουλή οθόνης στη σελίδα ρύθμισης.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Ένα πλαίσιο ελέγχου χρειάζεται τότε το όνομά του στο τέλος της πλειάδας (tuple) της ομάδας της σελίδας
(`BEHAVIOR`, `DISPLAY`) και μια λεζάντα στο τέλος των `items` αυτών των `CheckBoxes` στο `.nml` της σελίδας
ρύθμισης. Μια νέα ενότητα προστίθεται επίσης στο `SECTIONS` και δηλώνεται με σημείωση τύπου στις `Settings`.

Αλλαγή και αποθήκευση, όπως κάνει το OK ενός διαλόγου ρύθμισης:

<!-- test -->
```python
from pathlib import Path

from navkit.reactive import effect
from navigator.settings import SETTINGS
from navigator.testing import settle


class Watcher:
    """The effect's owner: it lives as long as this object does."""


fm = SETTINGS.file_manager
seen = []
owner = Watcher()
follow = effect(owner, lambda _: seen.append(fm.beep_after_copy))

fm.beep_after_copy = True
settle()                                   # effects run between batches
assert seen == [False, True]

saved = SETTINGS.save(Path("navigator.ini").resolve(), section="file_manager")
assert "beep_after_copy = yes" in saved.read_text()

follow.dispose()
SETTINGS.reset()
```

Η `save(section=...)` ξαναδιαβάζει το αρχείο και αντικαθιστά μόνο εκείνη την ενότητα, έτσι οι επεξεργασίες με το
χέρι αλλού διατηρούνται. Από ένα παράθυρο που αποθηκεύει συχνά, χρησιμοποιήστε την
`navigator.settings.save_or_say(section, app)`, που αναφέρει μια αποτυχία μία φορά.

## Μονάδες και `Location`

Τα αρχεία μπορεί να βρίσκονται στον δίσκο, σε έναν διακομιστή, σε μια αρχειοθήκη ή στη μνήμη. Ένα
[`Location`](../../reference/navigator/lib/drives/location.md#location) λέει πού· η
[μονάδα](../../reference/navigator/lib/drives/base.md#drive) που βρίσκει γι' αυτό η `drive_of()` διαβάζει και
γράφει εκεί. Κώδικας που προορίζεται να λειτουργεί σε οποιαδήποτε μονάδα δέχεται ένα `Location` και δεν καλεί ποτέ
πάνω του `open()` ή `os.*`.

<!-- test -->
```python
from pathlib import Path

from navigator.lib.drives import Location, RemoteLocation, drive_of, mount, unmount
from navigator.lib.drives.memory import MemoryDrive

drive = mount(MemoryDrive("demo"))         # the in-memory drive the tests use
try:
    readme = drive.make("/docs/readme.txt", "hello")
    assert str(readme) == "mem://demo/docs/readme.txt"
    assert Location.parse(str(readme)) == readme
    assert not readme.is_local

    folder = readme.parent
    assert drive_of(folder).names(folder) == ["readme.txt"]
    with drive_of(readme).open_read(readme) as file:
        assert file.read() == b"hello"

    try:
        readme.local                      # a local Path only on the disk
    except RemoteLocation:
        pass

    here = Location.of(Path("/tmp"))
    assert here.is_local and here.local == Path("/tmp")
finally:
    unmount(drive.site)
```

Μια μονάδα δηλώνει τι μπορεί να κάνει· ρωτήστε πριν προσφέρετε μια εντολή:

```python
from navigator.lib.drives import DriveGone


def why_not_writable(panel) -> str:
    try:
        if not panel.drive.can("write"):
            return tr("The drive is read-only")
    except DriveGone:
        return tr("The connection is closed")
    return ""
```

## Εκτέλεση μιας λειτουργίας αρχείων

Δύο κανόνες ισχύουν για οτιδήποτε αλλάζει αρχεία:

- **Εκτός βρόχου.** Η δουλειά τρέχει σε νήμα μέσω της
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), που εμφανίζει πλαίσιο
  προόδου μόνο αν αργεί. Το νήμα και ο βρόχος μοιράζονται ένα
  [`Job`](../../reference/navigator/lib/system/job.md#job): απλά πεδία και μια σημαία διακοπής, ποτέ widget ή
  αντιδραστική κατάσταση.
- **Μέσω των αγκίστρων `file.*`.** Ρωτήστε το `before` (ένα πρόσθετο μπορεί να αρνηθεί) και ενημερώστε το `after`,
  αλλιώς ένα πρόσθετο-φύλακας παρακάμπτεται. Τα άγκιστρα δηλώνονται στο `navigator/lib/plugins/hooks.py`.

Μια μέθοδος του Manager που ξεκινά από έναν χειριστή και περικόπτει τα επιλεγμένα αρχεία:

```python
import os

from navkit.hooks import HOOKS
from navkit.i18n import tr
from navigator.lib.plugins.hooks import ask_writes, told_writes
from navigator.lib.system.job import Job
from navigator.lib.system.progress import run_with_progress
from navigator.widgets.editor.loading import progress_box


async def truncate_files(self, panel) -> None:
    paths = [panel.entry_location(entry).local for entry in self.selection(panel)]
    refused = await ask_writes([(path, True) for path in paths], "truncate")
    if refused:
        self.application.root.toast(refused, title=tr("Truncate"))
        return

    job = Job()
    job.position, job.total, job.cancellable = 0, len(paths), True

    def work() -> list:                    # on a thread: no widgets here
        done = []
        for path in paths:
            if job.stopped:
                break
            os.truncate(path, 0)
            done.append(path)
            job.position += 1
        return done

    done = await run_with_progress(self.application, work, job, lambda: progress_box(job, tr("Truncating")))
    told_writes(done, "truncate")
    panel.reload()
```

Μια λειτουργία με δικό της άγκιστρο (αντιγραφή, διαγραφή, mkdir, μετονομασία...) χρησιμοποιεί απευθείας τα
`HOOKS.before(name, **payload)` και `HOOKS.fire(name, **payload)`, όπως κάνει το F7:

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.hooks import HOOKS
from navigator.lib.drives import Location
from navigator.widgets.file_ops.make_directory import make_directory_in

base = Path(".").resolve()
told = []


def no_tmp(call):
    if call["name"].startswith("tmp"):
        call.veto("No tmp directories here")


guard = HOOKS.on("file.mkdir", no_tmp, phase="before")
watch = HOOKS.on("file.mkdir", lambda call: told.append(call["made"]))
try:
    assert asyncio.run(make_directory_in(None, base, "tmp1")) is None    # refused
    made = asyncio.run(make_directory_in(None, base, "docs/2026"))
finally:
    guard.cancel()
    watch.cancel()

assert not (base / "tmp1").exists()
assert made.made == [Location.of(base / "docs"), Location.of(base / "docs" / "2026")]
assert told == [made.made]
```

Ένας εργάτης (worker) που πρέπει να ρωτήσει από το νήμα του χρησιμοποιεί την
`navigator.lib.plugins.hooks.asker(job, origin)`, που θέτει την ερώτηση στον βρόχο μέσω της εργασίας. Οι
μακροχρόνιες εργασίες αντιγραφής και διαγραφής είναι τα πληρέστερα παραδείγματα:
`navigator/lib/file_ops/filecopy.py` και `fileerase.py`.

## Μοντέλα και η βάση δεδομένων

Οι πίνακες του Navigator είναι έγγραφα μοντέλων κάτω από το `navigator/models/`, ένας κατάλογος ο καθένας, χτισμένα
όπως κάθε συστατικό:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Χρησιμοποιήστε τα μέσω της κλάσης· η βάση δεδομένων ανοίγει στη `main()`, και κάθε τεστ παίρνει μια κενή `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Τα ερωτήματα είναι γρήγορα αλλά εξακολουθούν να είναι πρόσβαση στον δίσκο: από έναν χειριστή, κρατήστε τα λίγα, και
κάντε τη μαζική δουλειά σε νήμα. Ο οδηγός [Η βάση δεδομένων](12-database.md) καλύπτει μοντέλα, ερωτήματα και μετάβαση.
