<!-- source: 2fab8761269f -->
# La base de données

Ce qu'une application retient et qui n'est pas un réglage -- historiques, signets, positions des fenêtres -- vit dans
un seul fichier SQLite. Une table est déclarée comme *document de modèle* en `.nml` ; la classe générée constitue
toute l'API. Tout se trouve dans [`navkit.database`](../../reference/navkit/database.md).

## Déclarer un modèle

Un modèle est un répertoire de composant dont la racine `.nml` étend
[`Model`](../../reference/navkit/database.md#model) :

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

- Types de champs : `str`, `int`, `float`, `bool`, `bytes`, `datetime`, `Path`. `| None` rend un champ nullable.
- Chaque ligne a un `id` entier ; aucun champ ne peut porter ce nom.
- `unique NAME: columns` et `index NAME: columns` créent des index.
- `dropped: "old_column"` est le seul moyen de supprimer une colonne.
- Un document de modèle ne contient que ces lignes : ni enfants, ni gestionnaires, ni `style:`, ni `keys:`.

Placez-le dans un répertoire de composant d'un paquet enregistré (`navigator/models/bookmark/bookmark.nml`) et
lancez la génération :

```sh
./venv/bin/python -m navml build navkit navml navigator
```

La génération écrit `bookmark_nml.py` avec la classe, ses champs et les instructions `CREATE TABLE`. Les méthodes vont
dans la moitié écrite à la main, `bookmark.py` :

```python
from navkit.database import Model


class Bookmark(Model):
    @classmethod
    def remember(cls, path: str, label: str = "") -> "Bookmark":
        return cls.upsert(path=path, label=label)
```

## Requêtes

On utilise les lignes à travers la classe. Il n'y a ni session ni connexion à faire circuler.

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

Une [`Query`](../../reference/navkit/database.md#query) est immuable et s'exécute quand on l'itère ou qu'on lui
demande des résultats : `where()`, `order("-field")` (un `-` en tête signifie l'ordre décroissant), `limit()`,
`offset()`, puis `all()`, `first()`, `count()`, `exists()`, `values()`, `update()` ou `delete()`. Les conditions
s'écrivent `field=value` ou `field__op=value` avec `eq ne lt le gt ge like in`. Les noms sont vérifiés par rapport au
modèle et chaque valeur est un paramètre.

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

## Transactions et SQL brut

Chaque instruction est validée seule.
[`DATABASE.transaction()`](../../reference/navkit/database.md#databasetransaction) en regroupe plusieurs : tout ou
rien, une transaction imbriquée devenant un point de sauvegarde.
[`DATABASE.execute(sql, params)`](../../reference/navkit/database.md#databaseexecute) est l'échappatoire pour ce
qu'une requête ne sait pas exprimer.

```python
from navkit.database import DATABASE

with DATABASE.transaction():
    for path in paths:
        Bookmark.upsert(path=path)
    Bookmark.where(pinned=False, label="").delete()

DATABASE.execute("SELECT path, COUNT(*) FROM bookmarks GROUP BY path").fetchall()
```

Les écritures sont petites et s'exécutent sur la boucle. Le travail en masse part sur un thread comme tout autre
travail sur le disque ([La boucle d'événements](02-event-loop.md)) ; la connexion est partagée entre les threads, et
`transaction()` tient un verrou.

## Ouvrir le fichier

[`DATABASE`](../../reference/navkit/database.md#database-1) est l'unique instance.
[`open(path)`](../../reference/navkit/database.md#databaseopen) se connecte en créant le fichier ; sans argument, elle
ouvre `:memory:`. Rien d'autre que le `main()` du programme ne l'ouvre : Navigator utilise
`$XDG_STATE_HOME/navigator/navigator.db` (sinon `~/.local/state/navigator/navigator.db`), et
`nav --database PATH` un autre fichier pour une session. Un modèle utilisé avant tout `open()` reçoit une base de
données en mémoire.

## Modifier un modèle : la migration

La génération enregistre une empreinte de la table de chaque modèle. La première fois qu'un modèle est utilisé dans un
processus, son empreinte est comparée à celle enregistrée dans le fichier ; ce n'est que si elles diffèrent que la
table réelle est examinée et mise à jour :

- une table manquante est créée, un nouveau champ devient `ADD COLUMN`,
- les index sont supprimés et recréés,
- un type de colonne modifié, ou une colonne `dropped:`, reconstruit la table en copiant les lignes,
- **une colonne que le modèle ne mentionne plus est conservée**, pour qu'un programme plus ancien puisse encore
  utiliser un fichier plus récent.

Chaque champ a une valeur par défaut, et c'est ce qui permet aux lignes écrites par un modèle plus ancien de rester
valides. Pour modifier une table, éditez donc le `.nml` et relancez la génération : `navml build --check` signale un
modèle dont la moitié générée n'est plus à jour.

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

## Dans les tests

La suite de Navigator ouvre une base de données `:memory:` neuve autour de chaque test, si bien que rien n'atteint le
disque et qu'aucun test ne voit les lignes d'un autre. Un test qui a besoin d'un fichier en ouvre un sous `tmp_path` ;
rouvrir le même chemin tient lieu de redémarrage. Les tests d'un plugin obtiennent la même chose de
`navigator.testing.Sandbox` ([Tests](16-testing.md)).
