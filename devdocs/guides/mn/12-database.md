<!-- source: 2fab8761269f -->
# Өгөгдлийн сан

Програмын санаж байдаг, тохиргоо биш зүйлс -- түүх, хавчуурга, цонхны байрлал -- нэг SQLite файлд хадгалагдана.
Хүснэгтийг `.nml` дотор *загварын баримт бичиг* (model document) болгон зарладаг; үүсгэсэн класс нь бүх API юм.
Бүгд [`navkit.database`](../../reference/navkit/database.md) дотор байна.

## Загвар зарлах

Загвар (model) бол `.nml` үндэс нь [`Model`](../../reference/navkit/database.md#model)-ээс удамшдаг компонентын
хавтас юм:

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

- Талбарын төрлүүд: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` нь талбарыг null утгатай
  болгох боломж олгоно.
- Мөр бүр бүхэл тоон `id`-тай; талбарыг ингэж нэрлэж болохгүй.
- `unique NAME: columns` ба `index NAME: columns` нь индекс үүсгэнэ.
- `dropped: "old_column"` бол баганыг хасах цорын ганц арга.
- Загварын баримт бичиг зөвхөн эдгээр мөрийг агуулна: хүүхэд, боловсруулагч, `style:` эсвэл `keys:` байхгүй.

Түүнийг бүртгэлтэй багцын компонентын хавтаст (`navigator/models/bookmark/bookmark.nml`) байрлуулаад бүтээнэ үү:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Бүтээлт нь класс, түүний талбарууд болон `CREATE TABLE` зааврууд бүхий `bookmark_nml.py`-г бичнэ. Методууд гараар
бичсэн хагас болох `bookmark.py` дотор байна:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Асуулга

Мөрүүдийг класс дамжуулан ашиглана. Дамжуулах сесс эсвэл холболт байхгүй.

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

[`Query`](../../reference/navkit/database.md#query) нь өөрчлөгдөшгүй бөгөөд давтах эсвэл үр дүн хүсэх үед
ажилладаг: `where()`, `order("-field")` (эхэнд нь байгаа `-` нь буурах дараалал), `limit()`, `offset()`, дараа нь
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()` эсвэл `delete()`. Нөхцөлүүд нь `field=value` эсвэл
`field__op=value` бөгөөд `eq ne lt le gt ge like in`-тэй. Нэрсийг загвартай тулгаж шалгадаг бөгөөд утга бүр параметр
байдаг.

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

## Гүйлгээ ба шууд SQL

Заавар бүр өөрөө commit хийгддэг.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) нь хэд хэдэн зааврыг нэгтгэнэ:
бүгд эсвэл юу ч үгүй, дотор нь байгаа гүйлгээ savepoint болно.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) нь асуулгаар илэрхийлж
болохгүй зүйлд зориулсан гарц юм.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Бичилтүүд жижиг бөгөөд давталт дээр ажилладаг. Их хэмжээний ажил дискний бусад ажлын адил урсгал (thread) руу явна
([Үйл явдлын давталт](02-event-loop.md)); холболтыг урсгалуудын хооронд хуваалцдаг бөгөөд `transaction()` түгжээ
барьдаг.

## Файлыг нээх

[`DATABASE`](../../reference/navkit/database.md#database-1) бол цорын ганц объект юм.
[`open(path)`](../../reference/navkit/database.md#databaseopen) нь файлыг үүсгэн холбогдоно; аргументгүй бол
`:memory:`-г нээнэ. Түүнийг зөвхөн програмын `main()` нээдэг: Navigator нь
`$XDG_STATE_HOME/navigator/navigator.db`-г (эс бөгөөс `~/.local/state/navigator/navigator.db`), харин
`nav --database PATH` нь нэг сессэд өөр файлыг ашиглана. Ямар ч `open()`-оос өмнө ашигласан загвар санах ойн
өгөгдлийн сан авна.

## Загварыг өөрчлөх: шилжүүлэлт

Бүтээлт нь загвар бүрийн хүснэгтийн хурууны хээг (fingerprint) хадгалдаг. Процесс дотор загварыг анх ашиглах үед
түүний хурууны хээг файлд бүртгэгдсэнтэй харьцуулна; зөвхөн ялгаатай үед л амьд хүснэгтийг шалгаж, шинэчилнэ:

- байхгүй хүснэгтийг үүсгэж, шинэ талбар `ADD COLUMN` болно,
- индексүүдийг устгаж, дахин үүсгэнэ,
- баганын төрөл өөрчлөгдсөн эсвэл `dropped:` болсон бол мөрүүдийг хуулж хүснэгтийг дахин бүтээнэ,
- **загварт дурдагдахаа больсон баганыг хадгална**, ингэснээр хуучин програм шинэ файлыг ашиглаж чадна.

Талбар бүр анхдагч утгатай бөгөөд энэ нь хуучин загварын бичсэн мөрүүдийг хүчинтэй хэвээр байлгадаг. Иймд хүснэгтийг
өөрчлөхийн тулд `.nml`-г засаад дахин бүтээнэ үү: `navml build --check` нь үүсгэсэн хагас нь хуучирсан загварыг
мэдээлнэ.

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

## Тестэд

Navigator-ын тестийн багц тест бүрийн өмнө, хойно шинэ `:memory:` өгөгдлийн сан нээдэг тул юу ч дискэнд хүрэхгүй,
ямар ч тест өөр тестийн мөрүүдийг харахгүй. Файл хэрэгтэй тест түүнийг `tmp_path` дор нээнэ; ижил замыг дахин нээх
нь дахин эхлүүлэхийг орлоно. Плагины тестүүд ижил зүйлийг `navigator.testing.Sandbox`-оос авна
([Тестлэх](16-testing.md)).
