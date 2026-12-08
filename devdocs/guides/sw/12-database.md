<!-- source: 2fab8761269f -->
# Hifadhidata

Kile ambacho programu hukumbuka kisicho mpangilio -- historia, alamisho, nafasi za madirisha -- huishi katika faili moja la SQLite. Jedwali hutangazwa kama *hati ya modeli* katika `.nml`; darasa lililozalishwa ndilo API nzima. Kila kitu kiko katika [`navkit.database`](../../reference/navkit/database.md).

## Kutangaza modeli

Modeli ni folda ya kijenzi ambayo mzizi wa `.nml` yake hurithi [`Model`](../../reference/navkit/database.md#model):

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

- Aina za sehemu (field): `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` hufanya sehemu iweze kuwa tupu (nullable).
- Kila safu ina `id` ya namba kamili; sehemu haiwezi kuitwa hivyo.
- `unique NAME: columns` na `index NAME: columns` huunda faharasa (indexes).
- `dropped: "old_column"` ndiyo njia pekee ya kuondoa safu wima.
- Hati ya modeli hushikilia mistari hii pekee: hakuna watoto, vishughulikiaji, `style:` wala `keys:`.

Iweke katika folda ya kijenzi ya kifurushi kilichosajiliwa (`navigator/models/bookmark/bookmark.nml`) na ujenge:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Ujenzi huandika `bookmark_nml.py` lenye darasa, sehemu zake na kauli za `CREATE TABLE`. Mbinu (methods) huwekwa katika nusu iliyoandikwa kwa mkono, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Kuuliza (query)

Safu hutumiwa kupitia darasa. Hakuna kipindi (session) wala muunganisho wa kupitisha huku na huko.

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

[`Query`](../../reference/navkit/database.md#query) haibadiliki na huendeshwa inapopitiwa (iterate) au inapoombwa matokeo: `where()`, `order("-field")` (`-` mwanzoni ni mpangilio wa kushuka), `limit()`, `offset()`, kisha `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` au `delete()`. Masharti ni `field=value` au `field__op=value` kwa `eq ne lt le gt ge like in`. Majina hukaguliwa dhidi ya modeli na kila thamani ni kigezo (parameter).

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

## Miamala na SQL ghafi

Kila kauli hujihifadhi (commit) yenyewe. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) hupanga kauli kadhaa pamoja: zote au hakuna, na muamala ulio ndani ya mwingine huwa savepoint. [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) ndiyo njia ya kutokea kwa kile ambacho query haiwezi kusema.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Uandishi ni mdogo na huendeshwa kwenye kitanzi. Kazi kubwa huenda kwenye uzi kama kazi nyingine yoyote ya diski ([Kitanzi cha matukio](02-event-loop.md)); muunganisho hushirikiwa kati ya nyuzi, na `transaction()` hushikilia kufuli.

## Kufungua faili

[`DATABASE`](../../reference/navkit/database.md#database-1) ndio mfano (instance) pekee. [`open(path)`](../../reference/navkit/database.md#databaseopen) huunganisha, likiunda faili; bila hoja hufungua `:memory:`. Hakuna kinachoifungua isipokuwa `main()` ya programu: Navigator hutumia `$XDG_STATE_HOME/navigator/navigator.db` (vinginevyo `~/.local/state/navigator/navigator.db`), na `nav --database PATH` faili lingine kwa kipindi kimoja. Modeli inayotumiwa kabla ya `open()` yoyote hupata hifadhidata ya kumbukumbu (in-memory).

## Kubadilisha modeli: uhamishaji

Ujenzi huhifadhi alama ya kidole (fingerprint) ya jedwali la kila modeli. Mara ya kwanza modeli inapotumiwa katika mchakato, alama yake hulinganishwa na ile iliyorekodiwa katika faili; ni pale tu zinapotofautiana ndipo jedwali hai huchunguzwa na kusasishwa:

- jedwali linalokosekana huundwa, sehemu mpya huwa `ADD COLUMN`,
- faharasa huondolewa na kuundwa upya,
- aina ya safu wima iliyobadilika, au iliyo na `dropped:`, hujenga jedwali upya, ikinakili safu,
- **safu wima ambayo modeli haiitaji tena huhifadhiwa**, ili programu ya zamani iweze bado kutumia faili jipya.

Kila sehemu ina chaguo-msingi, ndicho kinachoruhusu safu zilizoandikwa na modeli ya zamani kubaki halali. Kwa hiyo ili kubadilisha jedwali, hariri `.nml` na ujenge upya: `navml build --check` huripoti modeli ambayo nusu yake iliyozalishwa imepitwa na wakati.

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

## Katika majaribio

Seti ya majaribio ya Navigator hufungua hifadhidata mpya ya `:memory:` kuzunguka kila jaribio, kwa hiyo hakuna kinachofika kwenye diski na hakuna jaribio linaloona safu za jingine. Jaribio linalohitaji faili hufungua moja chini ya `tmp_path`; kufungua njia ileile tena huwakilisha kuanzisha upya. Majaribio ya programu-jalizi hupata vivyo hivyo kutoka `navigator.testing.Sandbox` ([Majaribio](16-testing.md)).
