<!-- source: 2fab8761269f -->
# База даних

Те, що застосунок пам'ятає і що не є налаштуванням, — історії, закладки, положення вікон — зберігається в одному файлі SQLite. Таблиця оголошується як *документ моделі* в `.nml`; згенерований клас — це весь API. Усе це міститься в [`navkit.database`](../../reference/navkit/database.md).

## Оголошення моделі

Модель — це каталог компонента, корінь `.nml` якого розширює [`Model`](../../reference/navkit/database.md#model):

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

- Типи полів: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` робить поле таким, що допускає NULL.
- Кожен рядок має цілочисловий `id`; поле не може так називатися.
- `unique NAME: columns` і `index NAME: columns` створюють індекси.
- `dropped: "old_column"` — єдиний спосіб видалити стовпець.
- Документ моделі містить лише ці рядки: жодних дочірніх елементів, обробників, `style:` чи `keys:`.

Покладіть його в каталог компонента зареєстрованого пакета (`navigator/models/bookmark/bookmark.nml`) і зберіть:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Збирання записує `bookmark_nml.py` з класом, його полями та інструкціями `CREATE TABLE`. Методи пишуть у написаній вручну половині, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Запити

З рядками працюють через клас. Немає сесії чи з'єднання, які треба передавати.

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

[`Query`](../../reference/navkit/database.md#query) незмінний і виконується, коли його перебирають або просять результати: `where()`, `order("-field")` (`-` на початку — спадний порядок), `limit()`, `offset()`, потім `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` або `delete()`. Умови мають вигляд `field=value` або `field__op=value` з `eq ne lt le gt ge like in`. Імена перевіряються за моделлю, а кожне значення передається як параметр.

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

## Транзакції та сирий SQL

Кожна інструкція фіксується сама собою. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) об'єднує кілька: усе або нічого, а вкладена транзакція стає точкою збереження (savepoint). [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) — вихід для того, чого запит висловити не може.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Записи невеликі й виконуються в циклі. Масова робота йде в потік, як і будь-яка інша робота з диском ([Цикл подій](02-event-loop.md)); з'єднання спільне для всіх потоків, а `transaction()` утримує блокування.

## Відкриття файлу

[`DATABASE`](../../reference/navkit/database.md#database-1) — єдиний екземпляр. [`open(path)`](../../reference/navkit/database.md#databaseopen) під'єднується, створюючи файл; без аргументу відкриває `:memory:`. Ніщо, крім `main()` програми, її не відкриває: Navigator використовує `$XDG_STATE_HOME/navigator/navigator.db` (інакше `~/.local/state/navigator/navigator.db`), а `nav --database PATH` — інший файл на один сеанс. Модель, використана до будь-якого `open()`, отримує базу даних у пам'яті.

## Зміна моделі: міграція

Збирання зберігає відбиток таблиці кожної моделі. Коли модель уперше використовується в процесі, її відбиток порівнюється із записаним у файлі; лише коли вони різняться, живу таблицю досліджують і оновлюють:

- відсутня таблиця створюється, нове поле стає `ADD COLUMN`,
- індекси видаляються й створюються заново,
- змінений тип стовпця або стовпець із `dropped:` перебудовує таблицю, копіюючи рядки,
- **стовпець, якого модель більше не згадує, зберігається**, щоб старіша програма могла й далі користуватися новішим файлом.

Кожне поле має типове значення, і саме це дозволяє рядкам, записаним старішою моделлю, лишатися дійсними. Тож щоб змінити таблицю, відредагуйте `.nml` і перезберіть: `navml build --check` повідомляє про модель, чия згенерована половина застаріла.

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

## У тестах

Набір тестів Navigator відкриває свіжу базу даних `:memory:` навколо кожного тесту, тож ніщо не потрапляє на диск і жоден тест не бачить рядків іншого. Тест, якому потрібен файл, відкриває його під `tmp_path`; повторне відкриття того самого шляху імітує перезапуск. Тести плагіна отримують те саме від `navigator.testing.Sandbox` ([Тестування](16-testing.md)).
