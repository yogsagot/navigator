<!-- source: 2fab8761269f -->
# Baza danych

To, co aplikacja zapamiętuje, a co nie jest ustawieniem -- historie, zakładki, położenia okien -- znajduje się w jednym
pliku SQLite. Tabelę deklaruje się jako *dokument modelu* w `.nml`; wygenerowana klasa to całe API. Wszystko jest w
[`navkit.database`](../../reference/navkit/database.md).

## Deklarowanie modelu

Model to katalog komponentu, którego korzeń `.nml` rozszerza [`Model`](../../reference/navkit/database.md#model):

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

- Typy pól: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` sprawia, że pole dopuszcza NULL.
- Każdy wiersz ma całkowitoliczbowe `id`; pole nie może się tak nazywać.
- `unique NAME: columns` i `index NAME: columns` tworzą indeksy.
- `dropped: "old_column"` to jedyny sposób na usunięcie kolumny.
- Dokument modelu zawiera tylko takie wiersze: żadnych dzieci, procedur obsługi, `style:` ani `keys:`.

Umieść go w katalogu komponentu zarejestrowanego pakietu (`navigator/models/bookmark/bookmark.nml`) i zbuduj:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

Budowanie zapisuje `bookmark_nml.py` z klasą, jej polami i instrukcjami `CREATE TABLE`. Metody trafiają do ręcznie
pisanej połowy, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Zapytania

Z wierszy korzysta się przez klasę. Nie ma sesji ani połączenia do przekazywania.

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

[`Query`](../../reference/navkit/database.md#query) jest niezmienne i wykonuje się, gdy jest iterowane lub gdy prosi
się o wyniki: `where()`, `order("-field")` (wiodący `-` oznacza malejąco), `limit()`, `offset()`, a potem `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` albo `delete()`. Warunki to `field=value` lub
`field__op=value` z `eq ne lt le gt ge like in`. Nazwy są sprawdzane względem modelu, a każda wartość jest parametrem.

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

## Transakcje i surowy SQL

Każda instrukcja zatwierdza się sama.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) grupuje kilka: wszystko albo nic, a
zagnieżdżona staje się punktem zapisu (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) to wyjście awaryjne dla tego,
czego zapytanie nie potrafi wyrazić.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Zapisy są małe i wykonują się w pętli. Praca hurtowa trafia do wątku jak każda inna praca na dysku
([Pętla zdarzeń](02-event-loop.md)); połączenie jest współdzielone między wątkami, a `transaction()` trzyma blokadę.

## Otwieranie pliku

[`DATABASE`](../../reference/navkit/database.md#database-1) to jedyna instancja.
[`open(path)`](../../reference/navkit/database.md#databaseopen) łączy się, tworząc plik; bez argumentu otwiera
`:memory:`. Nic poza `main()` programu jej nie otwiera: Navigator używa
`$XDG_STATE_HOME/navigator/navigator.db` (w przeciwnym razie `~/.local/state/navigator/navigator.db`), a
`nav --database PATH` innego pliku na jedną sesję. Model użyty przed jakimkolwiek `open()` dostaje bazę danych w
pamięci.

## Zmiana modelu: migracja

Budowanie zapisuje odcisk tabeli każdego modelu. Gdy model zostanie w procesie użyty po raz pierwszy, jego odcisk jest
porównywany z tym zapisanym w pliku; tylko gdy się różnią, żywa tabela jest badana i doprowadzana do aktualnego stanu:

- brakująca tabela jest tworzona, nowe pole staje się `ADD COLUMN`,
- indeksy są usuwane i tworzone na nowo,
- zmieniony typ kolumny albo kolumna `dropped:` powoduje przebudowanie tabeli z kopiowaniem wierszy,
- **kolumna, o której model już nie wspomina, zostaje zachowana**, aby starszy program mógł nadal używać nowszego
  pliku.

Każde pole ma wartość domyślną i to dzięki niej wiersze zapisane przez starszy model pozostają poprawne. Aby więc
zmienić tabelę, wyedytuj `.nml` i zbuduj ponownie: `navml build --check` zgłasza model, którego wygenerowana połowa
jest nieaktualna.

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

## W testach

Zestaw testów Navigatora otwiera świeżą bazę danych `:memory:` wokół każdego testu, więc nic nie trafia na dysk i żaden
test nie widzi wierszy innego. Test, który potrzebuje pliku, otwiera go w `tmp_path`; ponowne otwarcie tej samej ścieżki
zastępuje ponowne uruchomienie. Testy wtyczki dostają to samo od `navigator.testing.Sandbox`
([Testowanie](16-testing.md)).
