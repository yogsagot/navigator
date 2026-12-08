<!-- source: 2fab8761269f -->
# Gagnagrunnurinn

Það sem forrit man og er ekki stilling -- ferlar, bókamerki, staðsetningar glugga -- býr í einni SQLite-skrá. Tafla
er skilgreind sem *líkanskjal* (model document) í `.nml`; myndaði klasinn er allt forritaskilið.
Allt er í [`navkit.database`](../../reference/navkit/database.md).

## Að skilgreina líkan

Líkan er íhlutamappa þar sem rót `.nml`-skrárinnar erfir frá [`Model`](../../reference/navkit/database.md#model):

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

- Gerðir reita: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` leyfir tómgildi (null) í reit.
- Hver röð hefur heiltölu `id`; enginn reitur má heita það.
- `unique NAME: columns` og `index NAME: columns` búa til vísa (indexes).
- `dropped: "old_column"` er eina leiðin til að fjarlægja dálk.
- Líkanskjal inniheldur aðeins þessar línur: engin börn, meðhöndlara, `style:` né `keys:`.

Settu það í íhlutamöppu skráðs pakka (`navigator/models/bookmark/bookmark.nml`) og byggðu:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Byggingin skrifar `bookmark_nml.py` með klasanum, reitum hans og `CREATE TABLE`-skipununum. Aðferðir fara í
handskrifaða helminginn, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Fyrirspurnir

Raðir eru notaðar í gegnum klasann. Það er engin seta (session) eða tenging til að senda á milli.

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

[`Query`](../../reference/navkit/database.md#query) er óbreytanleg og keyrir þegar ítrað er yfir hana eða beðið um
niðurstöður: `where()`, `order("-field")` (`-` fremst þýðir lækkandi röð), `limit()`, `offset()`, og síðan `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` eða `delete()`. Skilyrði eru `field=value` eða
`field__op=value` með `eq ne lt le gt ge like in`. Nöfn eru borin saman við líkanið og hvert gildi er færibreyta.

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

## Færslur og hrátt SQL

Hver skipun er staðfest (commit) ein og sér.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) hópar nokkrar saman: allt eða
ekkert, og hreiðruð færsla verður vistunarpunktur (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) er leiðin út fyrir það sem
fyrirspurn getur ekki tjáð.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Skrif eru smá og keyra á lykkjunni. Fjöldavinnsla fer á þráð eins og öll önnur diskvinnsla
([Atburðalykkjan](02-event-loop.md)); tengingunni er deilt milli þráða og `transaction()` heldur lás.

## Að opna skrána

[`DATABASE`](../../reference/navkit/database.md#database-1) er eina tilvikið.
[`open(path)`](../../reference/navkit/database.md#databaseopen) tengist og býr skrána til; án viðfangs opnar kallið
`:memory:`. Ekkert opnar gagnagrunninn nema `main()` forritsins: Navigator notar `$XDG_STATE_HOME/navigator/navigator.db`
(annars `~/.local/state/navigator/navigator.db`), og `nav --database PATH` aðra skrá fyrir eina setu. Líkan sem er
notað áður en nokkurt `open()` hefur verið kallað fær gagnagrunn í minni.

## Að breyta líkani: flutningur

Byggingin geymir fingrafar af töflu hvers líkans. Í fyrsta sinn sem líkan er notað í ferli er fingrafar þess borið
saman við það sem skráð er í skránni; aðeins ef þau eru ólík er lifandi taflan skoðuð og uppfærð:

- tafla sem vantar er búin til, nýr reitur verður `ADD COLUMN`,
- vísum er eytt og þeir búnir til aftur,
- breytt dálkgerð, eða dálkur merktur `dropped:`, endurbyggir töfluna og afritar raðirnar,
- **dálki sem líkanið nefnir ekki lengur er haldið**, svo eldra forrit geti enn notað nýrri skrá.

Hver reitur hefur sjálfgefið gildi, og það er það sem lætur raðir sem eldra líkan skrifaði haldast gildar. Til að
breyta töflu skaltu því breyta `.nml`-skránni og byggja aftur: `navml build --check` tilkynnir líkan þar sem myndaði
helmingurinn er úreltur.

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

## Í prófunum

Prófanasafn Navigator opnar nýjan `:memory:`-gagnagrunn utan um hverja prófun, svo ekkert berst á diskinn og engin
prófun sér raðir annarrar. Prófun sem þarf skrá opnar hana undir `tmp_path`; að opna sömu slóð aftur kemur í stað
endurræsingar. Prófanir viðbótar fá það sama frá `navigator.testing.Sandbox` ([Prófanir](16-testing.md)).
