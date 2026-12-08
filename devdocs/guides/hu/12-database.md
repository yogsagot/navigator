<!-- source: 2fab8761269f -->
# Az adatbázis

Amit egy alkalmazás megjegyez, és nem beállítás -- előzmények, könyvjelzők, ablakpozíciók --, az egyetlen SQLite-fájlban
él. Egy táblát *modelldokumentumként* deklarálunk `.nml` fájlban; a generált osztály a teljes API.
Minden a [`navkit.database`](../../reference/navkit/database.md) modulban található.

## Modell deklarálása

A modell egy komponenskönyvtár, amelynek `.nml` gyökere a [`Model`](../../reference/navkit/database.md#model) osztályt
bővíti:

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

- Mezőtípusok: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. A `| None` nullázhatóvá teszi a mezőt.
- Minden sornak van egy egész típusú `id` azonosítója; mező nem kaphatja ezt a nevet.
- A `unique NAME: columns` és az `index NAME: columns` indexeket hoz létre.
- A `dropped: "old_column"` az egyetlen módja egy oszlop eltávolításának.
- A modelldokumentum csak ilyen sorokat tartalmaz: nincsenek benne gyermekek, kezelők, `style:` vagy `keys:`.

Tegye egy regisztrált csomag komponenskönyvtárába (`navigator/models/bookmark/bookmark.nml`), és buildelje:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

A build megírja a `bookmark_nml.py` fájlt az osztállyal, a mezőivel és a `CREATE TABLE` utasításokkal. A metódusok a
kézzel írt felébe, a `bookmark.py` fájlba kerülnek:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Lekérdezés

A sorokat az osztályon keresztül használjuk. Nincs munkamenet vagy kapcsolat, amelyet körbe kellene adogatni.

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

A [`Query`](../../reference/navkit/database.md#query) megváltoztathatatlan, és akkor fut le, amikor bejárják, vagy
eredményt kérnek tőle: `where()`, `order("-field")` (a kezdő `-` csökkenő sorrendet jelent), `limit()`, `offset()`,
majd `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` vagy `delete()`. A feltételek `field=value` vagy
`field__op=value` alakúak, ahol az op `eq ne lt le gt ge like in`. A neveket a modellel veti össze, és minden érték
paraméterként kerül átadásra.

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

## Tranzakciók és nyers SQL

Minden utasítás önmagában véglegesítődik. A
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) többet csoportosít: mindet vagy
egyiket sem, a beágyazott tranzakció mentési ponttá (savepoint) válik.
A [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) a kiút arra, amit egy lekérdezés
nem tud kifejezni.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Az írások kicsik, és az eseményhurkon futnak. A tömeges munka, mint minden más lemezmunka, szálra kerül
([Az eseményhurok](02-event-loop.md)); a kapcsolaton a szálak osztoznak, és a `transaction()` zárolást tart.

## A fájl megnyitása

A [`DATABASE`](../../reference/navkit/database.md#database-1) az egyetlen példány.
Az [`open(path)`](../../reference/navkit/database.md#databaseopen) kapcsolódik, és létrehozza a fájlt; argumentum nélkül
a `:memory:` adatbázist nyitja meg. Csak a program `main()` függvénye nyitja meg: a Navigator a
`$XDG_STATE_HOME/navigator/navigator.db` fájlt használja (ennek hiányában a `~/.local/state/navigator/navigator.db`
fájlt), a `nav --database PATH` pedig egy munkamenet idejére egy másik fájlt. Az a modell, amelyet bármely `open()`
előtt használnak, memóriabeli adatbázist kap.

## Modell módosítása: migráció

A build eltárolja minden modell táblájának ujjlenyomatát. Amikor egy modellt egy folyamatban először használnak, az
ujjlenyomatát összeveti a fájlban rögzítettel; csak ha eltérnek, akkor vizsgálja meg az élő táblát, és hozza naprakész
állapotba:

- a hiányzó tábla létrejön, az új mezőből `ADD COLUMN` lesz,
- az indexeket eldobja és újra létrehozza,
- a megváltozott oszloptípus vagy egy `dropped:` oszlop újraépíti a táblát, átmásolva a sorokat,
- **a modell által már nem említett oszlop megmarad**, így egy régebbi program is használhatja az újabb fájlt.

Minden mezőnek van alapértelmezett értéke, ez teszi lehetővé, hogy a régebbi modell által írt sorok érvényesek
maradjanak. Egy tábla módosításához tehát szerkessze az `.nml` fájlt, és buildeljen újra: a `navml build --check`
jelzi azt a modellt, amelynek generált fele elavult.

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

## Tesztekben

A Navigator tesztkészlete minden teszt köré friss `:memory:` adatbázist nyit, így semmi sem kerül lemezre, és egyik
teszt sem látja egy másik sorait. Az a teszt, amelynek fájlra van szüksége, a `tmp_path` alatt nyit egyet; ugyanannak
az útvonalnak az újbóli megnyitása egy újraindítást helyettesít. Egy bővítmény tesztjei ugyanezt a
`navigator.testing.Sandbox` révén kapják meg ([Tesztelés](16-testing.md)).
