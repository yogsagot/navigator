<!-- source: 2fab8761269f -->
# מסד הנתונים

מה שיישום זוכר ואינו הגדרה -- היסטוריות, סימניות, מיקומי חלונות -- נשמר בקובץ SQLite אחד. טבלה מוצהרת כ*מסמך מודל* ב-`.nml`; המחלקה שנוצרת אוטומטית היא כל ה-API. הכול נמצא ב-[`navkit.database`](../../reference/navkit/database.md).

## הצהרה על מודל

מודל הוא תיקיית רכיב ששורש ה-`.nml` שלה מרחיב את [`Model`](../../reference/navkit/database.md#model):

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

- סוגי שדות: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` הופך שדה ל-nullable.
- לכל שורה יש `id` שלם; אסור לקרוא לשדה בשם הזה.
- `unique NAME: columns` ו-`index NAME: columns` יוצרים אינדקסים.
- `dropped: "old_column"` היא הדרך היחידה להסיר עמודה.
- מסמך מודל מכיל רק את השורות האלה: בלי ילדים, מטפלים, `style:` או `keys:`.

שימו אותו בתיקיית רכיב של חבילה רשומה (`navigator/models/bookmark/bookmark.nml`) ובנו:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

הבנייה כותבת את `bookmark_nml.py` עם המחלקה, השדות שלה ופקודות ה-`CREATE TABLE`. מתודות נכתבות בחצי הכתוב ביד, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## שאילתות

משתמשים בשורות דרך המחלקה. אין session או חיבור שצריך להעביר הלאה.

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

[`Query`](../../reference/navkit/database.md#query) היא בלתי ניתנת לשינוי ורצה כשעוברים עליה או מבקשים ממנה תוצאות: `where()`, `order("-field")` (`-` בהתחלה פירושו סדר יורד), `limit()`, `offset()`, ואז `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` או `delete()`. תנאים הם `field=value` או `field__op=value` עם `eq ne lt le gt ge like in`. השמות נבדקים מול המודל וכל ערך הוא פרמטר.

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

## טרנזקציות ו-SQL גולמי

כל פקודה מתבצעת (commit) בפני עצמה. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) מקבצת כמה פקודות: הכול או כלום, וטרנזקציה מקוננת הופכת ל-savepoint. [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) היא הדרך החוצה למה ששאילתה לא יכולה לבטא.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

כתיבות הן קטנות ורצות על הלולאה. עבודה בכמויות גדולות עוברת לתהליכון כמו כל עבודה אחרת עם הדיסק ([לולאת האירועים](02-event-loop.md)); החיבור משותף בין תהליכונים, ו-`transaction()` מחזיקה מנעול.

## פתיחת הקובץ

[`DATABASE`](../../reference/navkit/database.md#database-1) הוא המופע היחיד. [`open(path)`](../../reference/navkit/database.md#databaseopen) מתחבר ויוצר את הקובץ; בלי ארגומנט הוא פותח `:memory:`. שום דבר לא פותח אותו מלבד ה-`main()` של התוכנית: Navigator משתמש ב-`$XDG_STATE_HOME/navigator/navigator.db` (אחרת `~/.local/state/navigator/navigator.db`), ו-`nav --database PATH` בקובץ אחר לסשן אחד. מודל שמשתמשים בו לפני כל `open()` מקבל מסד נתונים בזיכרון.

## שינוי מודל: הגירה

הבנייה שומרת טביעת אצבע של הטבלה של כל מודל. בפעם הראשונה שמשתמשים במודל בתהליך, טביעת האצבע שלו מושווית לזו שנרשמה בקובץ; רק כשהן שונות הטבלה החיה נבדקת ומעודכנת:

- טבלה חסרה נוצרת, שדה חדש הופך ל-`ADD COLUMN`,
- האינדקסים נמחקים ונוצרים מחדש,
- סוג עמודה שהשתנה, או עמודה ב-`dropped:`, בונים את הטבלה מחדש ומעתיקים את השורות,
- **עמודה שהמודל כבר לא מזכיר נשמרת**, כך שתוכנית ישנה יותר עדיין יכולה להשתמש בקובץ חדש יותר.

לכל שדה יש ערך ברירת מחדל, וזה מה שמאפשר לשורות שנכתבו על ידי מודל ישן להישאר תקפות. לכן כדי לשנות טבלה, ערכו את ה-`.nml` ובנו מחדש: `navml build --check` מדווח על מודל שהחצי שנוצר אוטומטית שלו מיושן.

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

## בבדיקות

חבילת הבדיקות של Navigator פותחת מסד נתונים `:memory:` חדש סביב כל בדיקה, כך ששום דבר לא מגיע לדיסק ואף בדיקה לא רואה את השורות של בדיקה אחרת. בדיקה שצריכה קובץ פותחת אחד תחת `tmp_path`; פתיחה חוזרת של אותו נתיב מדמה הפעלה מחדש. הבדיקות של תוסף מקבלות את אותו הדבר מ-`navigator.testing.Sandbox` ([בדיקות](16-testing.md)).
