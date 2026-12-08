<!-- source: 2fab8761269f -->
# Veritabanı

Bir uygulamanın ayar olmayan, hatırladığı şeyler (geçmişler, yer imleri, pencere konumları) tek bir SQLite dosyasında
yaşar. Bir tablo `.nml` içinde bir *model belgesi* olarak bildirilir; üretilen sınıf API'nin tamamıdır. Her şey
[`navkit.database`](../../reference/navkit/database.md) içindedir.

## Bir model bildirmek

Bir model, `.nml` kökü [`Model`](../../reference/navkit/database.md#model) sınıfını genişleten bir bileşen dizinidir:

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

- Alan türleri: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` bir alanı boş bırakılabilir
  (nullable) yapar.
- Her satırın tamsayı bir `id` değeri vardır; hiçbir alan bu adı alamaz.
- `unique NAME: columns` ve `index NAME: columns` dizin (index) oluşturur.
- `dropped: "old_column"` bir sütunu kaldırmanın tek yoludur.
- Bir model belgesi yalnızca bu satırları içerir: alt öğe, işleyici, `style:` ya da `keys:` yoktur.

Onu kayıtlı bir paketin bileşen dizinine (`navigator/models/bookmark/bookmark.nml`) koyun ve derleyin:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Derleme, sınıfı, alanlarını ve `CREATE TABLE` deyimlerini içeren `bookmark_nml.py` dosyasını yazar. Metotlar elle
yazılmış yarıya, `bookmark.py` dosyasına girer:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Sorgulamak

Satırlar sınıf üzerinden kullanılır. Ortalıkta dolaştırılacak bir oturum ya da bağlantı yoktur.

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

Bir [`Query`](../../reference/navkit/database.md#query) değişmezdir ve üzerinde dolaşıldığında ya da sonuçları
istendiğinde çalışır: `where()`, `order("-field")` (baştaki `-` azalan sıra demektir), `limit()`, `offset()`, ardından
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()` ya da `delete()`. Koşullar `field=value` ya da
`field__op=value` biçimindedir; işleçler `eq ne lt le gt ge like in`. Adlar modele karşı denetlenir ve her değer bir
parametredir.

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

## İşlemler (transaction) ve ham SQL

Her deyim kendi başına işlenir (commit).
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) birkaç deyimi gruplar: ya hepsi ya
hiçbiri; iç içe olan bir işlem bir kayıt noktası (savepoint) olur.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute), bir sorgunun ifade edemediği
şeyler için çıkış yoludur.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Yazmalar küçüktür ve döngü üzerinde çalışır. Toplu işler, diskteki her iş gibi bir iş parçacığına gider ([Olay
döngüsü](02-event-loop.md)); bağlantı iş parçacıkları arasında paylaşılır ve `transaction()` bir kilit tutar.

## Dosyayı açmak

[`DATABASE`](../../reference/navkit/database.md#database-1) tek örnektir.
[`open(path)`](../../reference/navkit/database.md#databaseopen) dosyayı oluşturarak bağlanır; argümansız çağrıldığında
`:memory:` açar. Onu programın `main()` işlevinden başka hiçbir şey açmaz: Navigator
`$XDG_STATE_HOME/navigator/navigator.db` (yoksa `~/.local/state/navigator/navigator.db`) dosyasını,
`nav --database PATH` ise tek bir oturum için başka bir dosyayı kullanır. Herhangi bir `open()` çağrısından önce
kullanılan bir model, bellekte bir veritabanı alır.

## Bir modeli değiştirmek: geçiş

Derleme her modelin tablosunun bir parmak izini saklar. Bir model bir süreçte ilk kez kullanıldığında, parmak izi
dosyada kayıtlı olanla karşılaştırılır; canlı tablo yalnızca ikisi farklıysa incelenir ve güncellenir:

- eksik bir tablo oluşturulur, yeni bir alan `ADD COLUMN` olur,
- dizinler silinip yeniden oluşturulur,
- türü değişmiş ya da `dropped:` ile işaretlenmiş bir sütun, satırlar kopyalanarak tablonun yeniden kurulmasına yol
  açar,
- **modelin artık anmadığı bir sütun korunur**, böylece daha eski bir program daha yeni bir dosyayı kullanmaya devam
  edebilir.

Her alanın bir varsayılan değeri vardır; daha eski bir modelin yazdığı satırların geçerli kalmasını sağlayan budur.
Dolayısıyla bir tabloyu değiştirmek için `.nml` dosyasını düzenleyin ve yeniden derleyin: `navml build --check`,
üretilmiş yarısı eskimiş bir modeli bildirir.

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

## Testlerde

Navigator'ın test takımı her testin çevresinde yeni bir `:memory:` veritabanı açar; böylece hiçbir şey diske ulaşmaz
ve hiçbir test bir başkasının satırlarını görmez. Bir dosyaya ihtiyaç duyan bir test, `tmp_path` altında bir dosya
açar; aynı yolu yeniden açmak bir yeniden başlatmanın yerini tutar. Bir eklentinin testleri aynısını
`navigator.testing.Sandbox`'tan alır ([Test etme](16-testing.md)).
