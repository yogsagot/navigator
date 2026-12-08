<!-- source: 2fab8761269f -->
# ڈیٹا بیس

ایپلیکیشن جو کچھ یاد رکھتی ہے اور جو ترتیب نہیں ہے -- تاریخچے، بک مارکس، ونڈوز کی جگہیں -- وہ ایک SQLite فائل میں رہتا ہے۔ جدول کو `.nml` میں ایک *ماڈل دستاویز* کے طور پر ڈکلیئر کیا جاتا ہے؛ جنریٹ شدہ کلاس ہی پوری API ہے۔ سب کچھ [`navkit.database`](../../reference/navkit/database.md) میں ہے۔

## ماڈل ڈکلیئر کرنا

ماڈل ایک کمپوننٹ ڈائریکٹری ہے جس کی `.nml` جڑ [`Model`](../../reference/navkit/database.md#model) کو توسیع دیتی ہے:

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

- فیلڈ کی اقسام: `str`، `int`، `float`، `bool`، `bytes`، `datetime`، `Path`۔ `| None` فیلڈ کو nullable بناتا ہے۔
- ہر قطار کی ایک عدد صحیح `id` ہوتی ہے؛ کسی فیلڈ کا یہ نام نہیں ہو سکتا۔
- `unique NAME: columns` اور `index NAME: columns` انڈیکس بناتے ہیں۔
- کالم ہٹانے کا واحد طریقہ `dropped: "old_column"` ہے۔
- ماڈل دستاویز میں صرف یہی لائنیں ہوتی ہیں: کوئی بچے، ہینڈلرز، `style:` یا `keys:` نہیں۔

اسے کسی رجسٹر شدہ پیکیج کی کمپوننٹ ڈائریکٹری میں رکھیں (`navigator/models/bookmark/bookmark.nml`) اور بلڈ کریں:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

بلڈ `bookmark_nml.py` لکھتا ہے جس میں کلاس، اس کے فیلڈز اور `CREATE TABLE` اسٹیٹمنٹس ہوتی ہیں۔ میتھڈز ہاتھ سے لکھے گئے نصف، `bookmark.py`، میں جاتے ہیں:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## کوئری کرنا

قطاریں کلاس کے ذریعے استعمال ہوتی ہیں۔ ادھر ادھر بھیجنے کے لیے کوئی سیشن یا کنکشن نہیں۔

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

[`Query`](../../reference/navkit/database.md#query) ناقابلِ تبدیل ہے اور اس وقت چلتی ہے جب اس پر iterate کیا جائے یا نتائج مانگے جائیں: `where()`، `order("-field")` (شروع میں `-` کا مطلب نزولی ترتیب)، `limit()`، `offset()`، پھر `all()`، `first()`، `count()`، `exists()`، `values()`، `update()` یا `delete()`۔ شرطیں `field=value` یا `field__op=value` ہیں، `eq ne lt le gt ge like in` کے ساتھ۔ نام ماڈل کے خلاف جانچے جاتے ہیں اور ہر ویلیو ایک پیرامیٹر ہے۔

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

## ٹرانزیکشنز اور خام SQL

ہر اسٹیٹمنٹ خود کمٹ ہوتی ہے۔ [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) کئی کو اکٹھا کرتا ہے: سب یا کچھ نہیں، اور اندر والی ٹرانزیکشن ایک savepoint بن جاتی ہے۔ [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) اس کے لیے راستہ ہے جو کوئری نہیں کہہ سکتی۔

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

لکھنے کے کام چھوٹے ہیں اور لوپ پر چلتے ہیں۔ بڑا کام کسی بھی دوسرے ڈسک کے کام کی طرح تھریڈ پر جاتا ہے ([ایونٹ لوپ](02-event-loop.md))؛ کنکشن تھریڈز کے درمیان مشترک ہے، اور `transaction()` ایک لاک رکھتا ہے۔

## فائل کھولنا

[`DATABASE`](../../reference/navkit/database.md#database-1) واحد انسٹینس ہے۔ [`open(path)`](../../reference/navkit/database.md#databaseopen) فائل بناتے ہوئے کنیکٹ کرتا ہے؛ آرگیومنٹ کے بغیر یہ `:memory:` کھولتا ہے۔ پروگرام کے `main()` کے سوا کوئی اسے نہیں کھولتا: Navigator `$XDG_STATE_HOME/navigator/navigator.db` (ورنہ `~/.local/state/navigator/navigator.db`) استعمال کرتا ہے، اور `nav --database PATH` ایک سیشن کے لیے دوسری فائل۔ جو ماڈل کسی `open()` سے پہلے استعمال ہو اسے ان میموری ڈیٹا بیس ملتا ہے۔

## ماڈل بدلنا: مائیگریشن

بلڈ ہر ماڈل کے جدول کا فنگر پرنٹ محفوظ کرتا ہے۔ کسی پروسیس میں ماڈل کے پہلی بار استعمال پر اس کا فنگر پرنٹ فائل میں درج فنگر پرنٹ سے ملایا جاتا ہے؛ صرف ان کے مختلف ہونے پر ہی زندہ جدول کا جائزہ لیا جاتا ہے اور اسے تازہ کیا جاتا ہے:

- غائب جدول بنایا جاتا ہے، نیا فیلڈ `ADD COLUMN` بنتا ہے،
- انڈیکس ڈراپ کر کے دوبارہ بنائے جاتے ہیں،
- کالم کی بدلی ہوئی قسم، یا `dropped:` والا کالم، جدول کو قطاریں کاپی کرتے ہوئے دوبارہ بناتا ہے،
- **جس کالم کا ماڈل اب ذکر نہیں کرتا وہ رکھا جاتا ہے**، تاکہ پرانا پروگرام بھی نئی فائل استعمال کر سکے۔

ہر فیلڈ کی ایک پہلے سے طے شدہ ویلیو ہوتی ہے، اور یہی پرانے ماڈل کی لکھی ہوئی قطاروں کو درست رہنے دیتی ہے۔ لہٰذا جدول بدلنے کے لیے `.nml` میں ترمیم کریں اور دوبارہ بلڈ کریں: `navml build --check` اس ماڈل کی اطلاع دیتا ہے جس کا جنریٹ شدہ نصف پرانا ہو۔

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

## ٹیسٹس میں

Navigator کا ٹیسٹ سوٹ ہر ٹیسٹ کے گرد ایک تازہ `:memory:` ڈیٹا بیس کھولتا ہے، اس لیے کچھ بھی ڈسک تک نہیں پہنچتا اور کوئی ٹیسٹ دوسرے کی قطاریں نہیں دیکھتا۔ جس ٹیسٹ کو فائل چاہیے وہ `tmp_path` کے نیچے ایک کھولتا ہے؛ وہی پاتھ دوبارہ کھولنا ری اسٹارٹ کی جگہ لیتا ہے۔ پلگ ان کے ٹیسٹس کو یہی سب `navigator.testing.Sandbox` سے ملتا ہے ([ٹیسٹنگ](16-testing.md))۔
