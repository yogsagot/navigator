<!-- source: 2fab8761269f -->
# Databáze

Co si aplikace pamatuje mimo nastavení (historie, záložky, polohy oken), je uloženo v jednom souboru
SQLite. Tabulka se deklaruje jako *dokument modelu* v `.nml`; vygenerovaná třída je celé API.
Vše je v [`navkit.database`](../../reference/navkit/database.md).

## Deklarace modelu

Model je adresář komponenty, jehož kořen v `.nml` rozšiřuje [`Model`](../../reference/navkit/database.md#model):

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

- Typy polí: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` dělá pole nulovatelným.
- Každý řádek má celočíselné `id`; žádné pole se tak nesmí jmenovat.
- `unique NAME: columns` a `index NAME: columns` vytvářejí indexy.
- `dropped: "old_column"` je jediný způsob, jak odebrat sloupec.
- Dokument modelu obsahuje jen tyto řádky: žádné potomky, obsluhy, `style:` ani `keys:`.

Umístěte ho do adresáře komponenty v registrovaném balíčku (`navigator/models/bookmark/bookmark.nml`) a sestavte:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Sestavení zapíše `bookmark_nml.py` s třídou, jejími poli a příkazy `CREATE TABLE`. Metody patří do ručně psané
poloviny, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Dotazy

S řádky se pracuje přes třídu. Žádná relace ani spojení, které by bylo nutné předávat, neexistuje.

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

[`Query`](../../reference/navkit/database.md#query) je neměnný a spustí se, když se přes něj iteruje nebo když se
požádá o výsledky: `where()`, `order("-field")` (úvodní `-` znamená sestupně), `limit()`, `offset()`, pak `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` nebo `delete()`. Podmínky jsou `field=value` nebo
`field__op=value` s operátory `eq ne lt le gt ge like in`. Názvy se ověřují proti modelu a každá hodnota je parametr.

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

## Transakce a čisté SQL

Každý příkaz se potvrdí sám. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)
jich seskupí několik: vše, nebo nic, a vnořená transakce se stane savepointem.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) je cesta ven pro to, co dotaz
vyjádřit nedokáže.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Zápisy jsou malé a běží ve smyčce. Hromadná práce jde do vlákna jako každá jiná práce s diskem
([Smyčka událostí](02-event-loop.md)); spojení je sdílené mezi vlákny a `transaction()` drží zámek.

## Otevření souboru

[`DATABASE`](../../reference/navkit/database.md#database-1) je jediná instance.
[`open(path)`](../../reference/navkit/database.md#databaseopen) se připojí a případně soubor vytvoří; bez argumentu
otevře `:memory:`. Nic jiného než `main()` programu ji neotevírá: Navigator používá
`$XDG_STATE_HOME/navigator/navigator.db` (jinak `~/.local/state/navigator/navigator.db`) a
`nav --database PATH` jiný soubor pro jednu relaci. Model použitý před jakýmkoli `open()` dostane databázi v paměti.

## Změna modelu: migrace

Sestavení ukládá otisk tabulky každého modelu. Když se model v procesu použije poprvé, porovná se jeho otisk s otiskem
zaznamenaným v souboru; jen když se liší, prozkoumá se živá tabulka a uvede se do aktuálního stavu:

- chybějící tabulka se vytvoří, nové pole se stane `ADD COLUMN`,
- indexy se zruší a vytvoří znovu,
- změněný typ sloupce nebo sloupec v `dropped:` tabulku přestaví a zkopíruje řádky,
- **sloupec, který model už nezmiňuje, se ponechá**, aby starší program mohl dál používat novější soubor.

Každé pole má výchozí hodnotu, a proto řádky zapsané starším modelem zůstávají platné. Chcete-li tedy změnit
tabulku, upravte `.nml` a sestavte znovu: `navml build --check` ohlásí model, jehož generovaná polovina je zastaralá.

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

## V testech

Sada testů Navigatoru otevírá kolem každého testu čerstvou databázi `:memory:`, takže nic se nedostane na disk a žádný
test nevidí řádky jiného. Test, který potřebuje soubor, ho otevře pod `tmp_path`; opětovné otevření téže cesty
zastupuje restart. Testy zásuvného modulu dostanou totéž z `navigator.testing.Sandbox` ([Testování](16-testing.md)).
