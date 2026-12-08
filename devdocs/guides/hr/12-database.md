<!-- source: 2fab8761269f -->
# Baza podataka

Ono što aplikacija pamti, a nije postavka -- povijesti, knjižne oznake, položaji prozora -- živi u jednoj SQLite
datoteci. Tablica se deklarira kao *dokument modela* u `.nml`; generirana klasa je cijeli API. Sve je u
[`navkit.database`](../../reference/navkit/database.md).

## Deklariranje modela

Model je mapa komponente čiji korijen u `.nml` proširuje [`Model`](../../reference/navkit/database.md#model):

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

- Tipovi polja: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` čini polje nullable (dopušta
  NULL).
- Svaki redak ima cjelobrojni `id`; polje se ne smije tako zvati.
- `unique NAME: columns` i `index NAME: columns` stvaraju indekse.
- `dropped: "old_column"` jedini je način uklanjanja stupca.
- Dokument modela sadrži samo ove retke: bez djece, rukovatelja, `style:` ili `keys:`.

Stavite ga u mapu komponente registriranog paketa (`navigator/models/bookmark/bookmark.nml`) i izgradite:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Izgradnja zapisuje `bookmark_nml.py` s klasom, njezinim poljima i naredbama `CREATE TABLE`. Metode idu u ručno pisanu
polovicu, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Upiti

Retcima se pristupa kroz klasu. Nema sesije ni veze koju treba prosljeđivati.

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

[`Query`](../../reference/navkit/database.md#query) je nepromjenjiv i izvršava se kad se iterira ili kad se od njega
traže rezultati: `where()`, `order("-field")` (vodeći `-` znači silazno), `limit()`, `offset()`, zatim `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` ili `delete()`. Uvjeti su `field=value` ili `field__op=value`
s `eq ne lt le gt ge like in`. Imena se provjeravaju prema modelu, a svaka vrijednost je parametar.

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

## Transakcije i izravni SQL

Svaka naredba potvrđuje (commit) sama sebe.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) grupira nekoliko njih: sve ili ništa,
a ugniježđena postaje točka spremanja (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) je izlaz za ono što upit ne
može izraziti.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Zapisi su mali i izvršavaju se na petlji. Masovni posao ide u nit kao i svaki drugi rad s diskom
([Petlja događaja](02-event-loop.md)); veza se dijeli među nitima, a `transaction()` drži zaključavanje.

## Otvaranje datoteke

[`DATABASE`](../../reference/navkit/database.md#database-1) je jedina instanca.
[`open(path)`](../../reference/navkit/database.md#databaseopen) se povezuje i stvara datoteku; bez argumenta otvara
`:memory:`. Ništa je ne otvara osim programskog `main()`: Navigator koristi
`$XDG_STATE_HOME/navigator/navigator.db` (inače `~/.local/state/navigator/navigator.db`), a
`nav --database PATH` drugu datoteku za jednu sesiju. Model korišten prije ikakvog `open()` dobiva bazu u memoriji.

## Promjena modela: migracija

Izgradnja pohranjuje otisak (fingerprint) tablice svakog modela. Kad se model prvi put upotrijebi u procesu, njegov se
otisak uspoređuje s onim zabilježenim u datoteci; tek kad se razlikuju, živa se tablica pregledava i usklađuje:

- tablica koja nedostaje stvara se, novo polje postaje `ADD COLUMN`,
- indeksi se uklanjaju i ponovno stvaraju,
- promijenjen tip stupca ili stupac iz `dropped:` ponovno izgrađuje tablicu, kopirajući retke,
- **stupac koji model više ne spominje zadržava se**, kako bi stariji program i dalje mogao koristiti noviju datoteku.

Svako polje ima zadanu vrijednost, zbog čega retci koje je zapisao stariji model ostaju valjani. Dakle, da biste
promijenili tablicu, uredite `.nml` i ponovno izgradite: `navml build --check` prijavljuje model čija je generirana
polovica zastarjela.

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

## U testovima

Navigatorov skup testova otvara svježu bazu `:memory:` oko svakog testa, pa ništa ne dospijeva na disk i nijedan test
ne vidi retke drugoga. Test kojem treba datoteka otvara je ispod `tmp_path`; ponovno otvaranje iste putanje zamjenjuje
ponovno pokretanje. Testovi dodatka dobivaju isto od `navigator.testing.Sandbox` ([Testiranje](16-testing.md)).
