<!-- source: 2fab8761269f -->
# ডেটাবেস

একটি অ্যাপ্লিকেশন যা মনে রাখে অথচ যা সেটিং নয় -- ইতিহাস, বুকমার্ক, উইন্ডোর অবস্থান -- তা থাকে একটি SQLite ফাইলে। একটি টেবিল `.nml`-এ একটি *মডেল ডকুমেন্ট* হিসেবে ঘোষণা করা হয়; জেনারেট করা ক্লাসটিই পুরো API। সবকিছু আছে [`navkit.database`](../../reference/navkit/database.md)-এ।

## একটি মডেল ঘোষণা

একটি মডেল হলো একটি কম্পোনেন্ট ডিরেক্টরি, যার `.nml` রুট [`Model`](../../reference/navkit/database.md#model)-কে এক্সটেন্ড করে:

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

- ফিল্ডের টাইপ: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`। `| None` একটি ফিল্ডকে nullable করে।
- প্রতিটি রো-এর একটি পূর্ণসংখ্যা `id` থাকে; কোনো ফিল্ডের নাম এটি হতে পারে না।
- `unique NAME: columns` ও `index NAME: columns` ইনডেক্স তৈরি করে।
- একটি কলাম সরানোর একমাত্র উপায় `dropped: "old_column"`।
- একটি মডেল ডকুমেন্টে কেবল এই লাইনগুলো থাকে: কোনো চাইল্ড, হ্যান্ডলার, `style:` বা `keys:` নয়।

এটি একটি রেজিস্টার করা প্যাকেজের কম্পোনেন্ট ডিরেক্টরিতে রাখুন (`navigator/models/bookmark/bookmark.nml`) এবং বিল্ড করুন:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

বিল্ড `bookmark_nml.py` লেখে, যাতে থাকে ক্লাস, তার ফিল্ড ও `CREATE TABLE` স্টেটমেন্ট। মেথডগুলো যায় হাতে লেখা অংশে, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## কোয়েরি

রো-গুলো ক্লাসের মাধ্যমে ব্যবহার করা হয়। আশেপাশে পাঠানোর মতো কোনো সেশন বা কানেকশন নেই।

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

একটি [`Query`](../../reference/navkit/database.md#query) অপরিবর্তনীয় (immutable), এবং ইটারেট করা হলে বা ফলাফল চাওয়া হলে চলে: `where()`, `order("-field")` (শুরুর `-` মানে অবরোহী ক্রম), `limit()`, `offset()`, তারপর `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` বা `delete()`। শর্তগুলো হলো `field=value` বা `field__op=value`, যেখানে op হলো `eq ne lt le gt ge like in`। নামগুলো মডেলের সাথে মিলিয়ে দেখা হয় এবং প্রতিটি মান একটি প্যারামিটার।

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

## ট্রানজ্যাকশন ও কাঁচা SQL

প্রতিটি স্টেটমেন্ট নিজে নিজেই কমিট হয়। [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) কয়েকটিকে একসাথে গুচ্ছবদ্ধ করে: হয় সব, নয় কিছুই না, এবং ভেতরের একটি ট্রানজ্যাকশন একটি savepoint হয়ে যায়। একটি কোয়েরি যা প্রকাশ করতে পারে না তার জন্য বেরোনোর পথ হলো [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute)।

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

লেখাগুলো ছোট এবং লুপে চলে। বড় কাজ অন্য যেকোনো ডিস্কের কাজের মতো একটি থ্রেডে যায় ([ইভেন্ট লুপ](02-event-loop.md)); কানেকশনটি থ্রেডগুলোর মধ্যে ভাগ করা, এবং `transaction()` একটি লক ধরে রাখে।

## ফাইল খোলা

[`DATABASE`](../../reference/navkit/database.md#database-1) হলো একমাত্র ইনস্ট্যান্স। [`open(path)`](../../reference/navkit/database.md#databaseopen) সংযোগ করে, দরকার হলে ফাইল তৈরি করে; কোনো আর্গুমেন্ট ছাড়া এটি `:memory:` খোলে। প্রোগ্রামের `main()` ছাড়া আর কিছুই এটি খোলে না: Navigator ব্যবহার করে `$XDG_STATE_HOME/navigator/navigator.db` (নইলে `~/.local/state/navigator/navigator.db`), এবং এক সেশনের জন্য অন্য একটি ফাইল `nav --database PATH`। কোনো `open()`-এর আগে ব্যবহৃত একটি মডেল একটি ইন-মেমরি ডেটাবেস পায়।

## একটি মডেল পরিবর্তন: মাইগ্রেশন

বিল্ড প্রতিটি মডেলের টেবিলের একটি ফিঙ্গারপ্রিন্ট সংরক্ষণ করে। একটি প্রসেসে কোনো মডেল প্রথমবার ব্যবহৃত হলে তার ফিঙ্গারপ্রিন্ট ফাইলে লেখা ফিঙ্গারপ্রিন্টের সাথে তুলনা করা হয়; কেবল দুটি আলাদা হলেই চালু টেবিলটি পরীক্ষা করে হালনাগাদ করা হয়:

- অনুপস্থিত টেবিল তৈরি হয়, নতুন ফিল্ড `ADD COLUMN` হয়ে যায়,
- ইনডেক্সগুলো মুছে আবার তৈরি করা হয়,
- কলামের টাইপ বদলালে, বা একটি `dropped:` কলাম থাকলে, রো-গুলো কপি করে টেবিলটি নতুন করে তৈরি হয়,
- **মডেল আর যে কলামের উল্লেখ করে না সেটি রেখে দেওয়া হয়**, যাতে একটি পুরোনো প্রোগ্রাম তখনও একটি নতুন ফাইল ব্যবহার করতে পারে।

প্রতিটি ফিল্ডের একটি ডিফল্ট থাকে, আর এটিই একটি পুরোনো মডেলের লেখা রো-গুলোকে বৈধ রাখে। তাই একটি টেবিল বদলাতে `.nml` সম্পাদনা করে আবার বিল্ড করুন: `navml build --check` সেই মডেল জানায় যার জেনারেট করা অংশ পুরোনো হয়ে গেছে।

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

## টেস্টে

Navigator-এর টেস্ট স্যুট প্রতিটি টেস্টের চারপাশে একটি নতুন `:memory:` ডেটাবেস খোলে, তাই কিছুই ডিস্কে পৌঁছায় না এবং কোনো টেস্ট অন্যটির রো দেখে না। যে টেস্টের একটি ফাইল দরকার, সেটি `tmp_path`-এর নিচে একটি খোলে; একই পাথ আবার খোলা একটি পুনরারম্ভের কাজ করে। একটি প্লাগইনের টেস্ট একই জিনিস পায় `navigator.testing.Sandbox` থেকে ([টেস্টিং](16-testing.md))।
