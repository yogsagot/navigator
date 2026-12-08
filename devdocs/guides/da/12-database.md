<!-- source: 2fab8761269f -->
# Databasen

Det, et program husker, og som ikke er en indstilling -- historikker, bogmærker, vinduespositioner -- ligger i én
SQLite-fil. En tabel erklæres som et *modeldokument* i `.nml`; den genererede klasse er hele API'et.
Alt findes i [`navkit.database`](../../reference/navkit/database.md).

## At erklære en model

En model er en komponentmappe, hvis `.nml`-rod udvider [`Model`](../../reference/navkit/database.md#model):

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

- Felttyper: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` gør et felt nullable.
- Hver række har et heltals-`id`; et felt må ikke hedde det.
- `unique NAME: columns` og `index NAME: columns` opretter indekser.
- `dropped: "old_column"` er den eneste måde at fjerne en kolonne på.
- Et modeldokument indeholder kun disse linjer: ingen børn, handlers, `style:` eller `keys:`.

Læg det i en komponentmappe i en registreret pakke (`navigator/models/bookmark/bookmark.nml`), og byg:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Bygningen skriver `bookmark_nml.py` med klassen, dens felter og `CREATE TABLE`-sætningerne. Metoder hører hjemme i den
håndskrevne halvdel, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Forespørgsler

Rækker bruges gennem klassen. Der er ingen session eller forbindelse at sende rundt.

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

En [`Query`](../../reference/navkit/database.md#query) er uforanderlig og kører, når den gennemløbes eller bliver bedt
om resultater: `where()`, `order("-field")` (et foranstillet `-` er faldende), `limit()`, `offset()`, derefter
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()` eller `delete()`. Betingelser er `field=value` eller
`field__op=value` med `eq ne lt le gt ge like in`. Navne kontrolleres mod modellen, og hver værdi er en parameter.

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

## Transaktioner og rå SQL

Hver sætning committer for sig selv.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) samler flere: alt eller intet, og en
indlejret bliver et savepoint.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) er udvejen for det, en
forespørgsel ikke kan udtrykke.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Skrivninger er små og kører på løkken. Større mængder arbejde går til en tråd som alt andet diskarbejde
([Hændelsesløkken](02-event-loop.md)); forbindelsen deles mellem tråde, og `transaction()` holder en lås.

## At åbne filen

[`DATABASE`](../../reference/navkit/database.md#database-1) er den eneste instans.
[`open(path)`](../../reference/navkit/database.md#databaseopen) forbinder og opretter filen; uden argument åbner den
`:memory:`. Intet andet end programmets `main()` åbner den: Navigator bruger
`$XDG_STATE_HOME/navigator/navigator.db` (ellers `~/.local/state/navigator/navigator.db`), og
`nav --database PATH` en anden fil for én session. En model, der bruges før nogen `open()`, får en database i
hukommelsen.

## At ændre en model: migrering

Bygningen gemmer et fingeraftryk af hver models tabel. Første gang en model bruges i en proces, sammenlignes dens
fingeraftryk med det, der er registreret i filen; kun når de er forskellige, undersøges den aktuelle tabel og bringes
ajour:

- en manglende tabel oprettes, et nyt felt bliver `ADD COLUMN`,
- indekser slettes og genskabes,
- en ændret kolonnetype, eller en `dropped:`-kolonne, genopbygger tabellen og kopierer rækkerne,
- **en kolonne, modellen ikke længere nævner, bevares**, så et ældre program stadig kan bruge en nyere fil.

Hvert felt har en standardværdi, og det er det, der lader rækker skrevet af en ældre model forblive gyldige. Så for at
ændre en tabel redigerer du `.nml`-filen og bygger igen: `navml build --check` melder om en model, hvis genererede
halvdel er forældet.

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

## I tests

Navigators testsuite åbner en frisk `:memory:`-database omkring hver test, så intet når disken, og ingen test ser en
andens rækker. En test, der har brug for en fil, åbner en under `tmp_path`; at åbne den samme sti igen svarer til en
genstart. Et plugins tests får det samme fra `navigator.testing.Sandbox` ([Test](16-testing.md)).
