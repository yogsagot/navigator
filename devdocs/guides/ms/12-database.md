<!-- source: 2fab8761269f -->
# Pangkalan data

Apa yang diingati oleh aplikasi yang bukan tetapan -- sejarah, tanda buku, kedudukan tetingkap -- disimpan dalam satu fail SQLite. Jadual diisytiharkan sebagai *dokumen model* dalam `.nml`; kelas yang dijana ialah keseluruhan API. Semuanya terdapat dalam [`navkit.database`](../../reference/navkit/database.md).

## Mengisytiharkan model

Model ialah direktori komponen yang akar `.nml`nya melanjutkan [`Model`](../../reference/navkit/database.md#model):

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

- Jenis medan: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` menjadikan medan boleh null.
- Setiap baris mempunyai `id` integer; medan tidak boleh dinamakan begitu.
- `unique NAME: columns` dan `index NAME: columns` mencipta indeks.
- `dropped: "old_column"` ialah satu-satunya cara untuk membuang lajur.
- Dokumen model hanya memegang baris-baris ini: tiada anak, pengendali, `style:` atau `keys:`.

Letakkannya dalam direktori komponen sebuah pakej berdaftar (`navigator/models/bookmark/bookmark.nml`) dan bina:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Binaan menulis `bookmark_nml.py` dengan kelas itu, medannya dan pernyataan `CREATE TABLE`. Kaedah diletakkan dalam separuh tulisan tangan, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Membuat pertanyaan

Baris digunakan melalui kelas. Tiada sesi atau sambungan yang perlu dihantar ke sana ke mari.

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

Sebuah [`Query`](../../reference/navkit/database.md#query) tidak boleh diubah dan dijalankan apabila diiterasi atau apabila hasilnya diminta: `where()`, `order("-field")` (`-` di hadapan bermaksud menurun), `limit()`, `offset()`, kemudian `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` atau `delete()`. Syarat ialah `field=value` atau `field__op=value` dengan `eq ne lt le gt ge like in`. Nama disemak berbanding model dan setiap nilai ialah parameter.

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

## Transaksi dan SQL mentah

Setiap pernyataan melakukan commit dengan sendirinya. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) mengumpulkan beberapa pernyataan: semua atau tiada, dan transaksi bersarang menjadi savepoint. [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) ialah jalan keluar untuk apa yang tidak dapat dinyatakan oleh pertanyaan.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Penulisan adalah kecil dan dijalankan pada gelung. Kerja pukal dihantar ke thread seperti kerja cakera yang lain ([Gelung peristiwa](02-event-loop.md)); sambungan dikongsi antara thread, dan `transaction()` memegang kunci.

## Membuka fail

[`DATABASE`](../../reference/navkit/database.md#database-1) ialah satu-satunya tika. [`open(path)`](../../reference/navkit/database.md#databaseopen) menyambung, mencipta fail itu; tanpa argumen ia membuka `:memory:`. Tiada apa yang membukanya kecuali `main()` program: Navigator menggunakan `$XDG_STATE_HOME/navigator/navigator.db` (jika tidak, `~/.local/state/navigator/navigator.db`), dan `nav --database PATH` fail lain untuk satu sesi. Model yang digunakan sebelum sebarang `open()` mendapat pangkalan data dalam memori.

## Mengubah model: migrasi

Binaan menyimpan cap jari jadual setiap model. Kali pertama sesuatu model digunakan dalam sesuatu proses, cap jarinya dibandingkan dengan yang direkodkan dalam fail; hanya apabila kedua-duanya berbeza, jadual sebenar diperiksa dan dikemas kini:

- jadual yang tiada dicipta, medan baharu menjadi `ADD COLUMN`,
- indeks digugurkan dan dicipta semula,
- jenis lajur yang berubah, atau lajur `dropped:`, membina semula jadual sambil menyalin baris-barisnya,
- **lajur yang tidak lagi disebut oleh model dikekalkan**, supaya program yang lebih lama masih boleh menggunakan fail yang lebih baharu.

Setiap medan mempunyai nilai lalai, dan itulah yang membolehkan baris yang ditulis oleh model yang lebih lama kekal sah. Jadi untuk mengubah jadual, sunting `.nml` dan bina semula: `navml build --check` melaporkan model yang separuh janaannya sudah lapuk.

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

## Dalam ujian

Suite ujian Navigator membuka pangkalan data `:memory:` yang baharu bagi setiap ujian, jadi tiada apa yang sampai ke cakera dan tiada ujian yang melihat baris ujian lain. Ujian yang memerlukan fail membukanya di bawah `tmp_path`; membuka laluan yang sama sekali lagi menggantikan permulaan semula. Ujian pemalam mendapat perkara yang sama daripada `navigator.testing.Sandbox` ([Pengujian](16-testing.md)).
