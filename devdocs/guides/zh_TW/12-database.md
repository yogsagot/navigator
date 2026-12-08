<!-- source: 2fab8761269f -->
# 資料庫

應用程式記住、但不屬於設定的東西（歷程記錄、書籤、視窗位置）都存放在一個 SQLite 檔案中。資料表在 `.nml` 中宣告為*模型文件*；產生的類別就是全部的 API。一切都在 [`navkit.database`](../../reference/navkit/database.md) 中。

## 宣告模型

模型是一個元件目錄，其 `.nml` 的根擴充 [`Model`](../../reference/navkit/database.md#model)：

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

- 欄位型別：`str`、`int`、`float`、`bool`、`bytes`、`datetime`、`Path`。`| None` 讓欄位可為 NULL。
- 每一列都有一個整數 `id`；欄位不能取這個名稱。
- `unique NAME: columns` 和 `index NAME: columns` 會建立索引。
- `dropped: "old_column"` 是移除欄的唯一方式。
- 模型文件只包含這幾種行：沒有子項、處理常式、`style:` 或 `keys:`。

把它放進已註冊套件的元件目錄中（`navigator/models/bookmark/bookmark.nml`），然後建置：

```sh
./venv/bin/python -m navml build navkit navml navigator
```

建置會寫出 `bookmark_nml.py`，其中有類別、它的欄位和 `CREATE TABLE` 陳述式。方法放在手寫的那一半，也就是 `bookmark.py`：

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## 查詢

資料列透過類別來使用。沒有需要四處傳遞的工作階段或連線。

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

[`Query`](../../reference/navkit/database.md#query) 是不可變的，在被迭代或被要求結果時才執行：`where()`、`order("-field")`（開頭的 `-` 表示遞減）、`limit()`、`offset()`，然後是 `all()`、`first()`、`count()`、`exists()`、`values()`、`update()` 或 `delete()`。條件寫成 `field=value` 或 `field__op=value`，運算子為 `eq ne lt le gt ge like in`。名稱會對照模型檢查，每個值都以參數傳入。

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

## 交易與原始 SQL

每個陳述式都會各自認可 (commit)。[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) 把多個陳述式組成一組：要嘛全部完成，要嘛全部不做，巢狀的交易會變成儲存點 (savepoint)。查詢表達不了的，就用 [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) 來處理。

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

寫入量小，在迴圈上執行。大量的工作和其他任何磁碟工作一樣交給執行緒（[事件迴圈](02-event-loop.md)）；連線由各執行緒共用，`transaction()` 會持有一個鎖。

## 開啟檔案

[`DATABASE`](../../reference/navkit/database.md#database-1) 是唯一的實例。[`open(path)`](../../reference/navkit/database.md#databaseopen) 會建立連線，必要時建立檔案；不帶引數時開啟 `:memory:`。除了程式的 `main()` 之外，沒有任何地方會開啟它：Navigator 使用 `$XDG_STATE_HOME/navigator/navigator.db`（否則為 `~/.local/state/navigator/navigator.db`），而 `nav --database PATH` 則在單一工作階段中使用另一個檔案。在任何 `open()` 之前就使用的模型，會得到一個記憶體內的資料庫。

## 變更模型：遷移

建置會儲存每個模型資料表的指紋。模型在一個行程中第一次被使用時，會拿它的指紋和檔案中記錄的指紋比較；只有兩者不同時，才會檢查實際的資料表並將其更新：

- 缺少的資料表會被建立，新的欄位會變成 `ADD COLUMN`，
- 索引會被刪除後重新建立，
- 欄的型別改變，或被標為 `dropped:`，會重建資料表並複製各列，
- **模型不再提到的欄會被保留**，所以較舊的程式仍然可以使用較新的檔案。

每個欄位都有預設值，這讓較舊的模型寫入的資料列仍然有效。因此要變更資料表，只要編輯 `.nml` 並重新建置：`navml build --check` 會回報產生的那一半已過時的模型。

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

## 在測試中

Navigator 的測試套件會在每個測試前後開啟一個全新的 `:memory:` 資料庫，因此不會有任何東西寫到磁碟上，也不會有測試看到其他測試的資料列。需要檔案的測試會在 `tmp_path` 底下開啟一個；再次開啟同一個路徑就相當於重新啟動。外掛程式的測試可以從 `navigator.testing.Sandbox` 得到同樣的環境（[測試](16-testing.md)）。
