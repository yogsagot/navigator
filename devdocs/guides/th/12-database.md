<!-- source: 2fab8761269f -->
# ฐานข้อมูล

สิ่งที่แอปพลิเคชันจดจำซึ่งไม่ใช่การตั้งค่า เช่น ประวัติ ที่คั่นหน้า ตำแหน่งหน้าต่าง อยู่ในไฟล์ SQLite ไฟล์เดียว ตารางประกาศเป็น *เอกสารโมเดล* ใน `.nml` และคลาสที่สร้างขึ้นคือ API ทั้งหมด ทุกอย่างอยู่ใน [`navkit.database`](../../reference/navkit/database.md)

## การประกาศโมเดล

โมเดลคือไดเรกทอรีคอมโพเนนต์ที่รากของ `.nml` สืบทอดจาก [`Model`](../../reference/navkit/database.md#model):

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

- ชนิดของฟิลด์: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path` ส่วน `| None` ทำให้ฟิลด์เป็น null ได้
- ทุกแถวมี `id` เป็นจำนวนเต็ม ฟิลด์จึงตั้งชื่อนั้นไม่ได้
- `unique NAME: columns` และ `index NAME: columns` สร้างดัชนี
- `dropped: "old_column"` เป็นวิธีเดียวที่จะลบคอลัมน์
- เอกสารโมเดลมีได้เฉพาะบรรทัดเหล่านี้: ไม่มีลูก ตัวจัดการ `style:` หรือ `keys:`

วางมันไว้ในไดเรกทอรีคอมโพเนนต์ของแพ็กเกจที่ลงทะเบียนแล้ว (`navigator/models/bookmark/bookmark.nml`) แล้วบิลด์:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

การบิลด์เขียน `bookmark_nml.py` ที่มีคลาส ฟิลด์ของมัน และคำสั่ง `CREATE TABLE` เมธอดอยู่ในครึ่งที่เขียนด้วยมือ `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## การคิวรี

แถวถูกใช้ผ่านคลาส ไม่มีเซสชันหรือการเชื่อมต่อที่ต้องส่งต่อไปมา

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

[`Query`](../../reference/navkit/database.md#query) เปลี่ยนแปลงไม่ได้ (immutable) และจะรันเมื่อถูกวนซ้ำหรือถูกขอผลลัพธ์: `where()`, `order("-field")` (`-` นำหน้าหมายถึงเรียงจากมากไปน้อย), `limit()`, `offset()` แล้วตามด้วย `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` หรือ `delete()` เงื่อนไขคือ `field=value` หรือ `field__op=value` โดย op เป็น `eq ne lt le gt ge like in` ชื่อจะถูกตรวจกับโมเดล และทุกค่าเป็นพารามิเตอร์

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

## ทรานแซกชันและ SQL ดิบ

แต่ละคำสั่งคอมมิตด้วยตัวเอง [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) รวมหลายคำสั่งเข้าด้วยกัน: ได้ทั้งหมดหรือไม่ได้เลย ทรานแซกชันที่ซ้อนอยู่ภายในจะกลายเป็น savepoint [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) เป็นทางออกสำหรับสิ่งที่คิวรีแสดงออกไม่ได้

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

การเขียนมีขนาดเล็กและรันบนลูปเหตุการณ์ งานปริมาณมากไปทำบนเธรดเช่นเดียวกับงานดิสก์อื่น ๆ ([ลูปเหตุการณ์](02-event-loop.md)) การเชื่อมต่อใช้ร่วมกันระหว่างเธรด และ `transaction()` ถือล็อกไว้

## การเปิดไฟล์

[`DATABASE`](../../reference/navkit/database.md#database-1) คืออินสแตนซ์เดียว [`open(path)`](../../reference/navkit/database.md#databaseopen) เชื่อมต่อและสร้างไฟล์ขึ้น ถ้าไม่มีอาร์กิวเมนต์จะเปิด `:memory:` ไม่มีสิ่งใดเปิดมันนอกจาก `main()` ของโปรแกรม: Navigator ใช้ `$XDG_STATE_HOME/navigator/navigator.db` (ไม่เช่นนั้น `~/.local/state/navigator/navigator.db`) และ `nav --database PATH` ใช้ไฟล์อื่นสำหรับหนึ่งเซสชัน โมเดลที่ถูกใช้ก่อน `open()` ใด ๆ จะได้ฐานข้อมูลในหน่วยความจำ

## การเปลี่ยนโมเดล: การย้ายสคีมา (migration)

การบิลด์เก็บลายนิ้วมือ (fingerprint) ของตารางของแต่ละโมเดลไว้ ครั้งแรกที่โมเดลถูกใช้ในโพรเซสหนึ่ง ลายนิ้วมือของมันจะถูกเทียบกับที่บันทึกไว้ในไฟล์ เฉพาะเมื่อต่างกันเท่านั้น ตารางจริงจึงถูกตรวจสอบและปรับให้เป็นปัจจุบัน:

- ตารางที่ไม่มีจะถูกสร้าง ฟิลด์ใหม่กลายเป็น `ADD COLUMN`
- ดัชนีถูกลบและสร้างใหม่
- ชนิดคอลัมน์ที่เปลี่ยนไป หรือคอลัมน์ที่อยู่ใน `dropped:` ทำให้ตารางถูกสร้างใหม่ โดยคัดลอกแถวมาด้วย
- **คอลัมน์ที่โมเดลไม่กล่าวถึงแล้วจะถูกเก็บไว้** เพื่อให้โปรแกรมรุ่นเก่ายังใช้ไฟล์ที่ใหม่กว่าได้

ทุกฟิลด์มีค่าเริ่มต้น ซึ่งทำให้แถวที่เขียนโดยโมเดลรุ่นเก่ายังคงใช้ได้ ดังนั้นหากต้องการเปลี่ยนตาราง ให้แก้ไข `.nml` แล้วบิลด์ใหม่: `navml build --check` รายงานโมเดลที่ครึ่งที่สร้างขึ้นอัตโนมัติล้าสมัย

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

## ในการทดสอบ

ชุดทดสอบของ Navigator เปิดฐานข้อมูล `:memory:` ใหม่รอบทุกการทดสอบ จึงไม่มีอะไรไปถึงดิสก์ และไม่มีการทดสอบใดเห็นแถวของการทดสอบอื่น การทดสอบที่ต้องการไฟล์ให้เปิดไฟล์ใต้ `tmp_path` การเปิดพาธเดิมอีกครั้งใช้แทนการเริ่มโปรแกรมใหม่ การทดสอบของปลั๊กอินได้สิ่งเดียวกันจาก `navigator.testing.Sandbox` ([การทดสอบ](16-testing.md))
