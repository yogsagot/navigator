<!-- source: 2fab8761269f -->
# Տվյալների բազան

Այն, ինչ հավելվածը հիշում է և որը կարգավորում չէ՝ պատմություններ, էջանիշեր, պատուհանների դիրքեր, ապրում է մեկ SQLite ֆայլում։ Աղյուսակը հայտարարվում է որպես *մոդելի փաստաթուղթ* `.nml`-ում. գեներացված դասը ամբողջ API-ն է։ Ամեն ինչ գտնվում է [`navkit.database`](../../reference/navkit/database.md)-ում։

## Մոդելի հայտարարում

Մոդելը բաղադրիչի թղթապանակ է, որի `.nml` արմատը ընդլայնում է [`Model`](../../reference/navkit/database.md#model)-ը․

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

- Դաշտերի տիպերը՝ `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`։ `| None`-ը դաշտը դարձնում է nullable (NULL ընդունող)։
- Յուրաքանչյուր տող ունի ամբողջ թվային `id`. դաշտը չի կարող այդպես կոչվել։
- `unique NAME: columns`-ը և `index NAME: columns`-ը ստեղծում են ինդեքսներ։
- `dropped: "old_column"`-ը սյունակ հեռացնելու միակ ձևն է։
- Մոդելի փաստաթուղթը պարունակում է միայն այս տողերը՝ ոչ զավակներ, ոչ մշակիչներ, ոչ `style:` կամ `keys:`։

Դրեք այն գրանցված փաթեթի բաղադրիչի թղթապանակում (`navigator/models/bookmark/bookmark.nml`) և կառուցեք․

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Կառուցումը գրում է `bookmark_nml.py`՝ դասով, նրա դաշտերով և `CREATE TABLE` հրահանգներով։ Մեթոդները դրվում են ձեռքով գրված կեսում՝ `bookmark.py`․

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Հարցումներ

Տողերն օգտագործվում են դասի միջոցով։ Սեսիա կամ միացում փոխանցելու կարիք չկա։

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

[`Query`](../../reference/navkit/database.md#query)-ն անփոփոխ է և կատարվում է, երբ այն իտերացվում է կամ նրանից արդյունք են խնդրում՝ `where()`, `order("-field")` (սկզբի `-`-ը նշանակում է նվազման կարգ), `limit()`, `offset()`, ապա `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` կամ `delete()`։ Պայմաններն են `field=value` կամ `field__op=value`, որտեղ op-ը `eq ne lt le gt ge like in`-ից է։ Անունները ստուգվում են մոդելի համեմատ, և յուրաքանչյուր արժեք պարամետր է։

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

## Տրանզակցիաներ և հում SQL

Յուրաքանչյուր հրահանգ ինքնուրույն է commit արվում։ [`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction)-ը խմբավորում է մի քանիսը՝ ամբողջը կամ ոչինչ, իսկ ներդրված տրանզակցիան դառնում է savepoint։ [`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute)-ը ելքն է այն դեպքերի համար, որոնք հարցումը չի կարող արտահայտել։

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Գրառումները փոքր են և կատարվում են ցիկլում։ Զանգվածային աշխատանքը տեղափոխվում է հոսք (thread), ինչպես սկավառակի ցանկացած այլ աշխատանք ([Իրադարձությունների ցիկլը](02-event-loop.md)). միացումը ընդհանուր է հոսքերի միջև, և `transaction()`-ը կողպեք է պահում։

## Ֆայլի բացում

[`DATABASE`](../../reference/navkit/database.md#database-1)-ը միակ նմուշն է։ [`open(path)`](../../reference/navkit/database.md#databaseopen)-ը միանում է՝ ստեղծելով ֆայլը. առանց արգումենտի այն բացում է `:memory:`։ Այն բացում է միայն ծրագրի `main()`-ը. Navigator-ը օգտագործում է `$XDG_STATE_HOME/navigator/navigator.db` (այլապես `~/.local/state/navigator/navigator.db`), իսկ `nav --database PATH`-ը՝ մեկ այլ ֆայլ մեկ սեսիայի համար։ Ցանկացած `open()`-ից առաջ օգտագործված մոդելը ստանում է հիշողության մեջ գտնվող տվյալների բազա։

## Մոդելի փոփոխում. միգրացիա

Կառուցումը պահում է յուրաքանչյուր մոդելի աղյուսակի մատնահետքը։ Երբ մոդելը պրոցեսում առաջին անգամ է օգտագործվում, նրա մատնահետքը համեմատվում է ֆայլում գրանցվածի հետ. միայն եթե դրանք տարբեր են, կենդանի աղյուսակը զննվում և արդիականացվում է․

- բացակայող աղյուսակը ստեղծվում է, նոր դաշտը դառնում է `ADD COLUMN`,
- ինդեքսները ջնջվում և նորից ստեղծվում են,
- սյունակի փոխված տիպը կամ `dropped:` սյունակը վերակառուցում է աղյուսակը՝ պատճենելով տողերը,
- **սյունակը, որը մոդելն այլևս չի նշում, պահպանվում է**, որպեսզի ավելի հին ծրագիրը դեռ կարողանա օգտագործել ավելի նոր ֆայլը։

Յուրաքանչյուր դաշտ ունի լռելյայն արժեք, և դա է թույլ տալիս, որ ավելի հին մոդելի գրած տողերը մնան վավեր։ Այսպիսով, աղյուսակը փոխելու համար խմբագրեք `.nml`-ը և վերակառուցեք. `navml build --check`-ը հայտնում է այն մոդելի մասին, որի գեներացված կեսը հնացել է։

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

## Թեստերում

Navigator-ի թեստերի հավաքածուն յուրաքանչյուր թեստի համար բացում է նոր `:memory:` տվյալների բազա, ուստի ոչինչ չի հասնում սկավառակին, և ոչ մի թեստ չի տեսնում մյուսի տողերը։ Ֆայլի կարիք ունեցող թեստը այն բացում է `tmp_path`-ի տակ. նույն ուղու կրկնակի բացումը փոխարինում է վերագործարկմանը։ Հավելման թեստերը նույնը ստանում են `navigator.testing.Sandbox`-ից ([Թեստավորում](16-testing.md))։
