<!-- source: 2fab8761269f -->
# Databáza

To, čo si aplikácia pamätá a čo nie je nastavením -- histórie, záložky, polohy okien --, je v jednom súbore SQLite.
Tabuľka sa deklaruje ako *dokument modelu* v `.nml`; vygenerovaná trieda je celé API. Všetko je v
[`navkit.database`](../../reference/navkit/database.md).

## Deklarácia modelu

Model je adresár komponentu, ktorého koreň v `.nml` rozširuje [`Model`](../../reference/navkit/database.md#model):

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

- Typy polí: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` urobí pole nullable (môže byť NULL).
- Každý riadok má celočíselné `id`; žiadne pole sa tak nesmie volať.
- `unique NAME: columns` a `index NAME: columns` vytvárajú indexy.
- `dropped: "old_column"` je jediný spôsob, ako odstrániť stĺpec.
- Dokument modelu obsahuje len tieto riadky: žiadnych potomkov, obsluhy, `style:` ani `keys:`.

Vložte ho do adresára komponentu v registrovanom balíku (`navigator/models/bookmark/bookmark.nml`) a zostavte:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Zostavenie zapíše `bookmark_nml.py` s triedou, jej poliami a príkazmi `CREATE TABLE`. Metódy patria do ručne písanej
polovice, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Dopyty

S riadkami sa pracuje cez triedu. Neexistuje žiadna session ani spojenie, ktoré by sa muselo odovzdávať.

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

[`Query`](../../reference/navkit/database.md#query) je nemenný a vykoná sa, keď sa prechádza alebo keď sa od neho
žiadajú výsledky: `where()`, `order("-field")` (úvodné `-` znamená zostupne), `limit()`, `offset()`, potom `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` alebo `delete()`. Podmienky sú `field=value` alebo
`field__op=value` s `eq ne lt le gt ge like in`. Názvy sa kontrolujú voči modelu a každá hodnota je parameter.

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

## Transakcie a čisté SQL

Každý príkaz sa potvrdí (commit) sám.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) ich zoskupí: všetko alebo nič,
vnorená transakcia sa stane savepointom.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) je východisko pre to, čo dopyt
nedokáže vyjadriť.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Zápisy sú malé a bežia v slučke. Hromadná práca ide do vlákna ako každá iná práca s diskom
([Slučka udalostí](02-event-loop.md)); spojenie je zdieľané medzi vláknami a `transaction()` drží zámok.

## Otvorenie súboru

[`DATABASE`](../../reference/navkit/database.md#database-1) je jediná inštancia.
[`open(path)`](../../reference/navkit/database.md#databaseopen) sa pripojí a súbor vytvorí; bez argumentu otvorí
`:memory:`. Nikto okrem `main()` programu ju neotvára: Navigator používa
`$XDG_STATE_HOME/navigator/navigator.db` (inak `~/.local/state/navigator/navigator.db`) a
`nav --database PATH` iný súbor na jednu reláciu. Model použitý pred akýmkoľvek `open()` dostane databázu v pamäti.

## Zmena modelu: migrácia

Zostavenie uloží odtlačok (fingerprint) tabuľky každého modelu. Keď sa model v procese použije prvýkrát, jeho odtlačok
sa porovná s tým, ktorý je zaznamenaný v súbore; len keď sa líšia, preskúma sa živá tabuľka a aktualizuje sa:

- chýbajúca tabuľka sa vytvorí, nové pole sa stane `ADD COLUMN`,
- indexy sa zrušia a vytvoria znova,
- zmenený typ stĺpca alebo stĺpec v `dropped:` tabuľku prestavia a skopíruje riadky,
- **stĺpec, ktorý model už nespomína, sa ponechá**, aby starší program mohol ďalej používať novší súbor.

Každé pole má predvolenú hodnotu, vďaka čomu zostávajú platné aj riadky zapísané starším modelom. Ak teda chcete
zmeniť tabuľku, upravte `.nml` a zostavte znova: `navml build --check` ohlási model, ktorého generovaná polovica je
zastaraná.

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

## V testoch

Testy Navigatora otvárajú okolo každého testu čerstvú databázu `:memory:`, takže nič sa nedostane na disk a žiadny
test nevidí riadky iného. Test, ktorý potrebuje súbor, si ho otvorí pod `tmp_path`; opätovné otvorenie tej istej
cesty zastupuje reštart. Testy zásuvného modulu dostanú to isté z `navigator.testing.Sandbox`
([Testovanie](16-testing.md)).
