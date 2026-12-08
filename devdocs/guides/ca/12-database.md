<!-- source: 2fab8761269f -->
# La base de dades

El que una aplicació recorda i no és un paràmetre -- historials, marcadors, posicions de finestres -- viu en un sol
fitxer SQLite. Una taula es declara com a *document de model* en `.nml`; la classe generada és tota l'API. Tot és a
[`navkit.database`](../../reference/navkit/database.md).

## Declarar un model

Un model és un directori de component l'arrel `.nml` del qual estén [`Model`](../../reference/navkit/database.md#model):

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

- Tipus de camp: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` fa que un camp admeti nul.
- Cada fila té un `id` enter; cap camp no es pot dir així.
- `unique NAME: columns` i `index NAME: columns` creen índexs.
- `dropped: "old_column"` és l'única manera de treure una columna.
- Un document de model només conté aquestes línies: ni fills, ni gestors, ni `style:` ni `keys:`.

Poseu-lo en un directori de component d'un paquet registrat (`navigator/models/bookmark/bookmark.nml`) i construïu:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

La construcció escriu `bookmark_nml.py` amb la classe, els seus camps i les sentències `CREATE TABLE`. Els mètodes van
a la meitat escrita a mà, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Consultes

Les files es fan servir a través de la classe. No hi ha cap sessió ni connexió que calgui anar passant.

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

Una [`Query`](../../reference/navkit/database.md#query) és immutable i s'executa quan s'hi itera o se'n demanen
resultats: `where()`, `order("-field")` (un `-` inicial és descendent), `limit()`, `offset()`, i després `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` o `delete()`. Les condicions són `field=value` o
`field__op=value` amb `eq ne lt le gt ge like in`. Els noms es comproven contra el model i cada valor és un
paràmetre.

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

## Transaccions i SQL directe

Cada sentència es confirma per si sola.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) n'agrupa diverses: tot o res, i una
d'imbricada esdevé un punt de desament (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) és la sortida per al que una
consulta no pot expressar.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Les escriptures són petites i s'executen al bucle. La feina massiva va a un fil com qualsevol altra feina de disc
([El bucle d'esdeveniments](02-event-loop.md)); la connexió es comparteix entre fils, i `transaction()` reté un
bloqueig.

## Obrir el fitxer

[`DATABASE`](../../reference/navkit/database.md#database-1) és l'única instància.
[`open(path)`](../../reference/navkit/database.md#databaseopen) s'hi connecta i crea el fitxer; sense cap argument obre
`:memory:`. Res no l'obre tret del `main()` del programa: Navigator fa servir
`$XDG_STATE_HOME/navigator/navigator.db` (o, si no, `~/.local/state/navigator/navigator.db`), i
`nav --database PATH` un altre fitxer per a una sessió. Un model usat abans de cap `open()` rep una base de dades en
memòria.

## Canviar un model: migració

La construcció desa una empremta de la taula de cada model. La primera vegada que s'usa un model en un procés, la
seva empremta es compara amb la registrada al fitxer; només quan difereixen s'examina la taula real i es posa al dia:

- una taula que falta es crea, un camp nou esdevé `ADD COLUMN`,
- els índexs s'eliminen i es tornen a crear,
- un tipus de columna canviat, o una columna `dropped:`, reconstrueix la taula copiant-ne les files,
- **una columna que el model ja no esmenta es conserva**, perquè un programa més antic encara pugui fer servir un
  fitxer més nou.

Cada camp té un valor per defecte, i això és el que permet que les files escrites per un model més antic continuïn
sent vàlides. Així doncs, per canviar una taula, editeu el `.nml` i torneu a construir: `navml build --check` informa
d'un model la meitat generada del qual ha quedat desfasada.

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

## A les proves

La suite de Navigator obre una base de dades `:memory:` nova al voltant de cada prova, de manera que res no arriba al
disc i cap prova no veu les files d'una altra. Una prova que necessita un fitxer n'obre un sota `tmp_path`; tornar a
obrir el mateix camí fa les vegades d'un reinici. Les proves d'un connector obtenen el mateix de
`navigator.testing.Sandbox` ([Proves](16-testing.md)).
