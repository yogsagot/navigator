<!-- source: 2fab8761269f -->
# قاعدة البيانات

ما يتذكره التطبيق ولا يكون إعدادا -- السجلات والإشارات المرجعية ومواضع النوافذ -- يعيش في ملف SQLite واحد. يُعلَن الجدول بوصفه *مستند نموذج* في `.nml`؛ والصنف المولَّد هو الواجهة البرمجية كلها. كل شيء موجود في [`navkit.database`](../../reference/navkit/database.md).

## إعلان نموذج

النموذج دليل مكوّن يمدّ جذرُ `.nml` فيه [`Model`](../../reference/navkit/database.md#model):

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

- أنواع الحقول: `str`، `int`، `float`، `bool`، `bytes`، `datetime`، `Path`. ويجعل `| None` الحقل قابلا لأن يكون فارغا (nullable).
- لكل صف `id` صحيح؛ ولا يجوز أن يُسمّى حقل بهذا الاسم.
- ينشئ `unique NAME: columns` و`index NAME: columns` فهارس.
- `dropped: "old_column"` هو الطريقة الوحيدة لإزالة عمود.
- مستند النموذج لا يحمل إلا هذه الأسطر: لا أبناء، ولا معالجات، ولا `style:` ولا `keys:`.

ضعه في دليل مكوّن من حزمة مسجّلة (`navigator/models/bookmark/bookmark.nml`) وابنِ:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

يكتب البناء `bookmark_nml.py` وفيه الصنف وحقوله وعبارات `CREATE TABLE`. وتذهب التوابع إلى النصف المكتوب يدويا، `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## الاستعلام

تُستخدم الصفوف عبر الصنف. لا توجد جلسة ولا اتصال لتمريره من مكان إلى آخر.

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

[`Query`](../../reference/navkit/database.md#query) غير قابل للتعديل، ويُنفَّذ عند المرور عليه أو طلب نتائجه: `where()`، `order("-field")` (الـ `-` في البداية يعني تنازليا)، `limit()`، `offset()`، ثم `all()` أو `first()` أو `count()` أو `exists()` أو `values()` أو `update()` أو `delete()`. والشروط هي `field=value` أو `field__op=value` مع `eq ne lt le gt ge like in`. تُفحص الأسماء مقابل النموذج، وكل قيمة تُمرَّر معاملا.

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

## المعاملات وSQL الخام

كل عبارة تُثبَّت (commit) وحدها. يجمع [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) عدة عبارات: الكل أو لا شيء، والمعاملة المتداخلة تصير نقطة حفظ (savepoint). و[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) هو المخرج لما لا يستطيع الاستعلام قوله.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

الكتابات صغيرة وتعمل على الحلقة. أما العمل الكبير فيذهب إلى خيط مثل أي عمل آخر على القرص ([حلقة الأحداث](02-event-loop.md))؛ والاتصال مشترك بين الخيوط، و`transaction()` يمسك قفلا.

## فتح الملف

[`DATABASE`](../../reference/navkit/database.md#database-1) هو النسخة الوحيدة. يتصل [`open(path)`](../../reference/navkit/database.md#databaseopen) منشئا الملف؛ وبلا وسيط يفتح `:memory:`. لا يفتحه شيء سوى `main()` الخاص بالبرنامج: يستخدم Navigator الملف `$XDG_STATE_HOME/navigator/navigator.db` (وإلا `~/.local/state/navigator/navigator.db`)، و`nav --database PATH` ملفا آخر لجلسة واحدة. والنموذج المستخدم قبل أي `open()` يحصل على قاعدة بيانات في الذاكرة.

## تغيير نموذج: الترحيل

يخزّن البناء بصمة لجدول كل نموذج. في أول مرة يُستخدم فيها نموذج داخل عملية، تُقارن بصمته بالبصمة المسجّلة في الملف؛ ولا يُفحص الجدول الحي ويُحدَّث إلا حين تختلفان:

- الجدول المفقود يُنشأ، والحقل الجديد يصير `ADD COLUMN`،
- الفهارس تُحذف ويُعاد إنشاؤها،
- تغيّر نوع عمود، أو عمود `dropped:`، يعيد بناء الجدول بنسخ الصفوف،
- **العمود الذي لم يعد النموذج يذكره يُبقى عليه**، كي يظل برنامج أقدم قادرا على استخدام ملف أحدث.

لكل حقل قيمة افتراضية، وهذا ما يُبقي الصفوف التي كتبها نموذج أقدم صالحة. فلتغيير جدول، عدّل `.nml` وأعد البناء: يبلّغ `navml build --check` عن النموذج الذي صار نصفه المولَّد قديما.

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

## في الاختبارات

تفتح مجموعة اختبارات Navigator قاعدة بيانات `:memory:` جديدة حول كل اختبار، فلا يصل شيء إلى القرص ولا يرى اختبار صفوف غيره. والاختبار الذي يحتاج إلى ملف يفتح ملفا تحت `tmp_path`؛ وفتح المسار نفسه مرة أخرى يقوم مقام إعادة التشغيل. وتحصل اختبارات الإضافة على الشيء نفسه من `navigator.testing.Sandbox` ([الاختبار](16-testing.md)).
