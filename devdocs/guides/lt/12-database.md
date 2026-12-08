<!-- source: 2fab8761269f -->
# Duomenų bazė

Tai, ką programa įsimena ir kas nėra nustatymas -- istorijos, žymelės, langų padėtys, -- gyvena viename SQLite faile.
Lentelė deklaruojama kaip *modelio dokumentas* `.nml` faile; sugeneruota klasė ir yra visa API.
Viskas yra [`navkit.database`](../../reference/navkit/database.md).

## Modelio deklaravimas

Modelis yra komponento katalogas, kurio `.nml` šaknis išplečia [`Model`](../../reference/navkit/database.md#model):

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

- Laukų tipai: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` leidžia laukui turėti NULL.
- Kiekviena eilutė turi sveikojo skaičiaus `id`; jokio lauko taip pavadinti negalima.
- `unique NAME: columns` ir `index NAME: columns` sukuria indeksus.
- `dropped: "old_column"` yra vienintelis būdas pašalinti stulpelį.
- Modelio dokumente yra tik šios eilutės: jokių vaikų, apdorojimo funkcijų, `style:` ar `keys:`.

Padėkite jį į registruoto paketo komponento katalogą (`navigator/models/bookmark/bookmark.nml`) ir sugeneruokite kodą:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Generavimas įrašo `bookmark_nml.py` su klase, jos laukais ir `CREATE TABLE` sakiniais. Metodai rašomi į ranka
rašytą pusę, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Užklausos

Eilutės naudojamos per klasę. Nėra jokios sesijos ar ryšio, kurį reikėtų perdavinėti.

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

[`Query`](../../reference/navkit/database.md#query) yra nekintama ir vykdoma, kai per ją iteruojama arba prašoma
rezultatų: `where()`, `order("-field")` (priekyje esantis `-` reiškia mažėjančia tvarka), `limit()`, `offset()`, o
tada `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` arba `delete()`. Sąlygos yra `field=value` arba
`field__op=value` su `eq ne lt le gt ge like in`. Vardai tikrinami pagal modelį, o kiekviena reikšmė yra parametras.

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

## Transakcijos ir grynasis SQL

Kiekvienas sakinys patvirtinamas (commit) atskirai.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) sugrupuoja kelis: viskas arba
nieko, o įdėtinė transakcija tampa išsaugojimo tašku (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) yra išeitis tam, ko užklausa
negali išreikšti.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Įrašymai maži ir vykdomi cikle. Didelis darbas, kaip ir bet koks kitas darbas su disku, keliauja į giją
([Įvykių ciklas](02-event-loop.md)); ryšys bendras visoms gijoms, o `transaction()` laiko užraktą.

## Failo atvėrimas

[`DATABASE`](../../reference/navkit/database.md#database-1) yra vienintelis egzempliorius.
[`open(path)`](../../reference/navkit/database.md#databaseopen) prisijungia ir sukuria failą; be argumento atveria
`:memory:`. Jį atveria tik programos `main()`: Navigator naudoja `$XDG_STATE_HOME/navigator/navigator.db` (kitaip
`~/.local/state/navigator/navigator.db`), o `nav --database PATH` -- kitą failą vienai sesijai. Modelis, panaudotas
prieš bet kokį `open()`, gauna duomenų bazę atmintyje.

## Modelio keitimas: migracija

Generavimas išsaugo kiekvieno modelio lentelės kontrolinį atspaudą (fingerprint). Pirmą kartą procese panaudojus
modelį, jo atspaudas palyginamas su faile įrašytuoju; tik jiems skiriantis gyva lentelė ištiriama ir atnaujinama:

- trūkstama lentelė sukuriama, naujas laukas tampa `ADD COLUMN`,
- indeksai pašalinami ir sukuriami iš naujo,
- pakeitus stulpelio tipą arba pažymėjus jį `dropped:`, lentelė perkuriama, nukopijuojant eilutes,
- **stulpelis, kurio modelis nebemini, paliekamas**, kad senesnė programa vis dar galėtų naudoti naujesnį failą.

Kiekvienas laukas turi numatytąją reikšmę, todėl senesnio modelio įrašytos eilutės lieka galiojančios. Taigi, norėdami
pakeisti lentelę, redaguokite `.nml` ir sugeneruokite iš naujo: `navml build --check` praneša apie modelį, kurio
sugeneruota pusė pasenusi.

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

## Testuose

Navigator testų rinkinys prieš kiekvieną testą atveria naują `:memory:` duomenų bazę, todėl niekas nepasiekia disko ir
joks testas nemato kito testo eilučių. Testas, kuriam reikia failo, atveria jį po `tmp_path`; tą patį kelią atvėrus
dar kartą imituojamas paleidimas iš naujo. Papildinio testai tą patį gauna iš `navigator.testing.Sandbox`
([Testavimas](16-testing.md)).
