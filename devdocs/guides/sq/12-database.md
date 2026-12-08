<!-- source: 2fab8761269f -->
# Baza e të dhënave

Ajo që një aplikacion mban mend dhe që nuk është cilësim -- historikët, faqerojtësit, pozicionet e dritareve -- ruhet
në një skedar të vetëm SQLite. Një tabelë deklarohet si *dokument modeli* në `.nml`; klasa e gjeneruar është e gjithë
API-ja. Gjithçka ndodhet në [`navkit.database`](../../reference/navkit/database.md).

## Deklarimi i një modeli

Një model është një dosje komponenti, rrënja `.nml` e së cilës zgjeron [`Model`](../../reference/navkit/database.md#model):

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

- Llojet e fushave: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` e bën një fushë të pranojë
  NULL.
- Çdo rresht ka një `id` të plotë; asnjë fushë nuk mund të quhet kështu.
- `unique NAME: columns` dhe `index NAME: columns` krijojnë indekse.
- `dropped: "old_column"` është mënyra e vetme për të hequr një kolonë.
- Një dokument modeli mban vetëm këto rreshta: pa fëmijë, trajtues, `style:` apo `keys:`.

Vendoseni në një dosje komponenti të një pakete të regjistruar (`navigator/models/bookmark/bookmark.nml`) dhe ndërtoni:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Ndërtimi shkruan `bookmark_nml.py` me klasën, fushat e saj dhe deklaratat `CREATE TABLE`. Metodat shkojnë në gjysmën
e shkruar me dorë, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Pyetësorët

Rreshtat përdoren përmes klasës. Nuk ka sesion apo lidhje që duhet përcjellë përreth.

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

Një [`Query`](../../reference/navkit/database.md#query) është i pandryshueshëm dhe ekzekutohet kur iterohet ose kur i
kërkohen rezultate: `where()`, `order("-field")` (një `-` në fillim është renditje zbritëse), `limit()`, `offset()`,
pastaj `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` ose `delete()`. Kushtet janë `field=value`
ose `field__op=value` me `eq ne lt le gt ge like in`. Emrat kontrollohen kundrejt modelit dhe çdo vlerë është
parametër.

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

## Transaksionet dhe SQL-ja e drejtpërdrejtë

Çdo deklaratë kryhet (commit) më vete.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) grupon disa: të gjitha ose asnjë,
dhe një transaksion i përfshirë brenda një tjetri bëhet savepoint.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) është rruga e daljes për atë që
një pyetësor nuk mund ta shprehë.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Shkrimet janë të vogla dhe ekzekutohen në cikël. Puna masive shkon në një fill ekzekutimi (thread), si çdo punë tjetër
me diskun ([Cikli i ngjarjeve](02-event-loop.md)); lidhja ndahet mes fijeve, dhe `transaction()` mban një bllokim
(lock).

## Hapja e skedarit

[`DATABASE`](../../reference/navkit/database.md#database-1) është instanca e vetme.
[`open(path)`](../../reference/navkit/database.md#databaseopen) lidhet, duke krijuar skedarin; pa argument hap
`:memory:`. Asgjë nuk e hap përveç `main()` të programit: Navigator përdor
`$XDG_STATE_HOME/navigator/navigator.db` (përndryshe `~/.local/state/navigator/navigator.db`), dhe
`nav --database PATH` një skedar tjetër për një seancë. Një model i përdorur para çdo `open()` merr një bazë të dhënash
në memorie.

## Ndryshimi i një modeli: migrimi

Ndërtimi ruan një gjurmë (fingerprint) të tabelës së çdo modeli. Herën e parë që një model përdoret në një proces,
gjurma e tij krahasohet me atë të regjistruar në skedar; vetëm kur ato ndryshojnë, tabela reale shqyrtohet dhe
përditësohet:

- një tabelë që mungon krijohet, një fushë e re bëhet `ADD COLUMN`,
- indekset hiqen dhe krijohen sërish,
- një lloj kolone i ndryshuar, ose një kolonë `dropped:`, e rindërton tabelën, duke kopjuar rreshtat,
- **një kolonë që modeli nuk e përmend më ruhet**, që një program më i vjetër të mund ta përdorë ende një skedar më të
  ri.

Çdo fushë ka një parazgjedhje, dhe kjo i lejon rreshtat e shkruar nga një model më i vjetër të mbeten të vlefshëm. Pra,
për të ndryshuar një tabelë, redaktoni `.nml` dhe rindërtoni: `navml build --check` raporton një model, gjysma e
gjeneruar e të cilit është e vjetëruar.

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

## Në teste

Suita e testeve të Navigator hap një bazë të dhënash të re `:memory:` rreth çdo testi, kështu që asgjë nuk arrin në
disk dhe asnjë test nuk i sheh rreshtat e një tjetri. Një test që ka nevojë për një skedar hap një të tillë nën
`tmp_path`; hapja sërish e të njëjtit shteg zëvendëson një rinisje. Testet e një shtojce marrin të njëjtën gjë nga
`navigator.testing.Sandbox` ([Testimi](16-testing.md)).
