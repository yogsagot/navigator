<!-- source: 2fab8761269f -->
# Baza de date

Ce reține o aplicație și nu este o setare -- istoricuri, marcaje, poziții de ferestre -- se află într-un singur
fișier SQLite. Un tabel se declară ca *document de model* în `.nml`; clasa generată este întregul API.
Totul se găsește în [`navkit.database`](../../reference/navkit/database.md).

## Declararea unui model

Un model este un director de componentă a cărui rădăcină `.nml` extinde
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

- Tipuri de câmpuri: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` face un câmp nullable
  (poate fi NULL).
- Fiecare rând are un `id` întreg; niciun câmp nu poate purta acest nume.
- `unique NAME: columns` și `index NAME: columns` creează indexuri.
- `dropped: "old_column"` este singura cale de a elimina o coloană.
- Un document de model conține doar aceste linii: fără copii, handleri, `style:` sau `keys:`.

Puneți-l într-un director de componentă al unui pachet înregistrat (`navigator/models/bookmark/bookmark.nml`) și
construiți:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Construirea scrie `bookmark_nml.py` cu clasa, câmpurile ei și instrucțiunile `CREATE TABLE`. Metodele merg în
jumătatea scrisă manual, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Interogări

Rândurile se folosesc prin clasă. Nu există nicio sesiune sau conexiune de transmis de colo-colo.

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

Un [`Query`](../../reference/navkit/database.md#query) este imutabil și rulează când este parcurs sau când i se cer
rezultatele: `where()`, `order("-field")` (un `-` în față înseamnă descrescător), `limit()`, `offset()`, apoi `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` sau `delete()`. Condițiile sunt `field=value` sau
`field__op=value` cu `eq ne lt le gt ge like in`. Numele sunt verificate față de model, iar fiecare valoare este un
parametru.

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

## Tranzacții și SQL direct

Fiecare instrucțiune se confirmă (commit) singură.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) grupează mai multe: totul sau
nimic, iar una imbricată devine un savepoint.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) este calea de ieșire pentru ce
nu poate exprima o interogare.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Scrierile sunt mici și rulează pe buclă. Munca în volum mare merge pe un fir, ca orice altă lucrare cu discul
([Bucla de evenimente](02-event-loop.md)); conexiunea este partajată între fire, iar `transaction()` ține un lacăt.

## Deschiderea fișierului

[`DATABASE`](../../reference/navkit/database.md#database-1) este singura instanță.
[`open(path)`](../../reference/navkit/database.md#databaseopen) se conectează, creând fișierul; fără argument deschide
`:memory:`. Nimic în afară de `main()`-ul programului nu o deschide: Navigator folosește
`$XDG_STATE_HOME/navigator/navigator.db` (altfel `~/.local/state/navigator/navigator.db`), iar
`nav --database PATH` alt fișier pentru o sesiune. Un model folosit înainte de orice `open()` primește o bază de date
în memorie.

## Modificarea unui model: migrare

Construirea stochează o amprentă a tabelului fiecărui model. Prima dată când un model este folosit într-un proces,
amprenta lui este comparată cu cea înregistrată în fișier; doar când diferă este examinat tabelul existent și adus la
zi:

- un tabel lipsă este creat, un câmp nou devine `ADD COLUMN`,
- indexurile sunt eliminate și recreate,
- un tip de coloană schimbat, sau o coloană `dropped:`, reconstruiește tabelul, copiind rândurile,
- **o coloană pe care modelul nu o mai menționează este păstrată**, astfel încât un program mai vechi să poată folosi
  în continuare un fișier mai nou.

Fiecare câmp are o valoare implicită, iar asta permite rândurilor scrise de un model mai vechi să rămână valide. Deci,
ca să schimbați un tabel, editați `.nml`-ul și reconstruiți: `navml build --check` semnalează un model a cărui
jumătate generată este învechită.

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

## În teste

Suita lui Navigator deschide o bază de date `:memory:` nouă în jurul fiecărui test, astfel încât nimic nu ajunge pe
disc și niciun test nu vede rândurile altuia. Un test care are nevoie de un fișier deschide unul sub `tmp_path`;
redeschiderea aceleiași căi ține locul unei reporniri. Testele unui plugin primesc același lucru de la
`navigator.testing.Sandbox` ([Testare](16-testing.md)).
