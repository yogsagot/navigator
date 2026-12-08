<!-- source: 2fab8761269f -->
# Datu-basea

Aplikazio batek gogoratzen duen eta ezarpena ez dena -- historiak, laster-markak, leihoen kokapenak -- SQLite fitxategi bakar batean dago. Taula bat *eredu-dokumentu* gisa deklaratzen da `.nml` fitxategian; sortutako klasea da API osoa. Dena [`navkit.database`](../../reference/navkit/database.md) moduluan dago.

## Eredu bat deklaratzea

Eredu bat osagai-karpeta bat da, zeinaren `.nml` erroak [`Model`](../../reference/navkit/database.md#model) hedatzen duen:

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

- Eremu-motak: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` jarrita, eremuak NULL onartzen du.
- Errenkada orok `id` zenbaki oso bat du; eremu batek ezin du izen hori izan.
- `unique NAME: columns` eta `index NAME: columns` lerroek indizeak sortzen dituzte.
- `dropped: "old_column"` da zutabe bat kentzeko modu bakarra.
- Eredu-dokumentu batek lerro hauek bakarrik ditu: ez haurrik, ez kudeatzailerik, ez `style:` edo `keys:` lerrorik.

Jarri erregistratutako pakete bateko osagai-karpeta batean (`navigator/models/bookmark/bookmark.nml`) eta eraiki:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Eraikitzeak `bookmark_nml.py` idazten du, klasearekin, haren eremuekin eta `CREATE TABLE` sententziekin. Metodoak eskuz idatzitako erdian doaz, `bookmark.py` fitxategian:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Kontsultak egitea

Errenkadak klasearen bidez erabiltzen dira. Ez dago saio edo konexiorik batetik bestera pasatu beharrik.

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

[`Query`](../../reference/navkit/database.md#query) bat aldaezina da, eta iteratzen denean edo emaitzak eskatzen zaizkionean exekutatzen da: `where()`, `order("-field")` (hasierako `-` batek beheranzko ordena adierazten du), `limit()`, `offset()`, eta gero `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` edo `delete()`. Baldintzak `field=value` edo `field__op=value` dira, `eq ne lt le gt ge like in` eragileekin. Izenak ereduaren aurka egiaztatzen dira, eta balio oro parametro bat da.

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

## Transakzioak eta SQL gordina

Sententzia bakoitza bere kabuz baieztatzen da (commit). [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) metodoak hainbat biltzen ditu: dena ala ezer ez, eta habiaratutako bat gordetze-puntu (savepoint) bihurtzen da. [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) da kontsulta batek adierazi ezin duenerako irtenbidea.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Idazketak txikiak dira eta begiztan exekutatzen dira. Lan handiak hari batera doaz, beste edozein disko-lan bezala ([Gertaera-begizta](02-event-loop.md)); konexioa harien artean partekatzen da, eta `transaction()` metodoak blokeo bat eusten du.

## Fitxategia irekitzea

[`DATABASE`](../../reference/navkit/database.md#database-1) da instantzia bakarra. [`open(path)`](../../reference/navkit/database.md#databaseopen) metodoak konektatzen du, fitxategia sortuz; argumenturik gabe `:memory:` irekitzen du. Programaren `main()` funtzioak bakarrik irekitzen du: Navigatorrek `$XDG_STATE_HOME/navigator/navigator.db` erabiltzen du (bestela `~/.local/state/navigator/navigator.db`), eta `nav --database PATH` aginduak beste fitxategi bat saio baterako. `open()` baino lehen erabilitako eredu batek memoriako datu-base bat jasotzen du.

## Eredu bat aldatzea: migrazioa

Eraikitzeak eredu bakoitzaren taularen hatz-marka bat gordetzen du. Prozesu batean eredu bat lehen aldiz erabiltzen denean, haren hatz-marka fitxategian erregistratutakoarekin alderatzen da; bi horiek desberdinak direnean bakarrik aztertzen da taula bizia eta eguneratzen da:

- falta den taula bat sortu egiten da, eta eremu berri bat `ADD COLUMN` bihurtzen da,
- indizeak ezabatu eta berriro sortzen dira,
- zutabe baten mota aldatzeak, edo `dropped:` batek, taula berreraikitzen du, errenkadak kopiatuz,
- **ereduak aipatzen ez duen zutabe bat mantendu egiten da**, programa zaharrago batek fitxategi berriagoa erabili ahal izan dezan.

Eremu orok balio lehenetsi bat du, eta horri esker eredu zaharrago batek idatzitako errenkadek baliozkoak izaten jarraitzen dute. Beraz, taula bat aldatzeko, editatu `.nml` fitxategia eta eraiki berriro: `navml build --check` aginduak sortutako erdia zaharkituta duen eredu baten berri ematen du.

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

## Probetan

Navigatorren proba-multzoak `:memory:` datu-base berri bat irekitzen du proba bakoitzaren inguruan; beraz, ezer ez da diskora iristen eta proba batek ez ditu beste baten errenkadak ikusten. Fitxategi bat behar duen proba batek `tmp_path` azpian irekitzen du bat; bide bera berriro irekitzeak berrabiarazte bat ordezkatzen du. Osagarri baten probek gauza bera lortzen dute `navigator.testing.Sandbox` klasetik ([Probak](16-testing.md)).
