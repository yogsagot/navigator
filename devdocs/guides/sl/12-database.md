<!-- source: 2fab8761269f -->
# Podatkovna zbirka

Kar si aplikacija zapomni in ni nastavitev -- zgodovine, zaznamki, položaji oken --, živi v eni datoteki SQLite.
Tabela se deklarira kot *modelni dokument* v `.nml`; generirani razred je ves API.
Vse je v [`navkit.database`](../../reference/navkit/database.md).

## Deklaracija modela

Model je mapa komponente, katere koren `.nml` razširja [`Model`](../../reference/navkit/database.md#model):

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

- Tipi polj: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` naredi polje ničelno (nullable).
- Vsaka vrstica ima celoštevilski `id`; polje se ne sme tako imenovati.
- `unique NAME: columns` in `index NAME: columns` ustvarita indeksa.
- `dropped: "old_column"` je edini način za odstranitev stolpca.
- Modelni dokument vsebuje samo te vrstice: brez otrok, obravnavalnikov, `style:` ali `keys:`.

Postavite ga v mapo komponente registriranega paketa (`navigator/models/bookmark/bookmark.nml`) in zgradite:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Gradnja zapiše `bookmark_nml.py` z razredom, njegovimi polji in stavki `CREATE TABLE`. Metode gredo v ročno napisano
polovico, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Poizvedbe

Do vrstic se dostopa prek razreda. Ni seje ali povezave, ki bi jo bilo treba podajati naokrog.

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

[`Query`](../../reference/navkit/database.md#query) je nespremenljiva in se izvede, ko se po njej iterira ali se od nje
zahtevajo rezultati: `where()`, `order("-field")` (začetni `-` pomeni padajoče), `limit()`, `offset()`, nato `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` ali `delete()`. Pogoji so `field=value` ali
`field__op=value` z `eq ne lt le gt ge like in`. Imena se preverijo glede na model in vsaka vrednost je parameter.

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

## Transakcije in surovi SQL

Vsak stavek se potrdi sam zase.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) jih združi več: vse ali nič, gnezdena
transakcija pa postane točka shranjevanja (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) je izhod za tisto, česar
poizvedba ne zna izraziti.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Zapisi so majhni in se izvedejo na zanki. Obsežno delo gre na nit kot vsako drugo delo z diskom
([Zanka dogodkov](02-event-loop.md)); povezava je skupna vsem nitim, `transaction()` pa drži zaklep.

## Odpiranje datoteke

[`DATABASE`](../../reference/navkit/database.md#database-1) je edini primerek.
[`open(path)`](../../reference/navkit/database.md#databaseopen) vzpostavi povezavo in pri tem ustvari datoteko; brez
argumenta odpre `:memory:`. Odpre jo samo `main()` programa: Navigator uporablja
`$XDG_STATE_HOME/navigator/navigator.db` (sicer `~/.local/state/navigator/navigator.db`), `nav --database PATH` pa
drugo datoteko za eno sejo. Model, uporabljen pred kakršnim koli `open()`, dobi podatkovno zbirko v pomnilniku.

## Spreminjanje modela: migracija

Gradnja shrani prstni odtis tabele vsakega modela. Ko se model v procesu prvič uporabi, se njegov prstni odtis
primerja s tistim, zapisanim v datoteki; le če se razlikujeta, se živa tabela pregleda in posodobi:

- manjkajoča tabela se ustvari, novo polje postane `ADD COLUMN`,
- indeksi se zavržejo in znova ustvarijo,
- spremenjen tip stolpca ali stolpec z `dropped:` tabelo na novo zgradi in pri tem prepiše vrstice,
- **stolpec, ki ga model ne omenja več, se ohrani**, da lahko starejši program še vedno uporablja novejšo datoteko.

Vsako polje ima privzeto vrednost, zato vrstice, ki jih je zapisal starejši model, ostanejo veljavne. Tabelo torej
spremenite tako, da uredite `.nml` in znova zgradite: `navml build --check` sporoči model, katerega generirana
polovica je zastarela.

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

## V testih

Navigatorjev nabor testov okoli vsakega testa odpre svežo podatkovno zbirko `:memory:`, zato nič ne doseže diska in
noben test ne vidi vrstic drugega. Test, ki potrebuje datoteko, jo odpre pod `tmp_path`; ponovno odpiranje iste poti
nadomesti ponovni zagon. Testi vtičnika dobijo enako od `navigator.testing.Sandbox` ([Testiranje](16-testing.md)).
