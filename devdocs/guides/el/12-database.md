<!-- source: 2fab8761269f -->
# Η βάση δεδομένων

Ό,τι θυμάται μια εφαρμογή και δεν είναι ρύθμιση -- ιστορικά, σελιδοδείκτες, θέσεις παραθύρων -- βρίσκεται σε ένα
αρχείο SQLite. Ένας πίνακας δηλώνεται ως *έγγραφο μοντέλου* σε `.nml`· η παραγόμενη κλάση είναι ολόκληρο το API.
Όλα βρίσκονται στο [`navkit.database`](../../reference/navkit/database.md).

## Δήλωση ενός μοντέλου

Ένα μοντέλο είναι ένας κατάλογος συστατικού του οποίου η ρίζα `.nml` επεκτείνει το
[`Model`](../../reference/navkit/database.md#model):

```nml
from navkit.database import Model
from datetime import datetime

#: A directory the user bookmarked.
Bookmark(Model):
    table: "bookmarks"              # default: the class name in snake_case
    #: Where it points.
    field path: str                 # no default: the type's empty value ("", 0, 0.0, False, b"")
    #: Shown in the menu.
    field label: str = ""
    field pinned: bool = False
    field added: datetime | None    # datetime and Path have no empty value: nullable, or give a default
    unique by_path: path
    index by_label: label, pinned
```

- Τύποι πεδίων: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. Το `| None` κάνει ένα πεδίο να δέχεται
  τιμή NULL.
- Κάθε γραμμή έχει έναν ακέραιο `id`· κανένα πεδίο δεν μπορεί να λέγεται έτσι.
- Τα `unique NAME: columns` και `index NAME: columns` δημιουργούν ευρετήρια.
- Το `dropped: "old_column"` είναι ο μόνος τρόπος να αφαιρεθεί μια στήλη.
- Ένα έγγραφο μοντέλου περιέχει μόνο αυτές τις γραμμές: όχι παιδιά, χειριστές, `style:` ή `keys:`.

Βάλτε το σε έναν κατάλογο συστατικού ενός καταχωρημένου πακέτου (`navigator/models/bookmark/bookmark.nml`) και
κάντε build:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Το build γράφει το `bookmark_nml.py` με την κλάση, τα πεδία της και τις εντολές `CREATE TABLE`. Οι μέθοδοι μπαίνουν
στο μισό γραμμένο με το χέρι, το `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Ερωτήματα

Οι γραμμές χρησιμοποιούνται μέσω της κλάσης. Δεν υπάρχει session ή σύνδεση που να πρέπει να μεταβιβάζεται.

```python
Bookmark.create(path="/srv", label="Server")      # inserts; .id filled in
Bookmark.get(path="/srv")                          # one row or None
Bookmark.where(pinned=True).order("label").all()   # a list of rows
Bookmark.where(label__like="S%").values("path")    # one column
Bookmark.where(added=None).count()                 # None compares with IS
Bookmark.upsert(path="/srv", label="Srv")          # insert, or update the row a unique index finds
Bookmark.where(pinned=False).update(label="")      # returns how many rows
Bookmark.delete_where(path="/tmp")

row = Bookmark.get(path="/srv")
row.label = "Servers"
row.save()
row.delete()
```

Ένα [`Query`](../../reference/navkit/database.md#query) είναι αμετάβλητο και εκτελείται όταν διατρέχεται ή όταν του
ζητηθούν αποτελέσματα: `where()`, `order("-field")` (ένα αρχικό `-` σημαίνει φθίνουσα σειρά), `limit()`, `offset()`,
και μετά `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` ή `delete()`. Οι συνθήκες είναι
`field=value` ή `field__op=value` με `eq ne lt le gt ge like in`. Τα ονόματα ελέγχονται απέναντι στο μοντέλο και
κάθε τιμή είναι παράμετρος.

<!-- test -->
```python
import sys
from pathlib import Path

from navkit.database import DATABASE
from navml.build import build

package = Path("notes_demo")
(package / "note").mkdir(parents=True)
(package / "__init__.py").write_text("import navml\nnavml.register(__name__)\n")
(package / "note" / "note.nml").write_text('''\
from navkit.database import Model

#: One note.
Note(Model):
    table: "notes"
    #: What it says.
    field title: str
    #: Whether it is done.
    field done: bool = False
    unique by_title: title
''')
build([package])  # writes note/note_nml.py and note/note.pyi
sys.path.insert(0, ".")
from notes_demo.note.note import Note

DATABASE.open("notes.db")
Note.create(title="milk")
Note.create(title="bread", done=True)
Note.upsert(title="milk", done=True)
assert Note.where(done=True).order("title").values("title") == ["bread", "milk"]
assert Note.count() == 2
DATABASE.open()  # back to an in-memory database
```

## Συναλλαγές και ακατέργαστη SQL

Κάθε εντολή κάνει commit μόνη της. Η
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) ομαδοποιεί πολλές: όλες ή καμία,
και μια εμφωλευμένη γίνεται savepoint.
Η [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) είναι η διέξοδος για ό,τι δεν
μπορεί να εκφράσει ένα ερώτημα.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Οι εγγραφές είναι μικρές και εκτελούνται στον βρόχο. Η μαζική δουλειά πηγαίνει σε νήμα όπως κάθε άλλη εργασία δίσκου
([Ο βρόχος συμβάντων](02-event-loop.md))· η σύνδεση μοιράζεται ανάμεσα στα νήματα, και η `transaction()` κρατά ένα
κλείδωμα.

## Άνοιγμα του αρχείου

Το [`DATABASE`](../../reference/navkit/database.md#database-1) είναι το μοναδικό στιγμιότυπο.
Η [`open(path)`](../../reference/navkit/database.md#databaseopen) συνδέεται, δημιουργώντας το αρχείο· χωρίς όρισμα
ανοίγει το `:memory:`. Τίποτα δεν το ανοίγει εκτός από τη `main()` του προγράμματος: ο Navigator χρησιμοποιεί το
`$XDG_STATE_HOME/navigator/navigator.db` (αλλιώς το `~/.local/state/navigator/navigator.db`), και το
`nav --database PATH` άλλο αρχείο για μία συνεδρία. Ένα μοντέλο που χρησιμοποιείται πριν από οποιοδήποτε `open()`
παίρνει βάση δεδομένων στη μνήμη.

## Αλλαγή ενός μοντέλου: μετάβαση

Το build αποθηκεύει ένα αποτύπωμα (fingerprint) του πίνακα κάθε μοντέλου. Την πρώτη φορά που ένα μοντέλο
χρησιμοποιείται σε μια διεργασία, το αποτύπωμά του συγκρίνεται με εκείνο που είναι καταγεγραμμένο στο αρχείο· μόνο
όταν διαφέρουν εξετάζεται ο πραγματικός πίνακας και ενημερώνεται:

- ένας πίνακας που λείπει δημιουργείται, ένα νέο πεδίο γίνεται `ADD COLUMN`,
- τα ευρετήρια διαγράφονται και δημιουργούνται ξανά,
- ένας αλλαγμένος τύπος στήλης, ή μια στήλη `dropped:`, ξαναχτίζει τον πίνακα, αντιγράφοντας τις γραμμές,
- **μια στήλη που το μοντέλο δεν αναφέρει πια διατηρείται**, ώστε ένα παλαιότερο πρόγραμμα να μπορεί ακόμη να
  χρησιμοποιεί ένα νεότερο αρχείο.

Κάθε πεδίο έχει προεπιλογή, και αυτό επιτρέπει στις γραμμές που έγραψε ένα παλαιότερο μοντέλο να παραμένουν έγκυρες.
Για να αλλάξετε λοιπόν έναν πίνακα, επεξεργαστείτε το `.nml` και κάντε ξανά build: το `navml build --check` αναφέρει
ένα μοντέλο του οποίου το παραγόμενο μισό είναι παρωχημένο.

<!-- test -->
```python
from navkit.database import DATABASE, Field, Model, ddl_for, fingerprint


def model(*fields):
    """A model class the way the build writes one."""
    ddl = ddl_for("tasks", fields)
    return type("Task", (Model,), {"__table__": "tasks", "__fields__": fields,
                                   "__ddl__": ddl, "__schema__": fingerprint(ddl)})


DATABASE.open("tasks.db")
Old = model(Field("title", str, ""))
Old.create(title="write docs")

DATABASE.open("tasks.db")  # a later start, with a newer model
New = model(Field("title", str, ""), Field("priority", int, 0))
task = New.get(title="write docs")
assert task.priority == 0  # the column was added, with its default
DATABASE.open()
```

## Σε τεστ

Η σουίτα του Navigator ανοίγει μια καινούργια βάση `:memory:` γύρω από κάθε τεστ, ώστε τίποτα να μη φτάνει στον
δίσκο και κανένα τεστ να μη βλέπει τις γραμμές άλλου. Ένα τεστ που χρειάζεται αρχείο ανοίγει ένα κάτω από το
`tmp_path`· το ξανάνοιγμα της ίδιας διαδρομής αντιστοιχεί σε επανεκκίνηση. Τα τεστ ενός πρόσθετου παίρνουν το ίδιο
από το `navigator.testing.Sandbox` ([Δοκιμές](16-testing.md)).
