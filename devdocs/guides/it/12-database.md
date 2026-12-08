<!-- source: 2fab8761269f -->
# Il database

Ciò che un'applicazione ricorda e che non è un'impostazione -- cronologie, segnalibri, posizioni delle finestre -- vive
in un unico file SQLite. Una tabella si dichiara come *documento di modello* in `.nml`; la classe generata è l'intera
API. Tutto si trova in [`navkit.database`](../../reference/navkit/database.md).

## Dichiarare un modello

Un modello è una directory di componente la cui radice `.nml` estende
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

- Tipi di campo: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` rende un campo annullabile.
- Ogni riga ha un `id` intero; nessun campo può chiamarsi così.
- `unique NAME: columns` e `index NAME: columns` creano indici.
- `dropped: "old_column"` è l'unico modo per rimuovere una colonna.
- Un documento di modello contiene solo queste righe: niente figli, gestori, `style:` o `keys:`.

Mettilo in una directory di componente di un pacchetto registrato (`navigator/models/bookmark/bookmark.nml`) ed esegui
la build:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

La build scrive `bookmark_nml.py` con la classe, i suoi campi e le istruzioni `CREATE TABLE`. I metodi vanno nella metà
scritta a mano, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Query

Le righe si usano attraverso la classe. Non c'è alcuna sessione o connessione da passarsi.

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

Una [`Query`](../../reference/navkit/database.md#query) è immutabile e viene eseguita quando la si itera o le si
chiedono i risultati: `where()`, `order("-field")` (un `-` iniziale significa decrescente), `limit()`, `offset()`, poi
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()` o `delete()`. Le condizioni sono `field=value` o
`field__op=value` con `eq ne lt le gt ge like in`. I nomi vengono verificati rispetto al modello e ogni valore è un
parametro.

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

## Transazioni e SQL diretto

Ogni istruzione esegue il commit da sola.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) ne raggruppa diverse: tutto o
niente, e una transazione annidata diventa un savepoint.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) è la via d'uscita per ciò che una
query non sa esprimere.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Le scritture sono piccole e vengono eseguite sul ciclo degli eventi. Il lavoro in blocco va su un thread come ogni
altro lavoro su disco ([Il ciclo degli eventi](02-event-loop.md)); la connessione è condivisa tra i thread e
`transaction()` tiene un lock.

## Aprire il file

[`DATABASE`](../../reference/navkit/database.md#database-1) è l'unica istanza.
[`open(path)`](../../reference/navkit/database.md#databaseopen) si connette, creando il file; senza argomenti apre
`:memory:`. Nient'altro lo apre se non il `main()` del programma: Navigator usa
`$XDG_STATE_HOME/navigator/navigator.db` (altrimenti `~/.local/state/navigator/navigator.db`), e
`nav --database PATH` un altro file per una sessione. Un modello usato prima di qualsiasi `open()` riceve un database
in memoria.

## Modificare un modello: migrazione

La build memorizza un'impronta (fingerprint) della tabella di ogni modello. La prima volta che un modello viene usato
in un processo, la sua impronta viene confrontata con quella registrata nel file; solo quando differiscono la tabella
reale viene esaminata e aggiornata:

- una tabella mancante viene creata, un nuovo campo diventa `ADD COLUMN`,
- gli indici vengono eliminati e ricreati,
- un tipo di colonna cambiato, o una colonna `dropped:`, ricostruisce la tabella copiandone le righe,
- **una colonna che il modello non nomina più viene mantenuta**, così un programma più vecchio può ancora usare un file
  più recente.

Ogni campo ha un valore predefinito, ed è questo che permette alle righe scritte da un modello più vecchio di restare
valide. Quindi, per cambiare una tabella, modifica il `.nml` ed esegui di nuovo la build: `navml build --check`
segnala un modello la cui metà generata non è aggiornata.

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

## Nei test

La suite di Navigator apre un database `:memory:` nuovo attorno a ogni test, così niente arriva sul disco e nessun
test vede le righe di un altro. Un test che ha bisogno di un file ne apre uno sotto `tmp_path`; riaprire lo stesso
percorso fa le veci di un riavvio. I test di un plugin ottengono lo stesso da `navigator.testing.Sandbox`
([Test](16-testing.md)).
