<!-- source: 2fab8761269f -->
# Дерекқор

Қолданба есте сақтайтын, бірақ баптау болып табылмайтын нәрсенің бәрі -- тарихтар, бетбелгілер, терезелердің
орындары -- бір SQLite файлында сақталады. Кесте `.nml` ішінде *модель құжаты* ретінде жарияланады; генерацияланған
класс -- бүкіл API. Барлығы [`navkit.database`](../../reference/navkit/database.md) ішінде.

## Модельді жариялау

Модель -- `.nml` түбірі [`Model`](../../reference/navkit/database.md#model) класын кеңейтетін компонент бумасы:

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

- Өріс типтері: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` өрісті nullable етеді.
- Әр жолдың бүтін сан `id` бағаны бар; өрісті олай атауға болмайды.
- `unique NAME: columns` және `index NAME: columns` индекстер жасайды.
- `dropped: "old_column"` -- бағанды алып тастаудың жалғыз жолы.
- Модель құжатында тек осы жолдар болады: ішкі элементтер, өңдеуіштер, `style:` немесе `keys:` болмайды.

Оны тіркелген пакеттің компонент бумасына (`navigator/models/bookmark/bookmark.nml`) салып, құрастырыңыз:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Құрастыру класты, оның өрістерін және `CREATE TABLE` сөйлемдерін қамтитын `bookmark_nml.py` файлын жазады. Әдістер
қолмен жазылған жартысына, `bookmark.py` файлына жазылады:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Сұраулар

Жолдармен класс арқылы жұмыс істейді. Айналымға жіберетін сессия немесе қосылым жоқ.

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

[`Query`](../../reference/navkit/database.md#query) өзгермейді және итерацияланғанда немесе нәтижелері сұралғанда
орындалады: `where()`, `order("-field")` (алдындағы `-` кему ретін білдіреді), `limit()`, `offset()`, сосын `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` немесе `delete()`. Шарттар -- `field=value` немесе
`field__op=value`, мұнда op: `eq ne lt le gt ge like in`. Атаулар модель бойынша тексеріледі, ал әр мән параметр
ретінде беріледі.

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

## Транзакциялар және таза SQL

Әр сөйлем өзі жеке commit жасайды.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) бірнешеуін топтайды: бәрі немесе
ештеңе, ал ішкі транзакция savepoint болады.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) -- сұрау айта алмайтын нәрсе
үшін шығатын жол.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Жазулар шағын және циклде орындалады. Көлемді жұмыс дискідегі кез келген басқа жұмыс сияқты ағынға жіберіледі
([Оқиғалар циклі](02-event-loop.md)); қосылым ағындар арасында ортақ, ал `transaction()` құлыпты ұстап тұрады.

## Файлды ашу

[`DATABASE`](../../reference/navkit/database.md#database-1) -- жалғыз дана.
[`open(path)`](../../reference/navkit/database.md#databaseopen) қосылады, қажет болса файлды жасайды; аргументсіз ол
`:memory:` ашады. Оны бағдарламаның `main()` функциясынан басқа ештеңе ашпайды: Navigator
`$XDG_STATE_HOME/navigator/navigator.db` (әйтпесе `~/.local/state/navigator/navigator.db`) файлын пайдаланады, ал
`nav --database PATH` бір сессияға басқа файлды береді. Ешбір `open()` шақырылмай тұрып пайдаланылған модель жадтағы
дерекқорды алады.

## Модельді өзгерту: миграция

Құрастыру әр модель кестесінің саусақ ізін (fingerprint) сақтайды. Модель процесте бірінші рет пайдаланылғанда оның
саусақ ізі файлда жазылғанмен салыстырылады; тек олар әртүрлі болғанда ғана тірі кесте зерттеліп, жаңартылады:

- жоқ кесте жасалады, жаңа өріс `ADD COLUMN` болады,
- индекстер жойылып, қайта жасалады,
- бағанның өзгерген типі немесе `dropped:` бағаны жолдарды көшіріп, кестені қайта құрады,
- **модель енді атамайтын баған сақталады**, сондықтан ескі бағдарлама жаңа файлды әлі де пайдалана алады.

Әр өрістің әдепкі мәні бар, ескі модель жазған жолдар осының арқасында жарамды болып қалады. Сондықтан кестені
өзгерту үшін `.nml` файлын өңдеп, қайта құрастырыңыз: `navml build --check` генерацияланған жартысы ескірген модель
туралы хабарлайды.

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

Navigator-дың тесттер жиынтығы әр тесттің айналасында жаңа `:memory:` дерекқорын ашады, сондықтан дискіге ештеңе
жетпейді және ешбір тест басқа тесттің жолдарын көрмейді. Файл қажет тест оны `tmp_path` астында ашады; сол жолды
қайта ашу қайта іске қосуды алмастырады. Плагиннің тесттері дәл осыны `navigator.testing.Sandbox` арқылы алады
([Тестілеу](16-testing.md)).
