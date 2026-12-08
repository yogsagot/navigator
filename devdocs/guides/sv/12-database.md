<!-- source: 2fab8761269f -->
# Databasen

Det ett program minns som inte är en inställning -- historiker, bokmärken, fönsterpositioner -- ligger i en enda
SQLite-fil. En tabell deklareras som ett *modelldokument* i `.nml`; den genererade klassen är hela API:t.
Allt finns i [`navkit.database`](../../reference/navkit/database.md).

## Att deklarera en modell

En modell är en komponentkatalog vars `.nml`-rot ärver från [`Model`](../../reference/navkit/database.md#model):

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

- Fälttyper: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` gör ett fält nullbart.
- Varje rad har ett heltals-`id`; inget fält får heta så.
- `unique NAME: columns` och `index NAME: columns` skapar index.
- `dropped: "old_column"` är det enda sättet att ta bort en kolumn.
- Ett modelldokument innehåller bara dessa rader: inga barn, hanterare, `style:` eller `keys:`.

Lägg det i en komponentkatalog i ett registrerat paket (`navigator/models/bookmark/bookmark.nml`) och bygg:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Bygget skriver `bookmark_nml.py` med klassen, dess fält och `CREATE TABLE`-satserna. Metoder hör hemma i den
handskrivna halvan, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Att fråga

Rader används genom klassen. Det finns ingen session eller anslutning att skicka runt.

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

En [`Query`](../../reference/navkit/database.md#query) är oföränderlig och körs när den itereras eller tillfrågas om
resultat: `where()`, `order("-field")` (ett inledande `-` betyder fallande), `limit()`, `offset()`, och sedan `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` eller `delete()`. Villkor är `field=value` eller
`field__op=value` med `eq ne lt le gt ge like in`. Namnen kontrolleras mot modellen och varje värde är en parameter.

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

## Transaktioner och rå SQL

Varje sats bekräftas (commit) för sig.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) grupperar flera: allt eller inget,
och en nästlad transaktion blir en sparpunkt (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) är utvägen för det som en fråga
inte kan uttrycka.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Skrivningar är små och körs på loopen. Massarbete går till en tråd som allt annat diskarbete
([Händelseloopen](02-event-loop.md)); anslutningen delas mellan trådar, och `transaction()` håller ett lås.

## Att öppna filen

[`DATABASE`](../../reference/navkit/database.md#database-1) är den enda instansen.
[`open(path)`](../../reference/navkit/database.md#databaseopen) ansluter och skapar filen; utan argument öppnar den
`:memory:`. Ingenting utom programmets `main()` öppnar den: Navigator använder
`$XDG_STATE_HOME/navigator/navigator.db` (annars `~/.local/state/navigator/navigator.db`), och
`nav --database PATH` en annan fil för en session. En modell som används före något `open()` får en databas i minnet.

## Att ändra en modell: migrering

Bygget sparar ett fingeravtryck av varje modells tabell. Första gången en modell används i en process jämförs dess
fingeravtryck med det som finns registrerat i filen; bara när de skiljer sig undersöks den levande tabellen och
uppdateras:

- en tabell som saknas skapas, ett nytt fält blir `ADD COLUMN`,
- index tas bort och skapas på nytt,
- en ändrad kolumntyp, eller en `dropped:`-kolumn, bygger om tabellen och kopierar raderna,
- **en kolumn som modellen inte längre nämner behålls**, så att ett äldre program fortfarande kan använda en nyare
  fil.

Varje fält har ett standardvärde, och det är det som låter rader skrivna av en äldre modell förbli giltiga. För att
ändra en tabell redigerar du alltså `.nml`-filen och bygger om: `navml build --check` rapporterar en modell vars
genererade halva är inaktuell.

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

Navigators testsvit öppnar en ny `:memory:`-databas runt varje test, så ingenting når disken och inget test ser ett
annat tests rader. Ett test som behöver en fil öppnar en under `tmp_path`; att öppna samma sökväg igen står för en
omstart. Ett insticksprograms tester får samma sak från `navigator.testing.Sandbox` ([Testning](16-testing.md)).
