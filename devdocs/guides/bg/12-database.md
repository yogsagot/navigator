<!-- source: 2fab8761269f -->
# База данни

Това, което приложението помни и което не е настройка -- истории, отметки, позиции на прозорци, -- живее в един
файл на SQLite. Таблицата се декларира като *документ на модел* в `.nml`; генерираният клас е целият API.
Всичко е в [`navkit.database`](../../reference/navkit/database.md).

## Деклариране на модел

Моделът е папка на компонент, чийто корен в `.nml` разширява
[`Model`](../../reference/navkit/database.md#model):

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

- Типове на полетата: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` прави полето допускащо
  NULL.
- Всеки ред има целочислен `id`; поле не може да се казва така.
- `unique NAME: columns` и `index NAME: columns` създават индекси.
- `dropped: "old_column"` е единственият начин да се премахне колона.
- Документът на модел съдържа само тези редове: без деца, обработчици, `style:` или `keys:`.

Сложете го в папка на компонент на регистриран пакет (`navigator/models/bookmark/bookmark.nml`) и изградете:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Изграждането записва `bookmark_nml.py` с класа, полетата му и командите `CREATE TABLE`. Методите отиват в ръчно
написаната половина, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Заявки

Редовете се използват чрез класа. Няма сесия или връзка, която да се предава насам-натам.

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

[`Query`](../../reference/navkit/database.md#query) е неизменяем и се изпълнява, когато бъде обходен или когато се
поискат резултати: `where()`, `order("-field")` (водещ `-` означава низходящ ред), `limit()`, `offset()`, след това
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()` или `delete()`. Условията са `field=value` или
`field__op=value` с `eq ne lt le gt ge like in`. Имената се проверяват спрямо модела и всяка стойност е параметър.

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

## Транзакции и чист SQL

Всяка команда се потвърждава (commit) сама. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)
групира няколко: всичко или нищо, като вложената става точка на запис (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) е изходът за това, което една
заявка не може да изрази.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Записите са малки и се изпълняват в цикъла. Масовата работа отива в нишка като всяка друга работа с диска
([Цикълът на събитията](02-event-loop.md)); връзката се споделя между нишките, а `transaction()` държи заключване.

## Отваряне на файла

[`DATABASE`](../../reference/navkit/database.md#database-1) е единствената инстанция.
[`open(path)`](../../reference/navkit/database.md#databaseopen) се свързва, като създава файла; без аргумент отваря
`:memory:`. Никой не го отваря освен `main()` на програмата: Navigator използва
`$XDG_STATE_HOME/navigator/navigator.db` (иначе `~/.local/state/navigator/navigator.db`), а
`nav --database PATH` -- друг файл за една сесия. Модел, използван преди каквото и да е `open()`, получава база данни
в паметта.

## Промяна на модел: миграция

Изграждането съхранява отпечатък (fingerprint) на таблицата на всеки модел. Първия път, когато моделът се използва в
процес, отпечатъкът му се сравнява със записания във файла; само когато се различават, живата таблица се проверява и
се привежда в актуален вид:

- липсваща таблица се създава, ново поле става `ADD COLUMN`,
- индексите се премахват и създават наново,
- промененият тип на колона или колона с `dropped:` преизгражда таблицата, като копира редовете,
- **колона, която моделът вече не споменава, се запазва**, така че по-стара програма все още може да използва
  по-нов файл.

Всяко поле има стойност по подразбиране и това позволява редовете, записани от по-стар модел, да останат валидни.
Затова, за да промените таблица, редактирайте `.nml` и изградете отново: `navml build --check` съобщава за модел,
чиято генерирана половина е остаряла.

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

## В тестовете

Наборът тестове на Navigator отваря нова база данни `:memory:` около всеки тест, така че нищо не стига до диска и
никой тест не вижда редовете на друг. Тест, на който му трябва файл, отваря такъв под `tmp_path`; повторното
отваряне на същия път замества рестартиране. Тестовете на плъгин получават същото от `navigator.testing.Sandbox`
([Тестване](16-testing.md)).
