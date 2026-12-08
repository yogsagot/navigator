<!-- source: 2fab8761269f -->
# Маалымат базасы

Тиркеме эстеп калган, бирок жөндөө болбогон нерселер — тарыхтар, кыстармалар, терезелердин орундары — бир SQLite
файлында сакталат. Таблица `.nml` ичинде *модель документи* катары жарыяланат; түзүлгөн класс — бул бүт API.
Баары [`navkit.database`](../../reference/navkit/database.md) ичинде.

## Моделди жарыялоо

Модель — бул `.nml` тамыры [`Model`](../../reference/navkit/database.md#model) классын кеңейткен компонент папкасы:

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

- Талаалардын типтери: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` талааны NULL кабыл
  алуучу кылат.
- Ар бир саптын бүтүн сандуу `id` талаасы бар; башка талааны ушундай атоого болбойт.
- `unique NAME: columns` жана `index NAME: columns` индекстерди түзөт.
- `dropped: "old_column"` — мамычаны алып салуунун жалгыз жолу.
- Модель документинде ушул саптар гана болот: балдар, иштеткичтер, `style:` же `keys:` болбойт.

Аны катталган пакеттин компонент папкасына коюңуз (`navigator/models/bookmark/bookmark.nml`) жана куруңуз:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Куруу `bookmark_nml.py` файлын жазат, анда класс, анын талаалары жана `CREATE TABLE` операторлору бар. Методдор
кол менен жазылган жарымга, `bookmark.py` файлына жазылат:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Суроолор

Саптар класс аркылуу колдонулат. Ары-бери өткөрө турган сессия же туташуу жок.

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

[`Query`](../../reference/navkit/database.md#query) өзгөрбөйт жана итерацияланганда же натыйжасы суралганда
аткарылат: `where()`, `order("-field")` (башындагы `-` кемүү тартибин билдирет), `limit()`, `offset()`, андан кийин
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()` же `delete()`. Шарттар `field=value` же
`field__op=value` түрүндө жазылат, мында op — `eq ne lt le gt ge like in`. Аттар модель боюнча текшерилет жана ар бир
маани параметр катары берилет.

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

## Транзакциялар жана таза SQL

Ар бир оператор өзүнчө коммиттелет. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)
бир нечесин топтойт: баары же эч нерсе, ал эми ичине салынган транзакция сактоо чекитине (savepoint) айланат.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) — суроо менен айтууга мүмкүн
болбогон нерсе үчүн чыгуучу жол.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Жазуулар кичинекей жана циклде аткарылат. Көлөмдүү иш дискке тиешелүү башка иштер сыяктуу эле агымга жөнөтүлөт
([Окуялар цикли](02-event-loop.md)); туташуу агымдар арасында бөлүшүлөт, ал эми `transaction()` кулпуну кармап турат.

## Файлды ачуу

[`DATABASE`](../../reference/navkit/database.md#database-1) — жалгыз нуска.
[`open(path)`](../../reference/navkit/database.md#databaseopen) туташат жана керек болсо файлды түзөт; аргументсиз
`:memory:` ачат. Аны программанын `main()` функциясынан башка эч нерсе ачпайт: Navigator
`$XDG_STATE_HOME/navigator/navigator.db` (болбосо `~/.local/state/navigator/navigator.db`) колдонот, ал эми
`nav --database PATH` бир сессия үчүн башка файлды колдонот. Эч бир `open()` чакырылганга чейин колдонулган модель
эс тутумдагы маалымат базасын алат.

## Моделди өзгөртүү: миграция

Куруу ар бир моделдин таблицасынын манжа изин (fingerprint) сактайт. Модель процессте биринчи жолу колдонулганда,
анын манжа изи файлда жазылган манжа изи менен салыштырылат; алар айырмаланганда гана иштеп турган таблица
текшерилип, жаңыланат:

- жок таблица түзүлөт, жаңы талаа `ADD COLUMN` болот,
- индекстер өчүрүлүп, кайра түзүлөт,
- мамычанын тиби өзгөрсө же мамыча `dropped:` деп белгиленсе, таблица саптары көчүрүлүп, кайра курулат,
- **модель мындан ары атабаган мамыча сакталат**, ошондуктан эски программа жаңы файлды колдоно берет.

Ар бир талаанын демейки мааниси бар, ушунун аркасында эски модель жазган саптар жарактуу бойдон калат. Демек,
таблицаны өзгөртүү үчүн `.nml` файлын түзөтүп, кайра куруңуз: `navml build --check` түзүлгөн жарымы эскирген
моделди көрсөтөт.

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

## Тесттерде

Navigator'дун тесттер топтому ар бир тесттин айланасында жаңы `:memory:` маалымат базасын ачат, ошондуктан дискке эч
нерсе жазылбайт жана эч бир тест башка тесттин саптарын көрбөйт. Файл керек болгон тест аны `tmp_path` ичинде ачат;
ошол эле жолду кайра ачуу программаны кайра иштетүүнүн ордуна жүрөт. Плагиндин тесттери ошонун өзүн
`navigator.testing.Sandbox` аркылуу алат ([Тестирлөө](16-testing.md)).
