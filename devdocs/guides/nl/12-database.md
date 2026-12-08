<!-- source: 2fab8761269f -->
# De database

Wat een applicatie onthoudt dat geen instelling is -- geschiedenissen, bladwijzers, vensterposities -- staat in één
SQLite-bestand. Een tabel wordt gedeclareerd als een *modeldocument* in `.nml`; de gegenereerde klasse is de hele API.
Alles staat in [`navkit.database`](../../reference/navkit/database.md).

## Een model declareren

Een model is een componentmap waarvan de `.nml`-wortel [`Model`](../../reference/navkit/database.md#model) uitbreidt:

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

- Veldtypen: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` maakt een veld nullable.
- Elke rij heeft een integer `id`; een veld mag niet zo heten.
- `unique NAME: columns` en `index NAME: columns` maken indexen aan.
- `dropped: "old_column"` is de enige manier om een kolom te verwijderen.
- Een modeldocument bevat alleen deze regels: geen kinderen, handlers, `style:` of `keys:`.

Zet het in een componentmap van een geregistreerd pakket (`navigator/models/bookmark/bookmark.nml`) en bouw:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

De build schrijft `bookmark_nml.py` met de klasse, haar velden en de `CREATE TABLE`-statements. Methoden komen in de
handgeschreven helft, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Query's

Rijen worden via de klasse gebruikt. Er is geen sessie of verbinding om door te geven.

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

Een [`Query`](../../reference/navkit/database.md#query) is onveranderlijk en wordt uitgevoerd wanneer erover wordt
geïtereerd of om resultaten wordt gevraagd: `where()`, `order("-field")` (een `-` vooraan is aflopend), `limit()`,
`offset()`, en dan `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` of `delete()`. Voorwaarden zijn
`field=value` of `field__op=value` met `eq ne lt le gt ge like in`. Namen worden tegen het model gecontroleerd en elke
waarde is een parameter.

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

## Transacties en ruwe SQL

Elk statement commit op zichzelf.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) groepeert er meerdere: alles of
niets, waarbij een geneste transactie een savepoint wordt.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) is de uitweg voor wat een query
niet kan uitdrukken.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Schrijfacties zijn klein en worden op de lus uitgevoerd. Bulkwerk gaat naar een thread, zoals elk ander schijfwerk
([De eventloop](02-event-loop.md)); de verbinding wordt tussen threads gedeeld, en `transaction()` houdt een lock vast.

## Het bestand openen

[`DATABASE`](../../reference/navkit/database.md#database-1) is de enige instantie.
[`open(path)`](../../reference/navkit/database.md#databaseopen) maakt verbinding en maakt het bestand aan; zonder
argument opent het `:memory:`. Niets opent het behalve de `main()` van het programma: Navigator gebruikt
`$XDG_STATE_HOME/navigator/navigator.db` (anders `~/.local/state/navigator/navigator.db`), en
`nav --database PATH` een ander bestand voor één sessie. Een model dat vóór elke `open()` wordt gebruikt, krijgt een
database in het geheugen.

## Een model wijzigen: migratie

De build slaat een vingerafdruk van de tabel van elk model op. De eerste keer dat een model in een proces wordt
gebruikt, wordt zijn vingerafdruk vergeleken met die in het bestand; alleen als ze verschillen, wordt de werkelijke
tabel onderzocht en bijgewerkt:

- een ontbrekende tabel wordt aangemaakt, een nieuw veld wordt `ADD COLUMN`,
- indexen worden verwijderd en opnieuw aangemaakt,
- een gewijzigd kolomtype, of een kolom onder `dropped:`, bouwt de tabel opnieuw op en kopieert de rijen,
- **een kolom die het model niet meer noemt, blijft behouden**, zodat een ouder programma een nieuwer bestand nog kan
  gebruiken.

Elk veld heeft een standaardwaarde; daardoor blijven rijen die door een ouder model zijn geschreven geldig. Om een
tabel te wijzigen, bewerkt u dus het `.nml`-bestand en bouwt u opnieuw: `navml build --check` meldt een model waarvan
de gegenereerde helft verouderd is.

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

De testsuite van Navigator opent rond elke test een verse `:memory:`-database, zodat niets de schijf bereikt en geen
test de rijen van een andere ziet. Een test die een bestand nodig heeft, opent er een onder `tmp_path`; hetzelfde pad
opnieuw openen staat voor een herstart. De tests van een plugin krijgen hetzelfde van `navigator.testing.Sandbox`
([Testen](16-testing.md)).
