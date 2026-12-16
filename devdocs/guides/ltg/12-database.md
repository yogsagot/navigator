<!-- source: 2fab8761269f -->
# Datubaze

Tys, kū lītuotne atguodoj i kas nav īstatejums -- vāsturis, gruomotzeimis, lūgu vītys --, dzeivoj vīnā SQLite failā. Tabula teik deklarāta kai *modeļa dokuments* `.nml`; ģenerātuo klase ir vyss API. Vyss atsarūn [`navkit.database`](../../reference/navkit/database.md).

## Modeļa deklarēšona

Modelis ir komponenta direktoreja, kuruos `.nml` sakne paplašynoj [`Model`](../../reference/navkit/database.md#model):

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

- Lauku tipi: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` padora lauku par nullējamu.
- Kotrai rindai ir vasals skaitlis `id`; lauku navar tai saukt.
- `unique NAME: columns` i `index NAME: columns` izveidoj indeksus.
- `dropped: "old_column"` ir vīneigais veids, kai nūjimt kolonu.
- Modeļa dokumentā ir viņ itys rindys: nikaidu bārnu, apstruoduotuoju, `style:` voi `keys:`.

Īlicit jū registrātys pakotnis komponenta direktorejā (`navigator/models/bookmark/bookmark.nml`) i izbyuvejit:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Byuvēšona īroksta `bookmark_nml.py` ar klasi, juos laukim i `CREATE TABLE` komandom. Metodis īt ar rūku raksteituo pusē, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Vaicuojumi

Rindys lītoj caur klasi. Nav nikaidys sesejis voi savīnuojuma, kū nūdūt tuoļuok.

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

[`Query`](../../reference/navkit/database.md#query) ir namaineigs i teik izpyldeits, kod pa jū iterej voi prosa rezultatus: `where()`, `order("-field")` (`-` suokumā nūzeimoj dylstūšu seceibu), `limit()`, `offset()`, tod `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` voi `delete()`. Nūsacejumi ir `field=value` voi `field__op=value` ar `eq ne lt le gt ge like in`. Nūsaukumi teik puorbaudeiti pret modeli, i kotra vierteiba ir parametrs.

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

## Transakcejis i teirs SQL

Kotra komanda pati sevi apstyprynoj (commit). [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) grupej vairuokys: vyss voi nikas, īlykta transakceja palīk par saglobuošonys punktu (savepoint). [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) ir izeja tam, kū vaicuojums navar pasaceit.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Īraksteišonys ir mozys i teik izpyldeitys ciklā. Lels dorbs īt iz pavadīni kai kurs kotrs cyts dorbs ar disku ([Nūtykumu cikls](02-event-loop.md)); savīnuojums ir kūpeigs vysim pavadīnim, i `transaction()` tur slāgu.

## Faila attaiseišona

[`DATABASE`](../../reference/navkit/database.md#database-1) ir vīneiguo instance. [`open(path)`](../../reference/navkit/database.md#databaseopen) savīnojās, izveidojūt failu; bez argumenta tys attaisa `:memory:`. Juo attaisa viņ programys `main()`: Navigator lītoj `$XDG_STATE_HOME/navigator/navigator.db` (cytaižuok `~/.local/state/navigator/navigator.db`), i `nav --database PATH` cytu failu vīnai sesejai. Modelis, kū lītoj pyrma kaida `open()`, dabon datubazi atmiņā.

## Modeļa maiņa: migraceja

Byuvēšona saglobuoj kotra modeļa tabulys nūspīdumu (fingerprint). Pyrmū reizi, kod modeli lītoj procesā, juo nūspīdums teik saleidzynuots ar tū, kas īraksteits failā; viņ tod, kod tī atsaškir, dzeivuo tabula teik puorbaudeita i padareita aktuala:

- tryukstūša tabula teik izveiduota, jauns lauks palīk par `ADD COLUMN`,
- indeksi teik nūdzāsti i izveiduoti nu jauna,
- maineits kolonys tips voi kolona ar `dropped:` puorbyuvej tabulu, kopejūt rindys,
- **kolona, kuru modelis vairs napīmin, teik paturāta**, tai ka vacuoka programa var lītuot jaunuoku failu.

Kotram laukam ir nūklusiejuma vierteiba, i tys ir tys, kas lauj vacuoka modeļa raksteitom rindom palikt dereigom. Tuodēļ, kab maineitu tabulu, maineit `.nml` i byuvejit nu jauna: `navml build --check` pazeņoj par modeli, kura ģenerātuo puse ir nūvacuojuse.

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

## Testūs

Navigator testu komplekts ap kotru testu attaisa jaunu `:memory:` datubazi, tai ka nikas nanūīt da diska i nivīns tests naradz cyta testa rindu. Tests, kuram vajag faila, attaisa jū zam `tmp_path`; tuo poša ceļa attaiseišona vēļreiz atvītoj puorstartiešonu. Spraudņa testi dabon tū pošu nu `navigator.testing.Sandbox` ([Testēšona](16-testing.md)).
