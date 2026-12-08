<!-- source: 2fab8761269f -->
# Basis data

Apa yang diingat sebuah aplikasi yang bukan pengaturan -- riwayat, markah, posisi jendela -- disimpan dalam satu
berkas SQLite. Sebuah tabel dideklarasikan sebagai *dokumen model* dalam `.nml`; kelas yang dibangkitkan adalah
seluruh API-nya. Semuanya ada di [`navkit.database`](../../reference/navkit/database.md).

## Mendeklarasikan model

Model adalah sebuah direktori komponen yang akar `.nml`-nya merupakan turunan
[`Model`](../../reference/navkit/database.md#model):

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

- Tipe field: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` membuat sebuah field nullable.
- Setiap baris memiliki `id` bilangan bulat; tidak ada field yang boleh dinamai demikian.
- `unique NAME: columns` dan `index NAME: columns` membuat indeks.
- `dropped: "old_column"` adalah satu-satunya cara untuk menghapus sebuah kolom.
- Dokumen model hanya berisi baris-baris ini: tanpa anak, handler, `style:`, atau `keys:`.

Letakkan di direktori komponen sebuah paket yang terdaftar (`navigator/models/bookmark/bookmark.nml`) lalu bangun:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Build menulis `bookmark_nml.py` berisi kelas itu, field-field-nya, dan pernyataan `CREATE TABLE`. Metode ditempatkan
di bagian yang ditulis tangan, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Kueri

Baris dipakai melalui kelasnya. Tidak ada sesi atau koneksi yang perlu diteruskan ke sana kemari.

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

Sebuah [`Query`](../../reference/navkit/database.md#query) bersifat immutable dan dijalankan saat diiterasi atau
saat hasilnya diminta: `where()`, `order("-field")` (`-` di depan berarti menurun), `limit()`, `offset()`, lalu
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()`, atau `delete()`. Kondisi berbentuk `field=value`
atau `field__op=value` dengan `eq ne lt le gt ge like in`. Nama-nama diperiksa terhadap model, dan setiap nilai
adalah parameter.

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

Setiap pernyataan di-commit dengan sendirinya.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) mengelompokkan beberapa pernyataan:
semua atau tidak sama sekali, dan transaksi bersarang menjadi savepoint.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) adalah jalan keluar untuk hal
yang tidak dapat diungkapkan oleh kueri.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Penulisan berukuran kecil dan berjalan di event loop. Pekerjaan massal dipindahkan ke thread seperti pekerjaan disk
lainnya ([Event loop](02-event-loop.md)); koneksi dipakai bersama oleh berbagai thread, dan `transaction()` memegang
sebuah kunci (lock).

## Membuka berkas

[`DATABASE`](../../reference/navkit/database.md#database-1) adalah satu-satunya instans.
[`open(path)`](../../reference/navkit/database.md#databaseopen) membuka koneksi dan membuat berkasnya; tanpa argumen,
yang dibuka adalah `:memory:`. Tidak ada yang membukanya selain `main()` program: Navigator memakai
`$XDG_STATE_HOME/navigator/navigator.db` (atau `~/.local/state/navigator/navigator.db`), dan
`nav --database PATH` memakai berkas lain untuk satu sesi. Model yang dipakai sebelum ada `open()` mendapatkan basis
data di memori.

## Mengubah model: migrasi

Build menyimpan sidik jari (fingerprint) tabel setiap model. Pertama kali sebuah model dipakai dalam suatu proses,
sidik jarinya dibandingkan dengan yang tercatat di berkas; hanya jika keduanya berbeda, tabel yang ada diperiksa dan
diperbarui:

- tabel yang tidak ada dibuat, field baru menjadi `ADD COLUMN`,
- indeks dihapus lalu dibuat ulang,
- tipe kolom yang berubah, atau kolom `dropped:`, membangun ulang tabel sambil menyalin baris-barisnya,
- **kolom yang tidak lagi disebut oleh model tetap disimpan**, sehingga program yang lebih lama masih dapat memakai
  berkas yang lebih baru.

Setiap field memiliki nilai bawaan, dan itulah yang membuat baris yang ditulis oleh model lama tetap valid. Jadi,
untuk mengubah sebuah tabel, sunting `.nml` lalu bangun ulang: `navml build --check` melaporkan model yang bagian
hasil generatornya sudah usang.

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

## Dalam tes

Rangkaian tes Navigator membuka basis data `:memory:` yang baru di sekitar setiap tes, sehingga tidak ada yang
sampai ke disk dan tidak ada tes yang melihat baris milik tes lain. Tes yang memerlukan berkas membukanya di bawah
`tmp_path`; membuka path yang sama lagi berperan sebagai restart. Tes sebuah plugin mendapatkan hal yang sama dari
`navigator.testing.Sandbox` ([Pengujian](16-testing.md)).
