<!-- source: 2fab8761269f -->
# Datubāze

Tas, ko lietotne atceras un kas nav iestatījums — vēstures, grāmatzīmes, logu novietojumi —, glabājas vienā SQLite
failā. Tabulu deklarē kā *modeļa dokumentu* `.nml` failā; ģenerētā klase ir viss API.
Viss atrodas [`navkit.database`](../../reference/navkit/database.md).

## Modeļa deklarēšana

Modelis ir komponenta direktorija, kuras `.nml` sakne paplašina [`Model`](../../reference/navkit/database.md#model):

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

- Lauku tipi: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` ļauj laukam būt NULL (nullable).
- Katrai rindai ir vesela skaitļa `id`; lauku tā nosaukt nedrīkst.
- `unique NAME: columns` un `index NAME: columns` izveido indeksus.
- `dropped: "old_column"` ir vienīgais veids, kā noņemt kolonnu.
- Modeļa dokumentā ir tikai šīs rindas: nav bērnu, apstrādātāju, `style:` vai `keys:`.

Ielieciet to reģistrētas pakotnes komponenta direktorijā (`navigator/models/bookmark/bookmark.nml`) un uzbūvējiet:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Būvēšana uzraksta `bookmark_nml.py` ar klasi, tās laukiem un `CREATE TABLE` priekšrakstiem. Metodes iet ar roku
rakstītajā pusē, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Vaicājumi

Rindas lieto caur klasi. Nav ne sesijas, ne savienojuma, kas būtu jānodod apkārt.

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

[`Query`](../../reference/navkit/database.md#query) ir nemainīgs un izpildās, kad to iterē vai prasa rezultātus:
`where()`, `order("-field")` (sākuma `-` nozīmē dilstoši), `limit()`, `offset()`, tad `all()`, `first()`,
`count()`, `exists()`, `values()`, `update()` vai `delete()`. Nosacījumi ir `field=value` vai `field__op=value` ar
`eq ne lt le gt ge like in`. Nosaukumi tiek pārbaudīti pret modeli, un katra vērtība ir parametrs.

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

## Transakcijas un tīrs SQL

Katrs priekšraksts tiek apstiprināts (commit) atsevišķi.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) sagrupē vairākus: visu vai neko,
un ligzdota transakcija kļūst par saglabāšanas punktu (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) ir izeja tam, ko vaicājums
nevar pateikt.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Rakstīšanas ir nelielas un izpildās ciklā. Lielapjoma darbs iet uz pavedienu, tāpat kā jebkurš cits darbs ar disku
([Notikumu cikls](02-event-loop.md)); savienojums ir kopīgs visiem pavedieniem, un `transaction()` tur slēdzeni.

## Faila atvēršana

[`DATABASE`](../../reference/navkit/database.md#database-1) ir vienīgā instance.
[`open(path)`](../../reference/navkit/database.md#databaseopen) pieslēdzas, izveidojot failu; bez argumenta tā atver
`:memory:`. To neatver nekas cits kā programmas `main()`: Navigator lieto
`$XDG_STATE_HOME/navigator/navigator.db` (citādi `~/.local/state/navigator/navigator.db`), un
`nav --database PATH` — citu failu vienai sesijai. Modelis, ko lieto pirms jebkura `open()`, saņem datubāzi atmiņā.

## Modeļa maiņa: migrācija

Būvēšana saglabā katra modeļa tabulas pirkstu nospiedumu. Pirmo reizi, kad modelis tiek lietots procesā, tā pirkstu
nospiedumu salīdzina ar failā ierakstīto; tikai tad, ja tie atšķiras, dzīvā tabula tiek izpētīta un atjaunināta:

- trūkstoša tabula tiek izveidota, jauns lauks kļūst par `ADD COLUMN`,
- indeksi tiek izmesti un izveidoti no jauna,
- mainīts kolonnas tips vai `dropped:` kolonna pārbūvē tabulu, kopējot rindas,
- **kolonna, ko modelis vairs nemin, tiek paturēta**, lai vecāka programma joprojām varētu lietot jaunāku failu.

Katram laukam ir noklusējums, un tieši tas ļauj vecāka modeļa rakstītajām rindām palikt derīgām. Tāpēc, lai mainītu
tabulu, rediģējiet `.nml` un būvējiet no jauna: `navml build --check` ziņo par modeli, kura ģenerētā puse ir
novecojusi.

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

## Testos

Navigator testu komplekts ap katru testu atver jaunu `:memory:` datubāzi, tāpēc nekas nenonāk uz diska un neviens
tests neredz cita rindas. Tests, kam vajag failu, to atver zem `tmp_path`; tā paša ceļa atkārtota atvēršana aizstāj
restartu. Spraudņa testi to pašu iegūst no `navigator.testing.Sandbox` ([Testēšana](16-testing.md)).
