# The database

What an application remembers that is not a setting -- histories, bookmarks, window positions -- lives in one
SQLite file. A table is declared as a *model document* in `.nml`; the generated class is the whole API.
Everything is in [`navkit.database`](../../reference/navkit/database.md).

## Declaring a model

A model is a component directory whose `.nml` root extends [`Model`](../../reference/navkit/database.md#model):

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

- Field types: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` makes a field nullable.
- Every row has an integer `id`; a field may not be called that.
- `unique NAME: columns` and `index NAME: columns` create indexes.
- `dropped: "old_column"` is the only way to remove a column.
- A model document holds only these lines: no children, handlers, `style:` or `keys:`.

Put it in a component directory of a registered package (`navigator/models/bookmark/bookmark.nml`) and build:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

The build writes `bookmark_nml.py` with the class, its fields and the `CREATE TABLE` statements. Methods go in the
hand-written half, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Querying

Rows are used through the class. There is no session or connection to pass around.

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

A [`Query`](../../reference/navkit/database.md#query) is immutable and runs when iterated or asked for results:
`where()`, `order("-field")` (a leading `-` is descending), `limit()`, `offset()`, then `all()`, `first()`,
`count()`, `exists()`, `values()`, `update()` or `delete()`. Conditions are `field=value` or `field__op=value` with
`eq ne lt le gt ge like in`. Names are checked against the model and every value is a parameter.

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

## Transactions and raw SQL

Each statement commits by itself. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)
groups several: all or nothing, a nested one becoming a savepoint.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) is the way out for what a
query cannot say.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Writes are small and run on the loop. Bulk work goes to a thread like any other disk work
([The event loop](02-event-loop.md)); the connection is shared across threads, and `transaction()` holds a lock.

## Opening the file

[`DATABASE`](../../reference/navkit/database.md#database-1) is the one instance.
[`open(path)`](../../reference/navkit/database.md#databaseopen) connects, creating the file; with no argument it opens
`:memory:`. Nothing opens it but the program's `main()`: Navigator uses
`$XDG_STATE_HOME/navigator/navigator.db` (else `~/.local/state/navigator/navigator.db`), and
`nav --database PATH` another file for one session. A model used before any `open()` gets an in-memory database.

## Changing a model: migration

The build stores a fingerprint of each model's table. The first time a model is used in a process, its fingerprint
is compared with the one recorded in the file; only when they differ is the live table examined and brought up to
date:

- a missing table is created, a new field becomes `ADD COLUMN`,
- indexes are dropped and recreated,
- a changed column type, or a `dropped:` one, rebuilds the table, copying the rows,
- **a column the model no longer mentions is kept**, so an older program can still use a newer file.

Every field has a default, which is what lets rows written by an older model stay valid. So to change a table, edit
the `.nml` and rebuild: `navml build --check` reports a model whose generated half is stale.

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

## In tests

Navigator's suite opens a fresh `:memory:` database around every test, so nothing reaches the disk and no test sees
another's rows. A test that needs a file opens one under `tmp_path`; opening the same path again stands in for a
restart. A plugin's tests get the same from `navigator.testing.Sandbox` ([Testing](16-testing.md)).
