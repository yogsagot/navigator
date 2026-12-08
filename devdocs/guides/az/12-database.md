<!-- source: 2fab8761269f -->
# Verilənlər bazası

Tətbiqin yadda saxladığı, parametr olmayan hər şey -- tarixçələr, əlfəcinlər, pəncərələrin mövqeləri -- bir SQLite
faylında saxlanır. Cədvəl `.nml`-də *model sənədi* kimi elan edilir; generasiya olunmuş sinif bütün API-dir. Hər şey
[`navkit.database`](../../reference/navkit/database.md) modulundadır.

## Modeli elan etmək

Model, `.nml` kökü [`Model`](../../reference/navkit/database.md#model)-dən törəyən komponent qovluğudur:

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

- Sahə tipləri: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` sahəni null ola bilən edir.
- Hər sətrin tam ədəd `id`-si var; sahəni belə adlandırmaq olmaz.
- `unique NAME: columns` və `index NAME: columns` indekslər yaradır.
- `dropped: "old_column"` sütunu silməyin yeganə yoludur.
- Model sənədində yalnız bu sətirlər olur: uşaqlar, emaledicilər, `style:` və ya `keys:` yoxdur.

Onu qeydiyyatdan keçmiş paketin komponent qovluğuna qoyun (`navigator/models/bookmark/bookmark.nml`) və qurun:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Qurma sinfi, onun sahələrini və `CREATE TABLE` ifadələrini ehtiva edən `bookmark_nml.py`-ı yazır. Metodlar əl ilə
yazılmış yarıya, `bookmark.py`-a gedir:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Sorğular

Sətirlərlə sinif vasitəsilə işlənir. Ötürüləsi sessiya və ya bağlantı yoxdur.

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

[`Query`](../../reference/navkit/database.md#query) dəyişməzdir və üzərində iterasiya edildikdə və ya nəticə
istənildikdə icra olunur: `where()`, `order("-field")` (öndəki `-` azalan sıradır), `limit()`, `offset()`, sonra
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()` və ya `delete()`. Şərtlər `field=value` və ya
`field__op=value` şəklindədir, `eq ne lt le gt ge like in` ilə. Adlar modelə qarşı yoxlanılır və hər qiymət
parametrdir.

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

## Tranzaksiyalar və xam SQL

Hər ifadə özü commit olunur. [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)
bir neçəsini qruplaşdırır: ya hamısı, ya heç biri; iç-içə olan savepoint olur.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) sorğunun ifadə edə bilmədiyi
şeylər üçün çıxış yoludur.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Yazmalar kiçikdir və dövrdə icra olunur. Toplu iş, digər disk işləri kimi, axına (thread) gedir
([Hadisə dövrü](02-event-loop.md)); bağlantı axınlar arasında paylaşılır və `transaction()` kilid saxlayır.

## Faylı açmaq

[`DATABASE`](../../reference/navkit/database.md#database-1) yeganə nümunədir.
[`open(path)`](../../reference/navkit/database.md#databaseopen) faylı yaradaraq qoşulur; arqumentsiz `:memory:`-ni
açır. Onu proqramın `main()`-indən başqa heç nə açmır: Navigator
`$XDG_STATE_HOME/navigator/navigator.db` (əks halda `~/.local/state/navigator/navigator.db`) faylını, bir sessiya
üçün isə `nav --database PATH` başqa faylı istifadə edir. Hər hansı `open()`-dan əvvəl istifadə olunan model yaddaşdakı
verilənlər bazası alır.

## Modeli dəyişmək: miqrasiya

Qurma hər modelin cədvəlinin barmaq izini saxlayır. Model prosesdə ilk dəfə istifadə olunanda onun barmaq izi faylda
qeyd olunmuşla müqayisə edilir; yalnız fərqli olduqda canlı cədvəl yoxlanılır və aktual vəziyyətə gətirilir:

- çatışmayan cədvəl yaradılır, yeni sahə `ADD COLUMN` olur,
- indekslər silinib yenidən yaradılır,
- dəyişmiş sütun tipi və ya `dropped:` sütunu sətirləri köçürərək cədvəli yenidən qurur,
- **modelin artıq çəkmədiyi sütun saxlanılır**, beləliklə köhnə proqram yeni faylı hələ də istifadə edə bilir.

Hər sahənin standart qiyməti var və köhnə modelin yazdığı sətirlərin etibarlı qalmasını təmin edən də budur. Beləliklə,
cədvəli dəyişmək üçün `.nml`-i redaktə edib yenidən qurun: `navml build --check` generasiya olunmuş yarısı köhnəlmiş
modeli bildirir.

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

## Testlərdə

Navigator-un test dəsti hər testin ətrafında təzə `:memory:` verilənlər bazası açır, beləliklə heç nə diskə çatmır və
heç bir test başqasının sətirlərini görmür. Fayla ehtiyacı olan test onu `tmp_path` altında açır; eyni yolu yenidən
açmaq yenidən başlatmanı əvəz edir. Plaginin testləri eyni şeyi `navigator.testing.Sandbox`-dan alır
([Testləşdirmə](16-testing.md)).
