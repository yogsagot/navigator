<!-- source: 2fab8761269f -->
# Databasen

Det et program husker som ikke er en innstilling -- historikker, bokmerker, vindusposisjoner -- ligger i én
SQLite-fil. En tabell deklareres som et *modelldokument* i `.nml`; den genererte klassen er hele API-et.
Alt ligger i [`navkit.database`](../../reference/navkit/database.md).

## Å deklarere en modell

En modell er en komponentmappe der roten i `.nml` utvider [`Model`](../../reference/navkit/database.md#model):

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

- Felttyper: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` gjør et felt nullbart.
- Hver rad har en heltalls-`id`; et felt kan ikke hete det.
- `unique NAME: columns` og `index NAME: columns` lager indekser.
- `dropped: "old_column"` er den eneste måten å fjerne en kolonne på.
- Et modelldokument har bare disse linjene: ingen barn, behandlere, `style:` eller `keys:`.

Legg det i en komponentmappe i en registrert pakke (`navigator/models/bookmark/bookmark.nml`) og bygg:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Byggingen skriver `bookmark_nml.py` med klassen, feltene og `CREATE TABLE`-setningene. Metoder hører hjemme i den
håndskrevne halvdelen, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Spørringer

Rader brukes gjennom klassen. Det finnes ingen sesjon eller tilkobling å sende rundt.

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

En [`Query`](../../reference/navkit/database.md#query) er uforanderlig og kjøres når den itereres eller blir bedt om
resultater: `where()`, `order("-field")` (en innledende `-` er synkende), `limit()`, `offset()`, deretter `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` eller `delete()`. Betingelser er `field=value` eller
`field__op=value` med `eq ne lt le gt ge like in`. Navn kontrolleres mot modellen, og hver verdi er en parameter.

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

## Transaksjoner og rå SQL

Hver setning committes for seg. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)
grupperer flere: alt eller ingenting, og en nøstet transaksjon blir et lagringspunkt (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) er utveien for det en spørring
ikke kan uttrykke.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Skrivinger er små og kjører på løkken. Massearbeid går til en tråd som alt annet diskarbeid
([Hendelsesløkken](02-event-loop.md)); tilkoblingen deles mellom tråder, og `transaction()` holder en lås.

## Å åpne filen

[`DATABASE`](../../reference/navkit/database.md#database-1) er den ene instansen.
[`open(path)`](../../reference/navkit/database.md#databaseopen) kobler til og lager filen; uten argument åpner den
`:memory:`. Ingenting åpner den unntatt programmets `main()`: Navigator bruker
`$XDG_STATE_HOME/navigator/navigator.db` (ellers `~/.local/state/navigator/navigator.db`), og
`nav --database PATH` en annen fil for én økt. En modell som brukes før noen `open()`, får en database i minnet.

## Å endre en modell: migrering

Byggingen lagrer et fingeravtrykk av tabellen til hver modell. Første gang en modell brukes i en prosess, sammenlignes
fingeravtrykket med det som er registrert i filen; bare når de er forskjellige, blir den levende tabellen undersøkt og
oppdatert:

- en manglende tabell lages, et nytt felt blir `ADD COLUMN`,
- indekser slettes og lages på nytt,
- en endret kolonnetype, eller en `dropped:`-kolonne, bygger tabellen på nytt og kopierer radene,
- **en kolonne modellen ikke lenger nevner, beholdes**, så et eldre program fortsatt kan bruke en nyere fil.

Hvert felt har en standardverdi, og det er det som lar rader skrevet av en eldre modell forbli gyldige. Så for å endre
en tabell redigerer du `.nml`-filen og bygger på nytt: `navml build --check` melder fra om en modell der den genererte
halvdelen er utdatert.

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

## I tester

Navigators testsuite åpner en fersk `:memory:`-database rundt hver test, så ingenting når disken, og ingen test ser en
annens rader. En test som trenger en fil, åpner en under `tmp_path`; å åpne den samme stien igjen står for en omstart.
En utvidelses tester får det samme fra `navigator.testing.Sandbox` ([Testing](16-testing.md)).
