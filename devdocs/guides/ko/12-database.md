<!-- source: 2fab8761269f -->
# 데이터베이스

애플리케이션이 기억하지만 설정은 아닌 것, 곧 기록, 책갈피, 창 위치는 SQLite 파일 하나에 저장됩니다. 테이블은 `.nml`의 *모델 문서*로 선언하며, 생성된 클래스가 API의 전부입니다. 모든 것은 [`navkit.database`](../../reference/navkit/database.md)에 있습니다.

## 모델 선언하기

모델은 `.nml` 루트가 [`Model`](../../reference/navkit/database.md#model)을 확장하는 컴포넌트 디렉터리입니다.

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

- 필드 타입: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None`은 필드를 nullable로 만듭니다.
- 모든 행에는 정수 `id`가 있습니다. 필드에 이 이름을 쓸 수 없습니다.
- `unique NAME: columns`와 `index NAME: columns`는 인덱스를 만듭니다.
- `dropped: "old_column"`이 열을 제거하는 유일한 방법입니다.
- 모델 문서에는 이런 줄만 들어갑니다. 자식, 핸들러, `style:`, `keys:`는 없습니다.

등록된 패키지의 컴포넌트 디렉터리(`navigator/models/bookmark/bookmark.nml`)에 넣고 빌드합니다.

```sh
./venv/bin/python -m navml build navkit navml navigator
```

빌드는 클래스와 그 필드, `CREATE TABLE` 문을 담은 `bookmark_nml.py`를 씁니다. 메서드는 직접 작성한 절반인 `bookmark.py`에 넣습니다.

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## 쿼리하기

행은 클래스를 통해 사용합니다. 주고받을 세션이나 연결은 없습니다.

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

[`Query`](../../reference/navkit/database.md#query)는 불변이며, 순회하거나 결과를 요청할 때 실행됩니다. `where()`, `order("-field")`(앞에 붙은 `-`는 내림차순), `limit()`, `offset()` 다음에 `all()`, `first()`, `count()`, `exists()`, `values()`, `update()`, `delete()`를 씁니다. 조건은 `field=value`나 `field__op=value`이며, 연산자는 `eq ne lt le gt ge like in`입니다. 이름은 모델과 대조해 검사되고, 모든 값은 매개변수로 전달됩니다.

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

## 트랜잭션과 원시 SQL

각 문은 따로 커밋됩니다. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)은 여러 문을 묶습니다. 전부 되거나 전부 안 되며, 중첩된 트랜잭션은 세이브포인트가 됩니다. [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute)는 쿼리로 표현할 수 없는 것을 위한 출구입니다.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

쓰기는 작으며 루프에서 실행됩니다. 대량 작업은 다른 디스크 작업처럼 스레드로 보냅니다([이벤트 루프](02-event-loop.md)). 연결은 스레드 사이에 공유되며, `transaction()`이 잠금을 잡습니다.

## 파일 열기

[`DATABASE`](../../reference/navkit/database.md#database-1)는 유일한 인스턴스입니다. [`open(path)`](../../reference/navkit/database.md#databaseopen)은 파일을 만들면서 연결하며, 인수가 없으면 `:memory:`를 엽니다. 프로그램의 `main()` 말고는 아무것도 이것을 열지 않습니다. Navigator는 `$XDG_STATE_HOME/navigator/navigator.db`(없으면 `~/.local/state/navigator/navigator.db`)를 쓰고, `nav --database PATH`는 한 세션 동안 다른 파일을 씁니다. `open()` 전에 사용된 모델은 메모리 내 데이터베이스를 얻습니다.

## 모델 바꾸기: 마이그레이션

빌드는 각 모델 테이블의 지문(fingerprint)을 저장합니다. 한 프로세스에서 모델이 처음 사용될 때 그 지문을 파일에 기록된 지문과 비교하며, 둘이 다를 때만 실제 테이블을 살펴보고 최신 상태로 맞춥니다.

- 없는 테이블은 만들어지고, 새 필드는 `ADD COLUMN`이 됩니다.
- 인덱스는 삭제된 뒤 다시 만들어집니다.
- 열 타입이 바뀌었거나 `dropped:`된 열이 있으면 행을 복사하면서 테이블을 다시 만듭니다.
- **모델이 더는 언급하지 않는 열은 유지됩니다.** 그래서 이전 프로그램도 새 파일을 계속 쓸 수 있습니다.

모든 필드에는 기본값이 있으며, 이 덕분에 이전 모델이 쓴 행이 계속 유효합니다. 그러니 테이블을 바꾸려면 `.nml`을 고치고 다시 빌드하십시오. `navml build --check`는 생성된 절반이 오래된 모델을 보고합니다.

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

## 테스트에서

Navigator의 테스트 모음은 테스트마다 새 `:memory:` 데이터베이스를 열기 때문에, 디스크에는 아무것도 닿지 않고 어떤 테스트도 다른 테스트의 행을 보지 않습니다. 파일이 필요한 테스트는 `tmp_path` 아래에 파일을 엽니다. 같은 경로를 다시 열면 재시작을 대신합니다. 플러그인의 테스트는 `navigator.testing.Sandbox`에서 같은 것을 얻습니다([테스트](16-testing.md)).
