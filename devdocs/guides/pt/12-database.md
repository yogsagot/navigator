<!-- source: 2fab8761269f -->
# O banco de dados

O que uma aplicação guarda e não é uma configuração -- históricos, favoritos, posições de janelas -- fica num único
arquivo SQLite. Uma tabela é declarada como um *documento de modelo* em `.nml`; a classe gerada é toda a API.
Tudo está em [`navkit.database`](../../reference/navkit/database.md).

## Declarando um modelo

Um modelo é um diretório de componente cuja raiz `.nml` estende [`Model`](../../reference/navkit/database.md#model):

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

- Tipos de campo: `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` torna um campo anulável.
- Toda linha tem um `id` inteiro; nenhum campo pode ter esse nome.
- `unique NAME: columns` e `index NAME: columns` criam índices.
- `dropped: "old_column"` é a única forma de remover uma coluna.
- Um documento de modelo contém só essas linhas: nada de filhos, tratadores, `style:` ou `keys:`.

Coloque-o num diretório de componente de um pacote registrado (`navigator/models/bookmark/bookmark.nml`) e faça o
build:

```sh
./venv/bin/python -m navml build navkit navml navigator
```

O build escreve `bookmark_nml.py` com a classe, os seus campos e as instruções `CREATE TABLE`. Os métodos vão na
metade escrita à mão, `bookmark.py`:

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Consultas

As linhas são usadas pela classe. Não há sessão nem conexão para passar adiante.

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

Uma [`Query`](../../reference/navkit/database.md#query) é imutável e é executada quando iterada ou quando se pedem
resultados: `where()`, `order("-field")` (um `-` no início é ordem decrescente), `limit()`, `offset()`, e então
`all()`, `first()`, `count()`, `exists()`, `values()`, `update()` ou `delete()`. As condições são `field=value` ou
`field__op=value`, com `eq ne lt le gt ge like in`. Os nomes são conferidos com o modelo, e todo valor é um parâmetro.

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

## Transações e SQL puro

Cada instrução faz o seu próprio commit.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) agrupa várias: tudo ou nada, e
uma transação aninhada vira um savepoint.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) é a saída para o que uma
consulta não consegue expressar.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

As escritas são pequenas e rodam no loop. Trabalho em massa vai para uma thread, como qualquer outro trabalho em disco
([O loop de eventos](02-event-loop.md)); a conexão é compartilhada entre threads, e `transaction()` segura um lock.

## Abrindo o arquivo

[`DATABASE`](../../reference/navkit/database.md#database-1) é a instância única.
[`open(path)`](../../reference/navkit/database.md#databaseopen) conecta, criando o arquivo; sem argumento, abre
`:memory:`. Nada além do `main()` do programa o abre: o Navigator usa `$XDG_STATE_HOME/navigator/navigator.db`
(senão `~/.local/state/navigator/navigator.db`), e `nav --database PATH`, outro arquivo durante uma sessão. Um modelo
usado antes de qualquer `open()` recebe um banco de dados em memória.

## Alterando um modelo: migração

O build guarda uma impressão digital (fingerprint) da tabela de cada modelo. Na primeira vez que um modelo é usado num
processo, a impressão digital dele é comparada com a registrada no arquivo; só quando elas diferem a tabela real é
examinada e atualizada:

- uma tabela que falta é criada, um campo novo vira `ADD COLUMN`,
- os índices são removidos e recriados,
- um tipo de coluna alterado, ou uma coluna em `dropped:`, reconstrói a tabela, copiando as linhas,
- **uma coluna que o modelo não menciona mais é mantida**, para que um programa mais antigo ainda possa usar um
  arquivo mais novo.

Todo campo tem um padrão, e é isso que mantém válidas as linhas escritas por um modelo mais antigo. Então, para alterar
uma tabela, edite o `.nml` e refaça o build: `navml build --check` aponta um modelo cuja metade gerada está
desatualizada.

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

## Em testes

A suíte do Navigator abre um banco de dados `:memory:` novo em torno de cada teste, de modo que nada chega ao disco e
nenhum teste vê as linhas de outro. Um teste que precisa de um arquivo abre um em `tmp_path`; abrir o mesmo caminho de
novo faz as vezes de um reinício. Os testes de um plugin recebem o mesmo de `navigator.testing.Sandbox`
([Testes](16-testing.md)).
