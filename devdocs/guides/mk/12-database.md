<!-- source: 2fab8761269f -->
# Базата на податоци

Она што апликацијата го памети, а не е поставка -- историите, обележувачите, положбите на прозорците -- живее во
една SQLite датотека. Табелата се декларира како *документ на модел* во `.nml`; генерираната класа е целиот API.
Сè е во [`navkit.database`](../../reference/navkit/database.md).

## Декларирање модел

Моделот е папка на компонента чиј корен во `.nml` го проширува [`Model`](../../reference/navkit/database.md#model):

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

- Типови на полиња: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` го прави полето да
  дозволува NULL.
- Секој ред има целоброен `id`; ниедно поле не може да се вика така.
- `unique NAME: columns` и `index NAME: columns` создаваат индекси.
- `dropped: "old_column"` е единствениот начин да се отстрани колона.
- Документот на модел ги содржи само овие редови: без деца, ракувачи, `style:` или `keys:`.

Ставете го во папка на компонента на регистриран пакет (`navigator/models/bookmark/bookmark.nml`) и изградете:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Градењето ја запишува `bookmark_nml.py` со класата, нејзините полиња и наредбите `CREATE TABLE`. Методите одат во
рачно напишаната половина, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Барања

Редовите се користат преку класата. Нема сесија или конекција што треба да се пренесува наоколу.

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

[`Query`](../../reference/navkit/database.md#query) е непроменлив и се извршува кога се итерира или кога ќе му се
побараат резултати: `where()`, `order("-field")` (почетна `-` значи опаѓачки), `limit()`, `offset()`, а потоа
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()` или `delete()`. Условите се `field=value` или
`field__op=value` со `eq ne lt le gt ge like in`. Имињата се проверуваат според моделот и секоја вредност е
параметар.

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

## Трансакции и необработен SQL

Секоја наредба се потврдува (commit) сама по себе.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) групира неколку: сè или ништо, а
вгнездената станува точка на зачувување (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) е излезот за она што барањето не
може да го искаже.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Запишувањата се мали и се извршуваат на циклусот. Масовната работа оди на нишка како и секоја друга работа со дискот
([Циклусот на настани](02-event-loop.md)); конекцијата е заедничка за нишките, а `transaction()` држи брава.

## Отворање на датотеката

[`DATABASE`](../../reference/navkit/database.md#database-1) е единствената инстанца.
[`open(path)`](../../reference/navkit/database.md#databaseopen) се поврзува и ја создава датотеката; без аргумент
отвора `:memory:`. Ништо не ја отвора освен `main()` на програмата: Navigator користи
`$XDG_STATE_HOME/navigator/navigator.db` (инаку `~/.local/state/navigator/navigator.db`), а
`nav --database PATH` друга датотека за една сесија. Модел што се користи пред кој било `open()` добива база на
податоци во меморијата.

## Менување модел: миграција

Градењето зачувува отпечаток (fingerprint) од табелата на секој модел. Првиот пат кога моделот ќе се користи во еден
процес, неговиот отпечаток се споредува со оној запишан во датотеката; само кога се разликуваат, живата табела се
испитува и се доведува до тековна состојба:

- табелата што недостига се создава, ново поле станува `ADD COLUMN`,
- индексите се бришат и се создаваат повторно,
- променет тип на колона, или колона со `dropped:`, ја изградува табелата одново, копирајќи ги редовите,
- **колона што моделот повеќе не ја спомнува се задржува**, па постара програма сè уште може да користи понова
  датотека.

Секое поле има основна вредност, и тоа е она што им дозволува на редовите запишани од постар модел да останат
валидни. Значи, за да смените табела, уредете го `.nml` и изградете повторно: `navml build --check` пријавува модел
чија генерирана половина е застарена.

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

## Во тестови

Тестовите на Navigator отвораат свежа база на податоци `:memory:` околу секој тест, па ништо не стигнува до дискот и
ниеден тест не ги гледа редовите на друг. Тест на кој му треба датотека отвора една под `tmp_path`; повторното
отворање на истата патека го заменува рестартирањето. Тестовите на приклучокот го добиваат истото од
`navigator.testing.Sandbox` ([Тестирање](16-testing.md)).
