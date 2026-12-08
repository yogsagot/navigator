<!-- source: 2fab8761269f -->
# 数据库

应用程序记住的、不属于设置的内容（历史、书签、窗口位置）都保存在一个 SQLite 文件中。表声明为 `.nml` 中的*模型文档*；生成的类就是全部 API。一切都在 [`navkit.database`](../../reference/navkit/database.md) 中。

## 声明模型

模型是一个组件目录，其 `.nml` 的根扩展自 [`Model`](../../reference/navkit/database.md#model)：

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

- 字段类型：`str`、`int`、`float`、`bool`、`bytes`、`datetime`、`Path`。`| None` 使字段可为空。
- 每一行都有一个整数 `id`；字段不能取这个名字。
- `unique NAME: columns` 和 `index NAME: columns` 创建索引。
- `dropped: "old_column"` 是删除列的唯一方法。
- 模型文档只包含这些行：没有子项、处理函数、`style:` 或 `keys:`。

把它放进一个已注册包的组件目录（`navigator/models/bookmark/bookmark.nml`）并构建：

```sh
./venv/bin/python -m navml build navkit navml navigator
```

构建会写出 `bookmark_nml.py`，其中有类、它的字段和 `CREATE TABLE` 语句。方法写在手写的一半 `bookmark.py` 中：

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## 查询

行通过类来使用。没有需要到处传递的会话或连接。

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

[`Query`](../../reference/navkit/database.md#query) 是不可变的，在被迭代或被要求给出结果时才运行：先 `where()`、`order("-field")`（开头的 `-` 表示降序）、`limit()`、`offset()`，然后 `all()`、`first()`、`count()`、`exists()`、`values()`、`update()` 或 `delete()`。条件写作 `field=value` 或 `field__op=value`，其中 op 为 `eq ne lt le gt ge like in`。名称会对照模型检查，每个值都作为参数传递。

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

## 事务和原始 SQL

每条语句各自提交。[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) 把多条语句组合在一起：要么全部生效，要么全部不生效，嵌套的事务成为保存点。[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) 是查询无法表达时的出路。

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

写入量很小，在循环上运行。批量工作与其他磁盘工作一样交给线程（[事件循环](02-event-loop.md)）；连接在线程之间共享，`transaction()` 会持有一把锁。

## 打开文件

[`DATABASE`](../../reference/navkit/database.md#database-1) 是唯一的实例。[`open(path)`](../../reference/navkit/database.md#databaseopen) 建立连接，必要时创建文件；不带参数时打开 `:memory:`。只有程序的 `main()` 会打开它：Navigator 使用 `$XDG_STATE_HOME/navigator/navigator.db`（否则为 `~/.local/state/navigator/navigator.db`），`nav --database PATH` 在一次会话中使用另一个文件。在任何 `open()` 之前就使用的模型会得到一个内存数据库。

## 修改模型：迁移

构建会为每个模型的表保存一个指纹。模型在一个进程中第一次被使用时，会把它的指纹与文件中记录的指纹比较；只有两者不同时，才会检查实际的表并使其更新到最新：

- 缺少的表会被创建，新字段变成 `ADD COLUMN`，
- 索引会被删除并重新创建，
- 列类型发生变化，或有列被 `dropped:`，会重建该表并复制所有行，
- **模型不再提到的列会被保留**，这样较旧的程序仍能使用较新的文件。

每个字段都有默认值，正因如此，较旧模型写入的行才能保持有效。所以要修改表，就编辑 `.nml` 并重新构建：`navml build --check` 会报告生成的一半已过时的模型。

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

## 在测试中

Navigator 的测试套件在每个测试前后打开一个全新的 `:memory:` 数据库，因此没有任何内容写到磁盘，也没有测试能看到另一个测试的行。需要文件的测试在 `tmp_path` 下打开一个；再次打开同一路径就相当于重新启动。插件的测试从 `navigator.testing.Sandbox` 获得同样的待遇（[测试](16-testing.md)）。
