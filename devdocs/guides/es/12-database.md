<!-- source: 2fab8761269f -->
# La base de datos

Lo que una aplicación recuerda y no es un ajuste -- historiales, marcadores, posiciones de ventanas -- vive en un
único archivo SQLite. Una tabla se declara como un *documento de modelo* en `.nml`; la clase generada es toda la API.
Todo está en [`navkit.database`](../../reference/navkit/database.md).

## Declarar un modelo

Un modelo es un directorio de componente cuya raíz `.nml` extiende [`Model`](../../reference/navkit/database.md#model):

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

- Tipos de campo: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` hace que un campo admita nulos.
- Cada fila tiene un `id` entero; ningún campo puede llamarse así.
- `unique NAME: columns` e `index NAME: columns` crean índices.
- `dropped: "old_column"` es la única forma de quitar una columna.
- Un documento de modelo contiene solo estas líneas: ni hijos, ni manejadores, ni `style:`, ni `keys:`.

Póngalo en un directorio de componente de un paquete registrado (`navigator/models/bookmark/bookmark.nml`) y
compile:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

La compilación escribe `bookmark_nml.py` con la clase, sus campos y las sentencias `CREATE TABLE`. Los métodos van en
la mitad escrita a mano, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Consultas

Las filas se usan a través de la clase. No hay sesión ni conexión que pasar de un lado a otro.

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

Una [`Query`](../../reference/navkit/database.md#query) es inmutable y se ejecuta al iterarla o al pedirle resultados:
`where()`, `order("-field")` (un `-` inicial es descendente), `limit()`, `offset()`, y después `all()`, `first()`,
`count()`, `exists()`, `values()`, `update()` o `delete()`. Las condiciones son `field=value` o `field__op=value` con
`eq ne lt le gt ge like in`. Los nombres se comprueban contra el modelo y cada valor es un parámetro.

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

## Transacciones y SQL directo

Cada sentencia se confirma por sí sola.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) agrupa varias: todo o nada, y una
anidada se convierte en un punto de guardado (savepoint).
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) es la salida para lo que una
consulta no puede expresar.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Las escrituras son pequeñas y se ejecutan en el bucle. El trabajo masivo va a un hilo como cualquier otro trabajo de
disco ([El bucle de eventos](02-event-loop.md)); la conexión se comparte entre hilos, y `transaction()` mantiene un
bloqueo.

## Abrir el archivo

[`DATABASE`](../../reference/navkit/database.md#database-1) es la única instancia.
[`open(path)`](../../reference/navkit/database.md#databaseopen) se conecta, creando el archivo; sin argumento abre
`:memory:`. Nada la abre salvo el `main()` del programa: Navigator usa `$XDG_STATE_HOME/navigator/navigator.db` (si no,
`~/.local/state/navigator/navigator.db`), y `nav --database PATH` otro archivo durante una sesión. Un modelo usado
antes de cualquier `open()` obtiene una base de datos en memoria.

## Cambiar un modelo: migración

La compilación guarda una huella de la tabla de cada modelo. La primera vez que se usa un modelo en un proceso, su
huella se compara con la registrada en el archivo; solo cuando difieren se examina la tabla real y se actualiza:

- una tabla que falta se crea, un campo nuevo se convierte en `ADD COLUMN`,
- los índices se eliminan y se vuelven a crear,
- un tipo de columna cambiado, o una columna `dropped:`, reconstruye la tabla copiando las filas,
- **una columna que el modelo ya no menciona se conserva**, para que un programa más antiguo pueda seguir usando un
  archivo más nuevo.

Cada campo tiene un valor por defecto, que es lo que permite que las filas escritas por un modelo más antiguo sigan
siendo válidas. Así que, para cambiar una tabla, edite el `.nml` y vuelva a compilar: `navml build --check` informa de
un modelo cuya mitad generada está desactualizada.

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

## En las pruebas

La batería de pruebas de Navigator abre una base de datos `:memory:` nueva alrededor de cada prueba, de modo que nada
llega al disco y ninguna prueba ve las filas de otra. Una prueba que necesita un archivo lo abre bajo `tmp_path`;
volver a abrir la misma ruta hace las veces de un reinicio. Las pruebas de un complemento obtienen lo mismo de
`navigator.testing.Sandbox` ([Pruebas](16-testing.md)).
