<!-- source: 2fab8761269f -->
# Cơ sở dữ liệu

Những gì một ứng dụng ghi nhớ mà không phải là cài đặt -- lịch sử, dấu trang, vị trí cửa sổ -- nằm trong một tệp
SQLite duy nhất. Một bảng được khai báo dưới dạng *tài liệu mô hình* (model document) trong `.nml`; lớp được sinh ra
chính là toàn bộ API. Mọi thứ nằm trong [`navkit.database`](../../reference/navkit/database.md).

## Khai báo một mô hình

Mô hình là một thư mục thành phần mà gốc `.nml` của nó mở rộng [`Model`](../../reference/navkit/database.md#model):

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

- Kiểu trường: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` cho phép trường nhận NULL.
- Mỗi hàng có một `id` kiểu số nguyên; không trường nào được đặt tên như vậy.
- `unique NAME: columns` và `index NAME: columns` tạo chỉ mục.
- `dropped: "old_column"` là cách duy nhất để xóa một cột.
- Tài liệu mô hình chỉ chứa những dòng này: không có con, trình xử lý, `style:` hay `keys:`.

Đặt nó vào một thư mục thành phần của một gói đã đăng ký (`navigator/models/bookmark/bookmark.nml`) rồi build:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Bước build ghi ra `bookmark_nml.py` chứa lớp, các trường của nó và các câu lệnh `CREATE TABLE`. Phương thức đặt trong
nửa viết tay, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Truy vấn

Các hàng được dùng thông qua lớp. Không có session hay kết nối nào phải truyền đi truyền lại.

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

Một [`Query`](../../reference/navkit/database.md#query) là bất biến và chạy khi được duyệt qua hoặc khi được yêu cầu
kết quả: `where()`, `order("-field")` (dấu `-` ở đầu nghĩa là giảm dần), `limit()`, `offset()`, rồi `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` hoặc `delete()`. Điều kiện là `field=value` hoặc
`field__op=value` với `eq ne lt le gt ge like in`. Tên được kiểm tra theo mô hình và mọi giá trị đều là tham số.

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

## Giao dịch và SQL thô

Mỗi câu lệnh tự commit. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) gộp nhiều
câu lệnh: tất cả hoặc không gì cả, giao dịch lồng nhau trở thành một savepoint.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) là lối thoát cho những gì truy
vấn không diễn đạt được.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Các thao tác ghi đều nhỏ và chạy trên vòng lặp sự kiện. Công việc khối lượng lớn được đưa sang một luồng như mọi công
việc đĩa khác ([Vòng lặp sự kiện](02-event-loop.md)); kết nối được dùng chung giữa các luồng, và `transaction()` giữ
một khóa.

## Mở tệp

[`DATABASE`](../../reference/navkit/database.md#database-1) là thể hiện (instance) duy nhất.
[`open(path)`](../../reference/navkit/database.md#databaseopen) kết nối, tạo tệp nếu cần; không có đối số thì nó mở
`:memory:`. Không gì mở nó ngoài `main()` của chương trình: Navigator dùng
`$XDG_STATE_HOME/navigator/navigator.db` (nếu không thì `~/.local/state/navigator/navigator.db`), và
`nav --database PATH` dùng một tệp khác cho một phiên. Mô hình được dùng trước mọi lời gọi `open()` sẽ nhận một cơ sở
dữ liệu trong bộ nhớ.

## Thay đổi mô hình: di chuyển

Bước build lưu một dấu vân tay (fingerprint) của bảng của mỗi mô hình. Lần đầu một mô hình được dùng trong một tiến
trình, dấu vân tay của nó được so với dấu vân tay ghi trong tệp; chỉ khi chúng khác nhau thì bảng thực mới được kiểm
tra và cập nhật:

- bảng còn thiếu được tạo, trường mới trở thành `ADD COLUMN`,
- các chỉ mục bị xóa và tạo lại,
- cột đổi kiểu, hoặc cột `dropped:`, khiến bảng được dựng lại, sao chép các hàng,
- **cột mà mô hình không còn nhắc tới vẫn được giữ lại**, để chương trình cũ hơn vẫn dùng được tệp mới hơn.

Mọi trường đều có giá trị mặc định, đó là điều giúp các hàng do mô hình cũ hơn ghi vẫn hợp lệ. Vì vậy để thay đổi một
bảng, hãy sửa `.nml` rồi build lại: `navml build --check` báo những mô hình có nửa được sinh ra đã lỗi thời.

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

## Trong kiểm thử

Bộ kiểm thử của Navigator mở một cơ sở dữ liệu `:memory:` mới quanh mỗi kiểm thử, nên không gì chạm tới đĩa và không
kiểm thử nào thấy hàng của kiểm thử khác. Kiểm thử cần một tệp thì mở một tệp dưới `tmp_path`; mở lại cùng đường dẫn
đóng vai một lần khởi động lại. Kiểm thử của plugin nhận được điều tương tự từ `navigator.testing.Sandbox`
([Kiểm thử](16-testing.md)).
