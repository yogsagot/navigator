<!-- source: 2fab8761269f -->
# База даных

Тое, што праграма памятае і што не з’яўляецца наладай — гісторыі, закладкі, пазіцыі вокнаў, — захоўваецца ў адным
файле SQLite. Табліца аб’яўляецца як *дакумент мадэлі* ў `.nml`; згенераваны клас — гэта ўвесь API. Усё
знаходзіцца ў [`navkit.database`](../../reference/navkit/database.md).

## Аб’ява мадэлі

Мадэль — гэта тэчка кампанента, чый корань `.nml` пашырае [`Model`](../../reference/navkit/database.md#model):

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

- Тыпы палёў: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` робіць поле такім, што дапускае
  NULL.
- Кожны радок мае цэлалікавы `id`; поле не можа так называцца.
- `unique NAME: columns` і `index NAME: columns` ствараюць індэксы.
- `dropped: "old_column"` — адзіны спосаб выдаліць слупок.
- Дакумент мадэлі ўтрымлівае толькі гэтыя радкі: ніякіх даччыных элементаў, апрацоўшчыкаў, `style:` або `keys:`.

Змясціце яго ў тэчку кампанента зарэгістраванага пакета (`navigator/models/bookmark/bookmark.nml`) і зрабіце зборку:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Зборка запісвае `bookmark_nml.py` з класам, яго палямі і інструкцыямі `CREATE TABLE`. Метады месцяцца ў напісанай
уручную палове, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Запыты

З радкамі працуюць праз клас. Ніякага сеанса або злучэння, якое трэба перадаваць, няма.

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

[`Query`](../../reference/navkit/database.md#query) нязменны і выконваецца, калі па ім ітэруюць або запытваюць
вынікі: `where()`, `order("-field")` (`-` наперадзе азначае па змяншэнні), `limit()`, `offset()`, затым `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` або `delete()`. Умовы — гэта `field=value` або
`field__op=value` з `eq ne lt le gt ge like in`. Імёны правяраюцца па мадэлі, а кожнае значэнне перадаецца як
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

## Транзакцыі і сыры SQL

Кожная інструкцыя фіксуецца сама па сабе.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) аб’ядноўвае некалькі: усё або
нічога, а ўкладзеная транзакцыя становіцца кропкай захавання (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) — выхад для таго, чаго не
можа выказаць запыт.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Запісы невялікія і выконваюцца ў цыкле. Аб’ёмная праца ідзе ў паток, як і любая іншая праца з дыскам
([Цыкл падзей](02-event-loop.md)); злучэнне агульнае для ўсіх патокаў, а `transaction()` трымае блакіроўку.

## Адкрыццё файла

[`DATABASE`](../../reference/navkit/database.md#database-1) — адзіны экзэмпляр.
[`open(path)`](../../reference/navkit/database.md#databaseopen) падключаецца, ствараючы файл; без аргумента ён
адкрывае `:memory:`. Нішто, акрамя `main()` праграмы, яго не адкрывае: Navigator выкарыстоўвае
`$XDG_STATE_HOME/navigator/navigator.db` (інакш `~/.local/state/navigator/navigator.db`), а
`nav --database PATH` — іншы файл на адзін сеанс. Мадэль, якая выкарыстоўваецца да любога `open()`, атрымлівае базу
даных у памяці.

## Змена мадэлі: міграцыя

Зборка захоўвае адбітак (fingerprint) табліцы кожнай мадэлі. Калі мадэль упершыню выкарыстоўваецца ў працэсе, яе
адбітак параўноўваецца з запісаным у файле; толькі калі яны адрозніваюцца, жывая табліца аглядаецца і абнаўляецца:

- адсутная табліца ствараецца, новае поле становіцца `ADD COLUMN`,
- індэксы выдаляюцца і ствараюцца нанова,
- змена тыпу слупка або слупок з `dropped:` перабудоўвае табліцу з капіраваннем радкоў,
- **слупок, які мадэль больш не згадвае, захоўваецца**, каб старэйшая праграма магла працаваць з навейшым файлам.

Кожнае поле мае значэнне па змаўчанні, і менавіта гэта дазваляе радкам, запісаным старэйшай мадэллю, заставацца
сапраўднымі. Таму каб змяніць табліцу, адрэдагуйце `.nml` і перазбярыце: `navml build --check` паведамляе пра
мадэль, чая згенераваная палова састарэла.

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

## У тэстах

Набор тэстаў Navigator адкрывае новую базу даных `:memory:` вакол кожнага тэста, таму нічога не трапляе на дыск і
ніводны тэст не бачыць радкоў іншага. Тэст, якому патрэбны файл, адкрывае яго ў `tmp_path`; паўторнае адкрыццё таго
самага шляху замяняе перазапуск. Тэсты плагіна атрымліваюць тое самае ад `navigator.testing.Sandbox`
([Тэсціраванне](16-testing.md)).
