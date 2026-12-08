<!-- source: 2fab8761269f -->
# Andmebaas

See, mida rakendus mäletab ja mis pole säte -- ajalood, järjehoidjad, akende asukohad --, asub ühes SQLite'i failis.
Tabel deklareeritakse `.nml`-is *mudelidokumendina*; genereeritud klass ongi kogu API.
Kõik on moodulis [`navkit.database`](../../reference/navkit/database.md).

## Mudeli deklareerimine

Mudel on komponendikataloog, mille `.nml` juur laiendab klassi [`Model`](../../reference/navkit/database.md#model):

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

- Väljade tüübid: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` teeb välja nullitavaks.
- Igal real on täisarvuline `id`; ühtki välja ei tohi nii nimetada.
- `unique NAME: columns` ja `index NAME: columns` loovad indeksid.
- `dropped: "old_column"` on ainus viis veergu eemaldada.
- Mudelidokument sisaldab ainult neid ridu: ei lapsi, käsitlejaid, `style:` ega `keys:`.

Pange see registreeritud paketi komponendikataloogi (`navigator/models/bookmark/bookmark.nml`) ja ehitage:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Ehitamine kirjutab faili `bookmark_nml.py` klassi, selle väljade ja `CREATE TABLE` lausetega. Meetodid lähevad
käsitsi kirjutatud poolde, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Päringud

Ridu kasutatakse klassi kaudu. Pole seanssi ega ühendust, mida edasi anda.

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

[`Query`](../../reference/navkit/database.md#query) on muutumatu ja käivitub, kui seda itereeritakse või sellelt
tulemusi küsitakse: `where()`, `order("-field")` (eesolev `-` tähendab kahanevat järjestust), `limit()`, `offset()`,
seejärel `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` või `delete()`. Tingimused on kujul
`field=value` või `field__op=value`, kus op on üks järgmistest: `eq ne lt le gt ge like in`. Nimesid kontrollitakse
mudeli järgi ja iga väärtus on parameeter.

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

## Transaktsioonid ja toores SQL

Iga lause kinnitatakse (commit) eraldi.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) rühmitab mitu: kõik või mitte
midagi, kusjuures pesastatud transaktsioonist saab salvestuspunkt (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) on väljapääs selle jaoks, mida
päring öelda ei suuda.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Kirjutused on väikesed ja käivad tsüklil. Mahukas töö läheb lõimele nagu iga muu kettatöö
([Sündmustsükkel](02-event-loop.md)); ühendust jagavad kõik lõimed ja `transaction()` hoiab lukku.

## Faili avamine

[`DATABASE`](../../reference/navkit/database.md#database-1) on ainus isend.
[`open(path)`](../../reference/navkit/database.md#databaseopen) loob ühenduse ja vajaduse korral faili; ilma
argumendita avab see `:memory:`. Seda ei ava miski peale programmi `main()`: Navigator kasutab faili
`$XDG_STATE_HOME/navigator/navigator.db` (muidu `~/.local/state/navigator/navigator.db`) ja
`nav --database PATH` ühe seansi jaoks teist faili. Mudel, mida kasutatakse enne ühtki `open()`-i, saab mälusisese
andmebaasi.

## Mudeli muutmine: migratsioon

Ehitamine salvestab iga mudeli tabeli sõrmejälje. Kui mudelit protsessis esimest korda kasutatakse, võrreldakse selle
sõrmejälge failis salvestatuga; ainult kui need erinevad, uuritakse elavat tabelit ja viiakse see ajakohaseks:

- puuduv tabel luuakse, uus väli muutub `ADD COLUMN`-iks,
- indeksid kustutatakse ja luuakse uuesti,
- muudetud veerutüüp või `dropped:`-veerg ehitab tabeli uuesti üles, kopeerides read,
- **veerg, mida mudel enam ei maini, jäetakse alles**, et vanem programm saaks uuemat faili ikka kasutada.

Igal väljal on vaikeväärtus ja just see laseb vanema mudeli kirjutatud ridadel kehtima jääda. Seega tabeli
muutmiseks muutke `.nml`-i ja ehitage uuesti: `navml build --check` teatab mudelist, mille genereeritud pool on
aegunud.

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

## Testides

Navigatori testikomplekt avab iga testi ümber värske `:memory:`-andmebaasi, nii et midagi ei jõua kettale ja ükski
test ei näe teise ridu. Test, mis vajab faili, avab selle `tmp_path` all; sama tee uuesti avamine asendab
taaskäivitust. Plugina testid saavad sama `navigator.testing.Sandbox`-ist ([Testimine](16-testing.md)).
