<!-- source: 2fab8761269f -->
# База података

Оно што апликација памти, а што није подешавање -- историје, обележивачи, положаји прозора -- живи у једној SQLite
датотеци. Табела се декларише као *документ модела* у `.nml`; генерисана класа је цео API. Све се налази у
[`navkit.database`](../../reference/navkit/database.md).

## Декларисање модела

Модел је фасцикла компоненте чији корен у `.nml` проширује [`Model`](../../reference/navkit/database.md#model):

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

- Типови поља: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` чини поље nullable (може бити
  NULL).
- Сваки ред има целобројни `id`; поље не сме тако да се зове.
- `unique NAME: columns` и `index NAME: columns` праве индексе.
- `dropped: "old_column"` је једини начин да се уклони колона.
- Документ модела садржи само ове редове: без деце, руковалаца, `style:` или `keys:`.

Ставите га у фасциклу компоненте регистрованог пакета (`navigator/models/bookmark/bookmark.nml`) и изградите:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Изградња пише `bookmark_nml.py` са класом, њеним пољима и наредбама `CREATE TABLE`. Методе иду у ручно писану
половину, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Упити

Редовима се приступа преко класе. Нема сесије ни везе коју треба прослеђивати.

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

[`Query`](../../reference/navkit/database.md#query) је непроменљив и извршава се када се кроз њега итерира или када
се затраже резултати: `where()`, `order("-field")` (водећи `-` значи опадајуће), `limit()`, `offset()`, па затим
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()` или `delete()`. Услови су `field=value` или
`field__op=value` са `eq ne lt le gt ge like in`. Имена се проверавају према моделу, а свака вредност је параметар.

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

## Трансакције и сирови SQL

Свака наредба се сама потврђује (commit).
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) групише неколико њих: све или ништа,
а угњеждена трансакција постаје тачка чувања (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) је излаз за оно што упит не може
да изрази.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Уписи су мали и извршавају се на петљи. Масовни посао иде на нит као и сваки други рад са диском
([Петља догађаја](02-event-loop.md)); веза се дели између нити, а `transaction()` држи закључавање.

## Отварање датотеке

[`DATABASE`](../../reference/navkit/database.md#database-1) је једина инстанца.
[`open(path)`](../../reference/navkit/database.md#databaseopen) се повезује и прави датотеку; без аргумента отвара
`:memory:`. Ништа је не отвара осим `main()` програма: Navigator користи
`$XDG_STATE_HOME/navigator/navigator.db` (иначе `~/.local/state/navigator/navigator.db`), а
`nav --database PATH` другу датотеку за једну сесију. Модел употребљен пре икаквог `open()` добија базу у меморији.

## Мењање модела: миграција

Изградња чува отисак (fingerprint) табеле сваког модела. Први пут када се модел употреби у процесу, његов отисак се
пореди са оним записаним у датотеци; само када се разликују, жива табела се испитује и доводи у ажурно стање:

- табела која недостаје се прави, ново поље постаје `ADD COLUMN`,
- индекси се бришу и праве поново,
- промењен тип колоне, или колона из `dropped:`, поново гради табелу, копирајући редове,
- **колона коју модел више не помиње се задржава**, да би старији програм и даље могао да користи новију датотеку.

Свако поље има подразумевану вредност, и то је оно што омогућава да редови које је уписао старији модел остану
исправни. Дакле, да бисте променили табелу, измените `.nml` и поново изградите: `navml build --check` пријављује
модел чија је генерисана половина застарела.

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

## У тестовима

Navigator-ов скуп тестова отвара свежу `:memory:` базу око сваког теста, тако да ништа не стиже на диск и ниједан
тест не види редове другог. Тест коме је потребна датотека отвара је унутар `tmp_path`; поновно отварање исте путање
замењује поновно покретање. Тестови прикључка добијају исто од `navigator.testing.Sandbox` ([Тестирање](16-testing.md)).
