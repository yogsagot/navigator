<!-- source: 2fab8761269f -->
# База данных

То, что приложение запоминает помимо параметров, — истории, закладки, положения окон — хранится в одном файле
SQLite. Таблица объявляется как *документ модели* в `.nml`; сгенерированный класс и есть весь API.
Всё находится в [`navkit.database`](../../reference/navkit/database.md).

## Объявление модели

Модель — это каталог компонента, корень `.nml` которого расширяет [`Model`](../../reference/navkit/database.md#model):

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

- Типы полей: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` делает поле допускающим NULL.
- У каждой строки есть целочисленный `id`; поле не может так называться.
- `unique NAME: columns` и `index NAME: columns` создают индексы.
- `dropped: "old_column"` — единственный способ удалить столбец.
- Документ модели содержит только эти строки: никаких дочерних элементов, обработчиков, `style:` или `keys:`.

Поместите его в каталог компонента зарегистрированного пакета (`navigator/models/bookmark/bookmark.nml`) и выполните
сборку:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Сборка записывает `bookmark_nml.py` с классом, его полями и операторами `CREATE TABLE`. Методы размещаются в
написанной вручную половине, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Запросы

Строки используются через класс. Нет ни сеанса, ни соединения, которые нужно передавать.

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

[`Query`](../../reference/navkit/database.md#query) неизменяем и выполняется, когда его перебирают или запрашивают
результаты: `where()`, `order("-field")` (ведущий `-` означает убывание), `limit()`, `offset()`, затем `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` или `delete()`. Условия записываются как `field=value` или
`field__op=value` с `eq ne lt le gt ge like in`. Имена проверяются по модели, и каждое значение передаётся как
параметр.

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

## Транзакции и чистый SQL

Каждый оператор фиксируется сам по себе.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) объединяет несколько: всё или
ничего, а вложенная транзакция становится точкой сохранения.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) — выход для того, что запрос
выразить не может.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Записи невелики и выполняются в цикле событий. Массовая работа уходит в поток, как и любая другая работа с диском
([Цикл событий](02-event-loop.md)); соединение общее для всех потоков, а `transaction()` удерживает блокировку.

## Открытие файла

[`DATABASE`](../../reference/navkit/database.md#database-1) — единственный экземпляр.
[`open(path)`](../../reference/navkit/database.md#databaseopen) подключается, создавая файл; без аргумента открывает
`:memory:`. Открывает базу данных только `main()` программы: Navigator использует
`$XDG_STATE_HOME/navigator/navigator.db` (иначе `~/.local/state/navigator/navigator.db`), а
`nav --database PATH` — другой файл на один сеанс. Модель, использованная до какого-либо `open()`, получает базу
данных в памяти.

## Изменение модели: миграция

Сборка сохраняет отпечаток таблицы каждой модели. Когда модель впервые используется в процессе, её отпечаток
сравнивается с записанным в файле; только если они различаются, действующая таблица изучается и приводится в
актуальное состояние:

- отсутствующая таблица создаётся, новое поле становится `ADD COLUMN`,
- индексы удаляются и создаются заново,
- изменённый тип столбца или столбец из `dropped:` перестраивает таблицу с копированием строк,
- **столбец, который модель больше не упоминает, сохраняется**, чтобы более старая программа могла по-прежнему
  работать с более новым файлом.

У каждого поля есть значение по умолчанию — благодаря этому строки, записанные более старой моделью, остаются
допустимыми. Поэтому, чтобы изменить таблицу, отредактируйте `.nml` и пересоберите: `navml build --check` сообщает
о модели, сгенерированная половина которой устарела.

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

## В тестах

Набор тестов Navigator открывает свежую базу данных `:memory:` вокруг каждого теста, поэтому ничего не попадает на
диск и ни один тест не видит строк другого. Тест, которому нужен файл, открывает его в `tmp_path`; повторное открытие
того же пути заменяет перезапуск. Тесты плагина получают то же самое от `navigator.testing.Sandbox`
([Тестирование](16-testing.md)).
