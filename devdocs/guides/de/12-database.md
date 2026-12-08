<!-- source: 2fab8761269f -->
# Die Datenbank

Was eine Anwendung sich merkt und keine Einstellung ist -- Verläufe, Lesezeichen, Fensterpositionen --, liegt in einer
einzigen SQLite-Datei. Eine Tabelle wird als *Modelldokument* in `.nml` deklariert; die generierte Klasse ist die
ganze API. Alles steht in [`navkit.database`](../../reference/navkit/database.md).

## Ein Modell deklarieren

Ein Modell ist ein Komponentenverzeichnis, dessen `.nml`-Wurzel von
[`Model`](../../reference/navkit/database.md#model) erbt:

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

- Feldtypen: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` macht ein Feld nullable.
- Jede Zeile hat eine ganzzahlige `id`; kein Feld darf so heißen.
- `unique NAME: columns` und `index NAME: columns` legen Indizes an.
- `dropped: "old_column"` ist der einzige Weg, eine Spalte zu entfernen.
- Ein Modelldokument enthält nur diese Zeilen: keine Kinder, Handler, `style:` oder `keys:`.

Legen Sie es in ein Komponentenverzeichnis eines registrierten Pakets
(`navigator/models/bookmark/bookmark.nml`) und bauen Sie:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Der Build schreibt `bookmark_nml.py` mit der Klasse, ihren Feldern und den `CREATE TABLE`-Anweisungen. Methoden kommen
in die handgeschriebene Hälfte, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Abfragen

Zeilen werden über die Klasse verwendet. Es gibt keine Session und keine Verbindung, die herumgereicht werden müsste.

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

Eine [`Query`](../../reference/navkit/database.md#query) ist unveränderlich und läuft, wenn über sie iteriert oder nach
Ergebnissen gefragt wird: `where()`, `order("-field")` (ein führendes `-` heißt absteigend), `limit()`, `offset()`,
dann `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` oder `delete()`. Bedingungen sind
`field=value` oder `field__op=value` mit `eq ne lt le gt ge like in`. Namen werden gegen das Modell geprüft, und jeder
Wert ist ein Parameter.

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

## Transaktionen und rohes SQL

Jede Anweisung wird für sich committet. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)
fasst mehrere zusammen: alles oder nichts, eine verschachtelte wird zu einem Savepoint.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) ist der Ausweg für das, was eine
Abfrage nicht ausdrücken kann.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Schreibvorgänge sind klein und laufen auf der Schleife. Massenarbeit geht wie jede andere Arbeit mit der Festplatte an
einen Thread ([Die Ereignisschleife](02-event-loop.md)); die Verbindung wird von den Threads geteilt, und
`transaction()` hält eine Sperre.

## Die Datei öffnen

[`DATABASE`](../../reference/navkit/database.md#database-1) ist die eine Instanz.
[`open(path)`](../../reference/navkit/database.md#databaseopen) verbindet und legt die Datei an; ohne Argument öffnet
es `:memory:`. Nichts außer `main()` des Programms öffnet sie: Navigator verwendet
`$XDG_STATE_HOME/navigator/navigator.db` (sonst `~/.local/state/navigator/navigator.db`), und
`nav --database PATH` eine andere Datei für eine Sitzung. Ein Modell, das vor jedem `open()` verwendet wird, bekommt
eine Datenbank im Speicher.

## Ein Modell ändern: Migration

Der Build speichert einen Fingerabdruck der Tabelle jedes Modells. Wenn ein Modell in einem Prozess zum ersten Mal
verwendet wird, wird sein Fingerabdruck mit dem in der Datei gespeicherten verglichen; nur wenn sie sich unterscheiden,
wird die tatsächliche Tabelle untersucht und auf den neuesten Stand gebracht:

- eine fehlende Tabelle wird angelegt, ein neues Feld wird zu `ADD COLUMN`,
- Indizes werden gelöscht und neu angelegt,
- ein geänderter Spaltentyp oder eine `dropped:`-Spalte baut die Tabelle neu auf und kopiert die Zeilen,
- **eine Spalte, die das Modell nicht mehr erwähnt, bleibt erhalten**, damit ein älteres Programm eine neuere Datei
  weiter verwenden kann.

Jedes Feld hat einen Standardwert; deshalb bleiben Zeilen gültig, die ein älteres Modell geschrieben hat. Um eine
Tabelle zu ändern, bearbeiten Sie also die `.nml` und bauen neu: `navml build --check` meldet ein Modell, dessen
generierte Hälfte veraltet ist.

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

## In Tests

Navigators Testsuite öffnet um jeden Test eine frische `:memory:`-Datenbank, sodass nichts die Festplatte erreicht und
kein Test die Zeilen eines anderen sieht. Ein Test, der eine Datei braucht, öffnet eine unter `tmp_path`; dieselbe
Datei erneut zu öffnen steht für einen Neustart. Die Tests eines Plugins bekommen dasselbe von
`navigator.testing.Sandbox` ([Testen](16-testing.md)).
