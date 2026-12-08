<!-- source: 2fab8761269f -->
# Пойгоҳи дода

Он чи барнома дар хотир нигоҳ медорад ва танзим нест -- таърихҳо, хатчӯбҳо, мавқеи тирезаҳо -- дар як файли SQLite
ҷой дорад. Ҷадвал ҳамчун *ҳуҷҷати модел* дар `.nml` эълон карда мешавад; синфи тавлидшуда тамоми API аст. Ҳама чиз дар
[`navkit.database`](../../reference/navkit/database.md) аст.

## Эълон кардани модел

Модел ин ҷузвдони компонентест, ки решаи `.nml`-и он [`Model`](../../reference/navkit/database.md#model)-ро васеъ
мекунад:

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

- Навъҳои майдонҳо: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` майдонро nullable (қобили
  NULL) мекунад.
- Ҳар сатр `id`-и бутун дорад; майдонро бо ин ном номидан мумкин нест.
- `unique NAME: columns` ва `index NAME: columns` индексҳо месозанд.
- `dropped: "old_column"` ягона роҳи хориҷ кардани сутун аст.
- Ҳуҷҷати модел танҳо ҳамин сатрҳоро дар бар мегирад: на фарзандон, на коркардкунандаҳо, на `style:` ва на `keys:`.

Онро дар ҷузвдони компоненти бастаи сабтшуда гузоред (`navigator/models/bookmark/bookmark.nml`) ва сохтанро иҷро
кунед:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Сохтан `bookmark_nml.py`-ро бо синф, майдонҳои он ва дастурҳои `CREATE TABLE` менависад. Методҳо дар нимаи
дастнавис, `bookmark.py`, ҷой доранд:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Дархостҳо

Бо сатрҳо тавассути синф кор карда мешавад. Сессия ё пайвасте нест, ки онро бояд ба ҳар ҷо гузаронд.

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

[`Query`](../../reference/navkit/database.md#query) тағйирнопазир аст ва вақте иҷро мешавад, ки аз он гузаранд ё
натиҷа пурсанд: `where()`, `order("-field")` (`-` дар аввал тартиби камшаванда аст), `limit()`, `offset()`, сипас
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()` ё `delete()`. Шартҳо `field=value` ё
`field__op=value` бо `eq ne lt le gt ge like in` мебошанд. Номҳо бо модел санҷида мешаванд ва ҳар қимат параметр аст.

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

## Транзаксияҳо ва SQL-и хом

Ҳар дастур худ ба худ сабт (commit) мешавад.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) якчандторо гурӯҳ мекунад: ё ҳама
ё ҳеҷ, ва транзаксияи дохилӣ нуқтаи захира (savepoint) мешавад.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) роҳи берун барои он аст, ки
дархост гуфта наметавонад.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Навиштаҳо хурданд ва дар даври ҳодисаҳо иҷро мешаванд. Кори калон мисли ҳар кори дигари диск ба ришта меравад
([Даври ҳодисаҳо](02-event-loop.md)); пайваст байни риштаҳо муштарак аст ва `transaction()` қулф нигоҳ медорад.

## Кушодани файл

[`DATABASE`](../../reference/navkit/database.md#database-1) ягона намуна аст.
[`open(path)`](../../reference/navkit/database.md#databaseopen) пайваст мешавад ва файлро месозад; бе аргумент
`:memory:`-ро мекушояд. Ба ҷуз `main()`-и барнома ҳеҷ чиз онро намекушояд: Navigator
`$XDG_STATE_HOME/navigator/navigator.db`-ро истифода мебарад (вагарна `~/.local/state/navigator/navigator.db`) ва
`nav --database PATH` барои як сессия файли дигарро. Моделе, ки пеш аз ҳар `open()` истифода шавад, пойгоҳи додаи
хотираро мегирад.

## Тағйир додани модел: миграсия

Сохтан изи ангушти (fingerprint) ҷадвали ҳар моделро нигоҳ медорад. Бори аввал, ки модел дар раванд истифода
мешавад, изи ангушти он бо изи дар файл сабтшуда муқоиса карда мешавад; танҳо вақте ки онҳо фарқ мекунанд, ҷадвали
зинда тафтиш ва ба ҳолати ҷорӣ оварда мешавад:

- ҷадвали набуда сохта мешавад, майдони нав `ADD COLUMN` мешавад,
- индексҳо хориҷ ва аз нав сохта мешаванд,
- навъи тағйирёфтаи сутун ё сутуни `dropped:` ҷадвалро бо нусхабардории сатрҳо аз нав месозад,
- **сутуне, ки модел дигар зикр намекунад, нигоҳ дошта мешавад**, то барномаи кӯҳнатар ҳанӯз файли навтарро истифода
  карда тавонад.

Ҳар майдон қимати пешфарз дорад ва ҳамин имкон медиҳад, ки сатрҳои аз ҷониби модели кӯҳнатар навишташуда дуруст
монанд. Пас барои тағйир додани ҷадвал `.nml`-ро таҳрир кунед ва аз нав созед: `navml build --check` моделеро, ки
нимаи тавлидшудааш кӯҳна шудааст, хабар медиҳад.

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

## Дар санҷишҳо

Маҷмӯи санҷишҳои Navigator дар атрофи ҳар санҷиш пойгоҳи додаи нави `:memory:`-ро мекушояд, бинобар ин ҳеҷ чиз ба
диск намерасад ва ҳеҷ санҷиш сатрҳои дигареро намебинад. Санҷише, ки файл лозим дорад, онро дар зери `tmp_path`
мекушояд; боз кушодани ҳамон роҳ ҷои аз нав оғоз кардани барномаро мегирад. Санҷишҳои плагин ҳамин чизро аз
`navigator.testing.Sandbox` мегиранд ([Санҷиш](16-testing.md)).
