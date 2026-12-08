<!-- source: 2fab8761269f -->
# მონაცემთა ბაზა

ყველაფერი, რასაც აპლიკაცია იმახსოვრებს და პარამეტრი არ არის — ისტორიები, სანიშნეები, ფანჯრების პოზიციები —
ერთ SQLite ფაილში ინახება. ცხრილი გამოცხადდება როგორც *მოდელის დოკუმენტი* `.nml` ფაილში; გენერირებული კლასი მთელი
API არის. ყველაფერი მოდულშია [`navkit.database`](../../reference/navkit/database.md).

## მოდელის გამოცხადება

მოდელი არის კომპონენტის საქაღალდე, რომლის `.nml` ფაილის ფესვი აფართოებს კლასს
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

- ველების ტიპები: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` ველში NULL მნიშვნელობას დასაშვებს ხდის.
- ყოველ რიგს აქვს მთელრიცხვა `id`; ველს ეს სახელი არ შეიძლება ერქვას.
- `unique NAME: columns` და `index NAME: columns` ინდექსებს ქმნის.
- `dropped: "old_column"` სვეტის წაშლის ერთადერთი გზაა.
- მოდელის დოკუმენტი მხოლოდ ამ ხაზებს შეიცავს: არც შვილებს, არც დამმუშავებლებს, არც `style:` ან `keys:` ბლოკებს.

ჩადეთ იგი რეგისტრირებული პაკეტის კომპონენტის საქაღალდეში (`navigator/models/bookmark/bookmark.nml`) და ააგეთ:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

აგება წერს ფაილს `bookmark_nml.py` კლასით, მისი ველებითა და `CREATE TABLE` ბრძანებებით. მეთოდები იწერება ხელით
დაწერილ ნახევარში, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## მოთხოვნები

რიგებთან მუშაობა კლასის მეშვეობით ხდება. სესია ან კავშირი, რომელიც უნდა გადასცეთ, არ არსებობს.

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

[`Query`](../../reference/navkit/database.md#query) უცვლელია და სრულდება, როცა მასზე იტერაცია ხდება ან შედეგებს
სთხოვენ: `where()`, `order("-field")` (წინ მდგარი `-` კლებადობით ალაგებს), `limit()`, `offset()`, შემდეგ `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` ან `delete()`. პირობებია `field=value` ან
`field__op=value`, სადაც op არის `eq ne lt le gt ge like in`. სახელები მოწმდება მოდელთან და ყოველი მნიშვნელობა
პარამეტრად გადაეცემა.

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

## ტრანზაქციები და უშუალო SQL

ყოველი ბრძანება თავისით ფიქსირდება (commit). [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)
რამდენიმეს აერთიანებს: ყველაფერი ან არაფერი, ხოლო ჩადგმული ტრანზაქცია შენახვის წერტილად (savepoint) იქცევა.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) არის გამოსავალი იმისთვის, რისი
თქმაც მოთხოვნას არ შეუძლია.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

ჩაწერები მცირეა და ციკლზე სრულდება. მასობრივი სამუშაო ნაკადში გადადის, როგორც დისკთან ნებისმიერი სხვა მუშაობა
([მოვლენების ციკლი](02-event-loop.md)); კავშირი ნაკადებს შორის საერთოა, ხოლო `transaction()` ბლოკირებას იჭერს.

## ფაილის გახსნა

[`DATABASE`](../../reference/navkit/database.md#database-1) ერთადერთი ეგზემპლარია.
[`open(path)`](../../reference/navkit/database.md#databaseopen) უკავშირდება ფაილს და საჭიროებისას ქმნის მას;
არგუმენტის გარეშე ხსნის `:memory:` ბაზას. მას არაფერი ხსნის პროგრამის `main()` ფუნქციის გარდა: Navigator იყენებს
ფაილს `$XDG_STATE_HOME/navigator/navigator.db` (სხვაგვარად `~/.local/state/navigator/navigator.db`), ხოლო
`nav --database PATH` ერთი სესიისთვის სხვა ფაილს. მოდელი, რომელიც რომელიმე `open()` გამოძახებამდე გამოიყენება,
მეხსიერებაში მყოფ მონაცემთა ბაზას იღებს.

## მოდელის შეცვლა: მიგრაცია

აგება ყოველი მოდელის ცხრილის ანაბეჭდს (fingerprint) ინახავს. როცა პროცესში მოდელი პირველად გამოიყენება, მისი
ანაბეჭდი ფაილში ჩაწერილს ედარება; მხოლოდ მაშინ, როცა ისინი განსხვავდება, ხდება ცოცხალი ცხრილის შემოწმება და
განახლება:

- ცხრილი, რომელიც აკლია, იქმნება, ახალი ველი ხდება `ADD COLUMN`,
- ინდექსები იშლება და თავიდან იქმნება,
- სვეტის შეცვლილი ტიპი ან `dropped:` სვეტი ცხრილს თავიდან აგებს რიგების გადაწერით,
- **სვეტი, რომელსაც მოდელი აღარ ახსენებს, რჩება**, რათა ძველ პროგრამას ახალი ფაილის გამოყენება კვლავ შეეძლოს.

ყოველ ველს აქვს ნაგულისხმევი მნიშვნელობა და სწორედ ეს ტოვებს ძველი მოდელის ჩაწერილ რიგებს მართებულად. ამიტომ
ცხრილის შესაცვლელად შეასწორეთ `.nml` და ხელახლა ააგეთ: `navml build --check` აცნობებს მოდელს, რომლის გენერირებული
ნახევარი მოძველებულია.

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

## ტესტებში

Navigator თავის ტესტების ნაკრებში ყოველი ტესტის გარშემო ახალ `:memory:` ბაზას ხსნის, ამიტომ დისკამდე არაფერი აღწევს და
არცერთი ტესტი სხვის რიგებს ვერ ხედავს. ტესტი, რომელსაც ფაილი სჭირდება, მას საქაღალდეში `tmp_path` ხსნის; იმავე გზის
ხელახლა გახსნა გადატვირთვას ცვლის. დანამატის ტესტები იგივეს იღებს კლასისგან `navigator.testing.Sandbox`
([ტესტირება](16-testing.md)).
