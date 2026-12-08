<!-- source: 2fab8761269f -->
# Maglumat bazasy

Programmanyň sazlama bolmadyk ýatda saklaýan zatlary -- taryhlar, bellikler, penjireleriň ýerleri -- bir SQLite
faýlynda saklanýar. Tablisa `.nml`-de *model resminamasy* hökmünde yglan edilýär; döredilen klas bütin API-dir.
Hemme zat [`navkit.database`](../../reference/navkit/database.md)-da.

## Modeli yglan etmek

Model `.nml` kökü [`Model`](../../reference/navkit/database.md#model)-i giňeldýän komponent bukjasydyr:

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

- Meýdan görnüşleri: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` meýdany boş bolup
  bilýän (nullable) edýär.
- Her setiriň bitin sanly `id`-si bar; meýdana şeýle at berip bolmaýar.
- `unique NAME: columns` we `index NAME: columns` indeksleri döredýär.
- `dropped: "old_column"` sütüni aýyrmagyň ýeke-täk ýoludyr.
- Model resminamasy diňe şu setirleri saklaýar: çagalar, işleýjiler, `style:` ýa-da `keys:` ýok.

Ony hasaba alnan paketiň komponent bukjasyna goýuň (`navigator/models/bookmark/bookmark.nml`) we guruň:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Gurluş klasy, onuň meýdanlaryny we `CREATE TABLE` beýannamalaryny saklaýan `bookmark_nml.py`-ni ýazýar. Metodlar
el bilen ýazylan ýarymda, `bookmark.py`-de bolýar:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Sorag bermek

Setirler klasyň üsti bilen ulanylýar. Geçirmeli sessiýa ýa-da birikme ýok.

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

[`Query`](../../reference/navkit/database.md#query) üýtgewsizdir we gaýtalananda ýa-da netijeler soralanda işleýär:
`where()`, `order("-field")` (başdaky `-` kemelýän tertip), `limit()`, `offset()`, soňra `all()`, `first()`,
`count()`, `exists()`, `values()`, `update()` ýa-da `delete()`. Şertler `field=value` ýa-da `field__op=value`
görnüşinde, `eq ne lt le gt ge like in` bilen. Atlar model boýunça barlanýar we her baha parametrdir.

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

## Tranzaksiýalar we göni SQL

Her beýannama özbaşdak tassyklanýar (commit). [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)
birnäçesini toparlaýar: ýa hemmesi, ýa hiç biri, içki tranzaksiýa bolsa saklanyş nokady (savepoint) bolýar.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) soragyň aýdyp bilmeýän zady
üçin çykalgadyr.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Ýazgylar kiçi we siklde işleýär. Köpçülikleýin iş beýleki islendik disk işi ýaly akyma geçirilýär
([Wakalar sikli](02-event-loop.md)); birikme akymlaryň arasynda paýlaşylýar, `transaction()` bolsa gulp saklaýar.

## Faýly açmak

[`DATABASE`](../../reference/navkit/database.md#database-1) ýeke-täk nusgadyr.
[`open(path)`](../../reference/navkit/database.md#databaseopen) faýly döredip, oňa birikýär; argumentsiz ol
`:memory:`-ni açýar. Ony programmanyň `main()`-inden başga hiç zat açmaýar: Navigator
`$XDG_STATE_HOME/navigator/navigator.db`-ni (ýogsa `~/.local/state/navigator/navigator.db`-ni) ulanýar,
`nav --database PATH` bolsa bir sessiýa üçin başga faýly. Islendik `open()`-dan öň ulanylan model ýatdaky maglumat
bazasyny alýar.

## Modeli üýtgetmek: migrasiýa

Gurluş her modeliň tablisasynyň barmak yzyny (fingerprint) saklaýar. Model prosesde ilkinji gezek ulanylanda onuň
barmak yzy faýlda ýazylan bilen deňeşdirilýär; diňe olar tapawutlansa, işjeň tablisa barlanýar we täzelenýär:

- ýok tablisa döredilýär, täze meýdan `ADD COLUMN` bolýar,
- indeksler aýrylýar we täzeden döredilýär,
- sütüniň üýtgän görnüşi ýa-da `dropped:` sütün setirleri göçürip, tablisany täzeden gurýar,
- **modeliň indi agzamaýan sütüni saklanýar**, şonuň üçin köne programma täzeräk faýly ulanyp bilýär.

Her meýdanyň bellenen bahasy bar, köne modeliň ýazan setirleriniň dogry galmagyna şu ýol açýar. Şonuň üçin
tablisany üýtgetmek üçin `.nml`-i düzediň we täzeden guruň: `navml build --check` döredilen ýarymy köneren modeli
habar berýär.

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

## Testlerde

Navigator-yň test toplumy her testiň daşyndan täze `:memory:` maglumat bazasyny açýar, şonuň üçin hiç zat diske
ýetmeýär we hiç bir test beýlekiniň setirlerini görmeýär. Faýl gerek bolan test ony `tmp_path`-yň aşagynda açýar;
şol bir ýoly ýene açmak täzeden başlamagyň ornuny tutýar. Plaginiň testleri hem şony
`navigator.testing.Sandbox`-dan alýar ([Test etmek](16-testing.md)).
