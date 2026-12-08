<!-- source: 2fab8761269f -->
# Danegeh

Tiştê ku sepanek tîne bîra xwe û ne mîheng e -- dîrok, nîşan, cihên paceyan -- di pelekî SQLite yê tenê de dimîne.
Tabloyek wekî *belgeya modelê* di `.nml` de tê diyarkirin; class-a çêkirî (generated) tevahiya API ye. Her tişt di
[`navkit.database`](../../reference/navkit/database.md) de ye.

## Diyarkirina modelekê

Model peldankeke pêkhateyê (component) ye ku koka wê ya `.nml`
[`Model`](../../reference/navkit/database.md#model) berfireh dike:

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

- Cureyên qadan: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` qadekê dike ku dikare vala
  (null) be.
- Her rêzek `id`-yeke hejmarî ya tam heye; qadek nikare bi vî navî were binavkirin.
- `unique NAME: columns` û `index NAME: columns` îndeksan çêdikin.
- `dropped: "old_column"` riya tenê ya rakirina stûnekê ye.
- Belgeya modelê tenê van rêzan digire: ne zarok, ne handler, ne `style:`, ne jî `keys:`.

Wê têxe peldankeke pêkhateyê ya pakêteke qeydkirî (`navigator/models/bookmark/bookmark.nml`) û ava bike:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Avakirin `bookmark_nml.py` dinivîse, bi class-ê, qadên wê û daxuyaniyên `CREATE TABLE`. Metod dikevin nîvê bi destan
nivîsandî, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Pirsîn

Rêz bi rêya class-ê tên bikaranîn. Ti danişîn an girêdan nîne ku were derbaskirin.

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

[`Query`](../../reference/navkit/database.md#query) (pirs) naguhere û dema ku tê dubarekirin an encam jê tên xwestin
dixebite: `where()`, `order("-field")` (`-`-ya pêşîn rêza daketî ye), `limit()`, `offset()`, paşê `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` an `delete()`. Merc `field=value` an `field__op=value` in, bi
`eq ne lt le gt ge like in`. Nav li hember modelê tên kontrolkirin û her nirx parametreyek e.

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

## Danûstandin û SQL-a xav

Her daxuyanî bi serê xwe tê pejirandin (commit).
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) çendan dike yek kom: hemû an
tiştek, ya hundirîn dibe savepoint.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) riya derketinê ye ji bo tiştê ku
pirsek nikare bibêje.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Nivîsandin biçûk in û li ser xelekê dixebitin. Karê girs wekî her karekî dîskê yê din diçe threadekê
([Xeleka bûyeran](02-event-loop.md)); girêdan di navbera threadan de tê parvekirin, û `transaction()` qufilekê
digire.

## Vekirina pelê

[`DATABASE`](../../reference/navkit/database.md#database-1) mînaka tenê ye.
[`open(path)`](../../reference/navkit/database.md#databaseopen) girê dide û pelê çêdike; bê argûman `:memory:`
vedike. Ji bilî `main()`-a bernameyê tiştek wê venake: Navigator
`$XDG_STATE_HOME/navigator/navigator.db` (an jî `~/.local/state/navigator/navigator.db`) bikar tîne, û
`nav --database PATH` ji bo danişînekê pelekî din. Modelek ku berî her `open()` tê bikaranîn danegeheke di bîrê de
digire.

## Guhertina modelekê: koçberî

Avakirin şopeke (fingerprint) tabloya her modelê hiltîne. Cara yekem ku modelek di pêvajoyekê de tê bikaranîn, şopa
wê bi ya ku di pelê de tomarkirî ye re tê berhevkirin; tenê dema ku ew cuda bin, tabloya zindî tê lêkolîn û tê
rojanekirin:

- tabloyeke kêm tê çêkirin, qadeke nû dibe `ADD COLUMN`,
- îndeks tên avêtin û ji nû ve tên çêkirin,
- cureyê stûnê yê guherî, an stûneke `dropped:`, tabloyê ji nû ve ava dike û rêzan kopî dike,
- **stûneke ku model êdî behsa wê nake tê parastin**, da ku bernameyeke kevntir hîn jî bikaribe pelekî nûtir bikar
  bîne.

Her qadê nirxeke pêşdanasîn heye, û ev e ku dihêle rêzên ku modeleke kevntir nivîsandine derbasdar bimînin. Ji ber
vê, ji bo guhertina tabloyekê, `.nml`-ê biguherîne û ji nû ve ava bike: `navml build --check` modeleke ku nîvê wê yê
çêkirî kevn bûye radigihîne.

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

## Di testan de

Komeleya testan a Navigator li dora her testê danegeheke `:memory:` ya nû vedike, ji ber vê tiştek nagihîje dîskê û
ti test rêzên yekî din nabîne. Testek ku pelekî dixwaze yekî di bin `tmp_path` de vedike; vekirina heman rêyê dîsa
li şûna destpêkirineke nû ye. Testên pêvekekê heman tiştî ji `navigator.testing.Sandbox` digirin
([Ceribandin](16-testing.md)).
