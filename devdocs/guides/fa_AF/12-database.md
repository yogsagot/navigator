<!-- source: 2fab8761269f -->
# پایگاه داده

آنچه برنامه به یاد می‌سپارد و تنظیم نیست -- تاریخچه‌ها، نشانک‌ها، جای پنجره‌ها -- در یک فایل SQLite نگه داشته
می‌شود. هر جدول به‌صورت یک *سند مدل* در `.nml` اعلام می‌شود؛ کلاس تولیدشده کل API است. همه‌چیز در
[`navkit.database`](../../reference/navkit/database.md) است.

## اعلام یک مدل

مدل یک پوشهٔ مؤلفه است که ریشهٔ `.nml` آن از [`Model`](../../reference/navkit/database.md#model) ارث می‌برد:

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

- نوع‌های فیلد: `str`، `int`، `float`، `bool`، `bytes`، `datetime`، `Path`. `| None` فیلد را nullable می‌کند.
- هر سطر یک `id` صحیح دارد؛ هیچ فیلدی نمی‌تواند این نام را داشته باشد.
- `unique NAME: columns` و `index NAME: columns` شاخص (index) می‌سازند.
- `dropped: "old_column"` تنها راه حذف یک ستون است.
- سند مدل فقط همین سطرها را دارد: نه فرزند، نه گرداننده، نه `style:` و نه `keys:`.

آن را در یک پوشهٔ مؤلفه از یک بستهٔ ثبت‌شده بگذارید (`navigator/models/bookmark/bookmark.nml`) و بسازید:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

ساخت، `bookmark_nml.py` را با کلاس، فیلدهایش و دستورهای `CREATE TABLE` می‌نویسد. متدها در نیمهٔ دست‌نویس،
`bookmark.py`، قرار می‌گیرند:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## پرس‌وجو

سطرها از راه کلاس به کار می‌روند. نه نشستی (session) در کار است و نه اتصالی که باید دست‌به‌دست شود.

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

یک [`Query`](../../reference/navkit/database.md#query) تغییرناپذیر است و وقتی پیمایش شود یا نتیجه‌اش خواسته شود اجرا
می‌شود: `where()`، `order("-field")` (`-` در آغاز یعنی نزولی)، `limit()`، `offset()`، سپس `all()`، `first()`،
`count()`، `exists()`، `values()`، `update()` یا `delete()`. شرط‌ها به شکل `field=value` یا `field__op=value` هستند،
با `eq ne lt le gt ge like in`. نام‌ها با مدل سنجیده می‌شوند و هر مقدار یک پارامتر است.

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

## تراکنش‌ها و SQL خام

هر دستور جداگانه commit می‌شود. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)
چند دستور را گروه می‌کند: همه یا هیچ، و تراکنش تودرتو به یک savepoint تبدیل می‌شود.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) راه گریز برای چیزی است که
پرس‌وجو نمی‌تواند بیان کند.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

نوشتن‌ها کوچک‌اند و روی حلقه اجرا می‌شوند. کار انبوه، مانند هر کار دیسکی دیگر، به یک رشته می‌رود
([حلقهٔ رویداد](02-event-loop.md))؛ اتصال میان رشته‌ها مشترک است و `transaction()` یک قفل نگه می‌دارد.

## باز کردن فایل

[`DATABASE`](../../reference/navkit/database.md#database-1) تنها نمونه است.
[`open(path)`](../../reference/navkit/database.md#databaseopen) وصل می‌شود و فایل را می‌سازد؛ بدون آرگومان
`:memory:` را باز می‌کند. هیچ‌چیز جز `main()` برنامه آن را باز نمی‌کند: Navigator از
`$XDG_STATE_HOME/navigator/navigator.db` (وگرنه `~/.local/state/navigator/navigator.db`) استفاده می‌کند، و
`nav --database PATH` برای یک نشست از فایلی دیگر. مدلی که پیش از هر `open()` به کار رود یک پایگاه دادهٔ درون‌حافظه‌ای
می‌گیرد.

## تغییر یک مدل: مهاجرت

ساخت، اثر انگشتی (fingerprint) از جدول هر مدل ذخیره می‌کند. نخستین باری که مدلی در یک فرایند به کار می‌رود، اثر
انگشتش با آنچه در فایل ثبت شده مقایسه می‌شود؛ فقط وقتی این دو فرق کنند جدول زنده بررسی و به‌روز می‌شود:

- جدول ناموجود ساخته می‌شود، فیلد تازه به `ADD COLUMN` تبدیل می‌شود،
- شاخص‌ها حذف و دوباره ساخته می‌شوند،
- نوع ستونِ تغییریافته، یا ستونی که `dropped:` شده، جدول را با کپی کردن سطرها از نو می‌سازد،
- **ستونی که مدل دیگر از آن نام نمی‌برد نگه داشته می‌شود**، تا برنامهٔ قدیمی‌تر بتواند همچنان از فایل تازه‌تر
  استفاده کند.

هر فیلد یک مقدار پیش‌فرض دارد، و همین است که سطرهای نوشته‌شده با مدل قدیمی‌تر را معتبر نگه می‌دارد. پس برای تغییر یک
جدول، `.nml` را ویرایش کنید و دوباره بسازید: `navml build --check` مدلی را که نیمهٔ تولیدشده‌اش کهنه است گزارش می‌دهد.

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

## در آزمون‌ها

مجموعهٔ آزمون Navigator پیرامون هر آزمون یک پایگاه دادهٔ `:memory:` تازه باز می‌کند، پس هیچ‌چیز به دیسک نمی‌رسد و
هیچ آزمونی سطرهای آزمون دیگر را نمی‌بیند. آزمونی که به فایل نیاز دارد یکی را زیر `tmp_path` باز می‌کند؛ باز کردن دوبارهٔ
همان مسیر جای راه‌اندازی دوباره را می‌گیرد. آزمون‌های یک افزونه همین را از `navigator.testing.Sandbox` می‌گیرند
([آزمون‌نویسی](16-testing.md)).
