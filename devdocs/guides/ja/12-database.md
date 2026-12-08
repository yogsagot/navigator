<!-- source: 2fab8761269f -->
# データベース

アプリケーションが記憶するもののうち設定ではないもの (履歴、ブックマーク、ウィンドウの位置) は、1 つの SQLite ファイルに保存されます。テーブルは `.nml` の*モデルドキュメント*として宣言し、生成されたクラスが API のすべてです。すべては [`navkit.database`](../../reference/navkit/database.md) にあります。

## モデルの宣言

モデルは、`.nml` のルートが [`Model`](../../reference/navkit/database.md#model) を継承するコンポーネントディレクトリです。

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

- フィールドの型: `str`、`int`、`float`、`bool`、`bytes`、`datetime`、`Path`。`| None` を付けるとフィールドは NULL を許可します。
- すべての行は整数の `id` を持ちます。フィールドにこの名前は使えません。
- `unique NAME: columns` と `index NAME: columns` はインデックスを作成します。
- 列を削除する唯一の方法は `dropped: "old_column"` です。
- モデルドキュメントに書けるのはこれらの行だけです。子、ハンドラ、`style:`、`keys:` は書けません。

登録されたパッケージのコンポーネントディレクトリ (`navigator/models/bookmark/bookmark.nml`) に置いてビルドします。

```sh
./venv/bin/python -m navml build navkit navml navigator
```

ビルドは、クラス、そのフィールド、`CREATE TABLE` 文を含む `bookmark_nml.py` を書き出します。メソッドは手書きの半分、`bookmark.py` に書きます。

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## クエリ

行はクラスを通して使います。受け渡すセッションや接続はありません。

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

[`Query`](../../reference/navkit/database.md#query) は不変で、反復されたときか結果を求められたときに実行されます。`where()`、`order("-field")` (先頭の `-` は降順)、`limit()`、`offset()` の後に、`all()`、`first()`、`count()`、`exists()`、`values()`、`update()` または `delete()` を続けます。条件は `field=value` または `field__op=value` で、演算子は `eq ne lt le gt ge like in` です。名前はモデルと照合され、値はすべてパラメータとして渡されます。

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

## トランザクションと生の SQL

各文はそれぞれ単独でコミットされます。[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) は複数の文をまとめます。すべて成功するか何も行われないかのどちらかで、入れ子にしたものはセーブポイントになります。[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) は、クエリで表せないことのための抜け道です。

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

書き込みは小さく、ループ上で実行されます。大量の処理は、他のディスク作業と同じくスレッドに回します ([イベントループ](02-event-loop.md))。接続はスレッド間で共有され、`transaction()` はロックを保持します。

## ファイルを開く

[`DATABASE`](../../reference/navkit/database.md#database-1) は唯一のインスタンスです。[`open(path)`](../../reference/navkit/database.md#databaseopen) は接続し、ファイルがなければ作成します。引数なしでは `:memory:` を開きます。これを開くのはプログラムの `main()` だけです。Navigator は `$XDG_STATE_HOME/navigator/navigator.db` (なければ `~/.local/state/navigator/navigator.db`) を使い、`nav --database PATH` で 1 回のセッションだけ別のファイルを使います。どの `open()` よりも前に使われたモデルは、インメモリのデータベースを得ます。

## モデルの変更: マイグレーション

ビルドは各モデルのテーブルのフィンガープリントを保存します。プロセス内でモデルが初めて使われるとき、そのフィンガープリントがファイルに記録されたものと比較されます。両者が異なるときにだけ、実際のテーブルが調べられ、最新の状態にされます。

- 存在しないテーブルは作成され、新しいフィールドは `ADD COLUMN` になります。
- インデックスは削除されて作り直されます。
- 列の型の変更、または `dropped:` の列は、行をコピーしてテーブルを作り直します。
- **モデルが言及しなくなった列は残されます**。そのため古いプログラムでも新しいファイルを使い続けられます。

すべてのフィールドには既定値があり、それが古いモデルで書かれた行を有効なままにします。ですから、テーブルを変更するには `.nml` を編集してビルドし直します。`navml build --check` は、生成された半分が古くなったモデルを報告します。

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

## テストでは

Navigator のテストスイートは、各テストの前後で新しい `:memory:` データベースを開くので、ディスクには何も書かれず、どのテストも他のテストの行を見ることはありません。ファイルが必要なテストは `tmp_path` の下にファイルを開きます。同じパスをもう一度開けば再起動の代わりになります。プラグインのテストは `navigator.testing.Sandbox` から同じものを得ます ([テスト](16-testing.md))。
