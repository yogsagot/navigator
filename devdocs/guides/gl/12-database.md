<!-- source: 2fab8761269f -->
# A base de datos

O que unha aplicación lembra e non é configuración -- historiais, marcadores, posicións das xanelas -- vive nun único
ficheiro SQLite. Unha táboa declárase como un *documento de modelo* en `.nml`; a clase xerada é toda a API. Todo está
en [`navkit.database`](../../reference/navkit/database.md).

## Declarar un modelo

Un modelo é un directorio de compoñente cuxa raíz `.nml` estende [`Model`](../../reference/navkit/database.md#model):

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

- Tipos de campo: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` fai que un campo admita NULL.
- Cada fila ten un `id` enteiro; ningún campo pode chamarse así.
- `unique NAME: columns` e `index NAME: columns` crean índices.
- `dropped: "old_column"` é a única maneira de eliminar unha columna.
- Un documento de modelo só contén estas liñas: nin fillos, nin manexadores, nin `style:` nin `keys:`.

Póñao nun directorio de compoñente dun paquete rexistrado (`navigator/models/bookmark/bookmark.nml`) e constrúa:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

A construción escribe `bookmark_nml.py` coa clase, os seus campos e as sentenzas `CREATE TABLE`. Os métodos van na
metade escrita a man, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Consultas

As filas úsanse a través da clase. Non hai sesión nin conexión que pasar dun lado a outro.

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

Unha [`Query`](../../reference/navkit/database.md#query) é inmutable e execútase cando se percorre ou cando se lle piden
resultados: `where()`, `order("-field")` (un `-` inicial é descendente), `limit()`, `offset()`, e despois `all()`,
`first()`, `count()`, `exists()`, `values()`, `update()` ou `delete()`. As condicións son `field=value` ou
`field__op=value` con `eq ne lt le gt ge like in`. Os nomes compróbanse contra o modelo e cada valor é un parámetro.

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

## Transaccións e SQL directo

Cada sentenza confírmase por si mesma.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) agrupa varias: todo ou nada, e unha
aniñada convértese nun punto de gardado (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) é a saída para o que unha
consulta non pode expresar.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

As escrituras son pequenas e execútanse no bucle. O traballo masivo vai a un fío, como calquera outro traballo co disco
([O bucle de eventos](02-event-loop.md)); a conexión compártese entre fíos e `transaction()` mantén un bloqueo.

## Abrir o ficheiro

[`DATABASE`](../../reference/navkit/database.md#database-1) é a única instancia.
[`open(path)`](../../reference/navkit/database.md#databaseopen) conecta, creando o ficheiro; sen argumento abre
`:memory:`. Só o abre o `main()` do programa: Navigator usa `$XDG_STATE_HOME/navigator/navigator.db` (se non,
`~/.local/state/navigator/navigator.db`), e `nav --database PATH` outro ficheiro para unha sesión. Un modelo usado
antes de calquera `open()` obtén unha base de datos en memoria.

## Cambiar un modelo: migración

A construción garda unha pegada (fingerprint) da táboa de cada modelo. A primeira vez que se usa un modelo nun
proceso, a súa pegada compárase coa rexistrada no ficheiro; só cando difiren se examina a táboa real e se pon ao día:

- unha táboa que falta créase, un campo novo convértese en `ADD COLUMN`,
- os índices elimínanse e créanse de novo,
- un tipo de columna cambiado, ou unha columna `dropped:`, reconstrúe a táboa copiando as filas,
- **unha columna que o modelo xa non menciona consérvase**, para que un programa máis antigo poida seguir usando un
  ficheiro máis novo.

Cada campo ten un valor por defecto, que é o que permite que as filas escritas por un modelo máis antigo sigan sendo
válidas. Así que para cambiar unha táboa, edite o `.nml` e volva construír: `navml build --check` informa dun modelo
cuxa metade xerada está desactualizada.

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

## Nas probas

A batería de probas de Navigator abre unha base de datos `:memory:` nova arredor de cada proba, así que nada chega ao
disco e ningunha proba ve as filas doutra. Unha proba que precisa un ficheiro abre un dentro de `tmp_path`; abrir de
novo o mesmo camiño fai as veces dun reinicio. As probas dun complemento obteñen o mesmo de
`navigator.testing.Sandbox` ([Probas](16-testing.md)).
