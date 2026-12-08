<!-- source: 2fab8761269f -->
# Ang database

Ang inaalala ng application na hindi setting -- mga kasaysayan, mga bookmark, mga posisyon ng window -- ay nasa iisang
SQLite file. Idinedeklara ang table bilang *model document* sa `.nml`; ang generated na class ang buong API.
Lahat ay nasa [`navkit.database`](../../reference/navkit/database.md).

## Pagdedeklara ng model

Ang model ay isang component directory na ang `.nml` root ay nag-e-extend ng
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

- Mga uri ng field: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. Ginagawang nullable ng `| None` ang
  field.
- May integer na `id` ang bawat row; hindi maaaring ganoon ang pangalan ng field.
- Gumagawa ng mga index ang `unique NAME: columns` at `index NAME: columns`.
- Ang `dropped: "old_column"` lamang ang paraan para mag-alis ng column.
- Ang model document ay naglalaman lamang ng mga linyang ito: walang anak, handler, `style:` o `keys:`.

Ilagay ito sa component directory ng isang nakarehistrong package (`navigator/models/bookmark/bookmark.nml`) at
i-build:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Isinusulat ng build ang `bookmark_nml.py` kasama ang class, ang mga field nito at ang mga statement na `CREATE TABLE`.
Ang mga method ay nasa kalahating sinulat ng kamay, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Pag-query

Ginagamit ang mga row sa pamamagitan ng class. Walang session o connection na kailangang ipasa-pasa.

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

Immutable ang [`Query`](../../reference/navkit/database.md#query) at tumatakbo kapag in-iterate o kapag hiningan ng
resulta: `where()`, `order("-field")` (ang `-` sa unahan ay pababa), `limit()`, `offset()`, saka `all()`, `first()`,
`count()`, `exists()`, `values()`, `update()` o `delete()`. Ang mga kondisyon ay `field=value` o `field__op=value` na
may `eq ne lt le gt ge like in`. Sinusuri ang mga pangalan laban sa model at bawat value ay isang parameter.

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

## Mga transaction at raw SQL

Nagko-commit nang mag-isa ang bawat statement. Pinagsasama-sama ng
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) ang ilan: lahat o wala, at nagiging
savepoint ang nested na transaction.
Ang [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) ang daan palabas para sa hindi
masabi ng query.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Maliliit ang mga pagsulat at tumatakbo sa loop. Ang malakihang gawain ay napupunta sa isang thread gaya ng anumang
ibang gawain sa disk ([Ang event loop](02-event-loop.md)); pinagsasaluhan ng mga thread ang connection, at may hawak na
lock ang `transaction()`.

## Pagbubukas ng file

Ang [`DATABASE`](../../reference/navkit/database.md#database-1) ang nag-iisang instance.
Kumokonekta ang [`open(path)`](../../reference/navkit/database.md#databaseopen), at ginagawa ang file; kapag walang
argument, binubuksan nito ang `:memory:`. Walang nagbubukas nito maliban sa `main()` ng program: ginagamit ng Navigator
ang `$XDG_STATE_HOME/navigator/navigator.db` (kung wala, ang `~/.local/state/navigator/navigator.db`), at ng
`nav --database PATH` ang ibang file para sa isang session. Ang model na ginamit bago ang anumang `open()` ay
nakakakuha ng in-memory na database.

## Pagbabago ng model: migration

Nag-iimbak ang build ng fingerprint ng table ng bawat model. Sa unang paggamit ng model sa isang process, ikinukumpara
ang fingerprint nito sa nakatala sa file; kapag magkaiba lamang sila sinusuri ang live na table at ina-update ito:

- ginagawa ang nawawalang table, nagiging `ADD COLUMN` ang bagong field,
- dina-drop at ginagawang muli ang mga index,
- binubuong muli ang table, kinokopya ang mga row, kapag nagbago ang uri ng column o kapag may `dropped:` na column,
- **pinananatili ang column na hindi na binabanggit ng model**, kaya magagamit pa rin ng mas lumang program ang mas
  bagong file.

May default ang bawat field, at iyon ang nagpapanatiling valid sa mga row na isinulat ng mas lumang model. Kaya para
baguhin ang table, i-edit ang `.nml` at i-build muli: iniuulat ng `navml build --check` ang model na luma na ang
generated na kalahati.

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

## Sa mga test

Binubuksan ng test suite ng Navigator ang sariwang `:memory:` na database sa bawat test, kaya walang umaabot sa disk at
walang test na nakakakita ng mga row ng iba. Ang test na nangangailangan ng file ay nagbubukas ng isa sa ilalim ng
`tmp_path`; ang pagbubukas muli ng parehong path ay nagsisilbing restart. Nakukuha rin ito ng mga test ng plugin mula
sa `navigator.testing.Sandbox` ([Pag-test](16-testing.md)).
