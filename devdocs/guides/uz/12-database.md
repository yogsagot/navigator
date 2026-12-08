<!-- source: 2fab8761269f -->
# Maʼlumotlar bazasi

Ilova eslab qoladigan, lekin sozlama boʻlmagan narsalar -- tarixlar, xatchoʻplar, oyna oʻrinlari -- bitta SQLite
faylida saqlanadi. Jadval `.nml` da *model hujjati* sifatida eʼlon qilinadi; generatsiya qilingan sinf -- butun
API. Hammasi [`navkit.database`](../../reference/navkit/database.md) da.

## Modelni eʼlon qilish

Model -- bu `.nml` ildizi [`Model`](../../reference/navkit/database.md#model) ni kengaytiradigan komponent
katalogi:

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

- Maydon turlari: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` maydonni nullable
  (NULL boʻlishi mumkin) qiladi.
- Har bir qatorda butun sonli `id` bor; maydonni shunday nomlab boʻlmaydi.
- `unique NAME: columns` va `index NAME: columns` indekslar yaratadi.
- `dropped: "old_column"` -- ustunni olib tashlashning yagona yoʻli.
- Model hujjatida faqat shu qatorlar boʻladi: bolalar, ishlovchilar, `style:` yoki `keys:` boʻlmaydi.

Uni roʻyxatdan oʻtgan paketning komponent katalogiga joylang (`navigator/models/bookmark/bookmark.nml`) va build
qiling:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Build sinf, uning maydonlari va `CREATE TABLE` operatorlari bilan `bookmark_nml.py` ni yozadi. Metodlar qoʻlda
yozilgan yarmiga, `bookmark.py` ga yoziladi:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Soʻrovlar

Qatorlardan sinf orqali foydalaniladi. Uzatib yuriladigan sessiya yoki ulanish yoʻq.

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

[`Query`](../../reference/navkit/database.md#query) oʻzgarmas va u iteratsiya qilinganda yoki natijalar
soʻralganda bajariladi: `where()`, `order("-field")` (boshidagi `-` kamayish tartibini bildiradi), `limit()`,
`offset()`, soʻng `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` yoki `delete()`. Shartlar --
`field=value` yoki `field__op=value`, bunda `eq ne lt le gt ge like in`. Nomlar model boʻyicha tekshiriladi va
har bir qiymat parametr sifatida uzatiladi.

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

## Tranzaksiyalar va xom SQL

Har bir operator oʻzi alohida commit qilinadi.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) bir nechtasini guruhlaydi: yo
hammasi, yo hech biri; ichma-ich tranzaksiya savepoint ga aylanadi.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) -- soʻrov ifodalay olmaydigan
narsa uchun chiqish yoʻli.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Yozuvlar kichik va sikl ustida bajariladi. Katta hajmdagi ish, diskdagi boshqa har qanday ish kabi, oqimga
yuboriladi ([Hodisalar sikli](02-event-loop.md)); ulanish oqimlar oʻrtasida umumiy va `transaction()` qulfni ushlab
turadi.

## Faylni ochish

[`DATABASE`](../../reference/navkit/database.md#database-1) -- yagona nusxa.
[`open(path)`](../../reference/navkit/database.md#databaseopen) ulanadi va faylni yaratadi; argumentsiz u
`:memory:` ni ochadi. Uni dasturning `main()` idan boshqa hech narsa ochmaydi: Navigator
`$XDG_STATE_HOME/navigator/navigator.db` dan (boʻlmasa `~/.local/state/navigator/navigator.db` dan) foydalanadi,
`nav --database PATH` esa bitta seans uchun boshqa faylni oladi. Hech qanday `open()` dan oldin ishlatilgan model
xotiradagi maʼlumotlar bazasini oladi.

## Modelni oʻzgartirish: migratsiya

Build har bir model jadvalining barmoq izini (fingerprint) saqlaydi. Model jarayonda birinchi marta ishlatilganda
uning barmoq izi fayldagi yozib qoʻyilgani bilan solishtiriladi; faqat ular farq qilgandagina jonli jadval
tekshiriladi va yangilanadi:

- yetishmayotgan jadval yaratiladi, yangi maydon `ADD COLUMN` ga aylanadi,
- indekslar oʻchirilib, qayta yaratiladi,
- ustun turi oʻzgarsa yoki u `dropped:` boʻlsa, jadval qatorlari koʻchirilgan holda qayta quriladi,
- **model endi tilga olmaydigan ustun saqlab qolinadi**, shunda eskiroq dastur yangiroq fayldan foydalana oladi.

Har bir maydonning sukut qiymati bor, eskiroq model yozgan qatorlar yaroqli boʻlib qolishiga aynan shu imkon
beradi. Shunday qilib, jadvalni oʻzgartirish uchun `.nml` ni tahrirlang va qayta build qiling:
`navml build --check` generatsiya qilingan yarmi eskirgan modelni xabar qiladi.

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

## Testlarda

Navigator test toʻplami har bir test atrofida yangi `:memory:` maʼlumotlar bazasini ochadi, shuning uchun hech
narsa diskka yetib bormaydi va hech bir test boshqasining qatorlarini koʻrmaydi. Faylga muhtoj test uni
`tmp_path` ostida ochadi; oʻsha yoʻlni yana ochish qayta ishga tushirish oʻrnini bosadi. Plagin testlari xuddi
shuni `navigator.testing.Sandbox` dan oladi ([Testlash](16-testing.md)).
