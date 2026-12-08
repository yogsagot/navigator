<!-- source: c908dedc028d -->
# Navigator de l'intérieur

Le gestionnaire de fichiers est une application navkit dont le widget racine est un composant navml. Cette page indique
où se trouve chaque chose et passe en revue les modifications les plus courantes : une commande, un réglage, une
opération sur les fichiers.

## Où se trouvent les choses

| Chemin | Contenu |
|---|---|
| `navigator/__main__.py` | `main()`, la ligne de commande, et [`Navigator`](../../reference/navigator/__main__.md#navigator), l'application |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), le widget racine : console, bureau, barre de menus, ligne de commande, barre des touches |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), la fenêtre à deux panneaux, découpée en mixins par fonctionnalité |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), une liste de fichiers |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | les commandes, regroupées avec les widgets qui les traitent |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), chaque section de `navigator.ini` |
| `navigator/lib/` | les modèles : lecteurs, opérations sur les fichiers, visionneuse, éditeur, configuration |
| `navigator/models/` | les tables de la base de données, un document de modèle chacune |

**N'importez jamais un widget depuis `navigator.__main__`.** Ce module est déjà chargé sous le nom `__main__`, et
l'importer par son nom construit une seconde copie de chaque classe. Importez chaque widget depuis son propre module :

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Démarrage

`main()` fait tout ce qui touche au disque, dans cet ordre, puis construit l'application et la lance :

```python
load_settings(args.config)              # navigator.ini, written with defaults when missing
errorlog.open_log(...)                  # errors.log beside the database
seed_associations()                     # extensions.ini, viewers.ini, menu.ini...
load_keybindings()                      # keybindings.ini over the code's key tables
open_database(args.database)            # navigator.db
language.install(...)                   # the catalogues
plugins = load_plugins(...)             # found and registered, not started yet
app = Navigator(left, right, scheme, terminal=terminal)
app.plugins = plugins
app.run()
```

`Navigator.__init__` ne touche pas au disque, c'est pourquoi un test peut en construire un directement. Il crée le
`Shell`, qui crée la barre de menus, le bureau et le premier `Manager`.
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) restaure ensuite un bureau
enregistré, démarre les minuteries et démarre les plugins en dernier, sans les attendre.

Depuis l'application, les objets principaux sont à un attribut de distance :

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panneaux

Un panneau affiche un répertoire. Son emplacement est
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), une `Location`, qui
fonctionne pour n'importe quel lecteur ; `Panel.path` est la même chose sous forme de `Path` local et lève une
exception sur tout autre lecteur.

```python
panel = app.manager.active_panel
panel.location             # Location: where the listing is
panel.items                # list of DirEntry, ".." first
panel.selected             # the DirEntry under the cursor
panel.marked               # frozenset of tagged names
panel.marked_entries       # the tagged DirEntry objects
app.manager.selection(panel)   # tagged entries, else the one at the cursor

panel.path = some_directory    # go there (a navigation, not a binding)
panel.reload()                 # read the directory again, keeping the cursor
```

Le contenu du répertoire est lu dans un thread. Un code qui déplace un panneau puis lit `items` doit attendre la
lecture (dans les tests, [`LISTED`](16-testing.md#attendre-un-travail-dans-un-thread)).

## Commandes

Une commande est une petite classe, une sous-classe d'`Event`, nommée d'après la commande `cm*` de DN quand il y en
avait une. Elle ne porte aucun code ; le gestionnaire est une méthode `on_*` portant son nom en snake case, sur le
widget qui y répond.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):           # handled by on_make_directory
    title = "MkDir"                     # its caption on the key bar


@dataclass(frozen=True, slots=True)
class Delete(Command):                  # fields make variants: Delete(by_key=True)
    title = "Del"
    by_key: bool = False
```

Une touche, un élément de menu, la barre des touches et la palette de commandes émettent tous la commande depuis le
widget qui a le focus ; le widget le plus proche qui a un gestionnaire l'exécute. Une commande que personne ne traite
est grisée. Le mécanisme est décrit dans [Événements, commandes et touches](05-events-commands-keys.md).

## Ajouter une commande, de bout en bout

L'exemple ajoute *Panneau > Taille de la sélection* sur Alt+Z au gestionnaire de fichiers.

**1. La commande**, dans `navigator/widgets/manager/commands.py` (et son `__all__`) :

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Le gestionnaire.** Une méthode de mixin lance le travail et rend la main aussitôt ; un gestionnaire n'attend
jamais une boîte de dialogue.

```python
from navkit.i18n import tr, tr_n
from navml.widgets.dialog.dialog import Dialog


class Totals(_Base):                    # a Manager mixin, beside manager.py
    async def on_show_selection_size(self, event: ShowSelectionSize) -> bool:
        self.spawn(self.show_selection_size(self.active_panel))
        return True

    async def show_selection_size(self, panel) -> None:
        entries = self.selection(panel)
        size = sum(entry.size for entry in entries if not entry.is_dir)
        text = tr_n("{n} file, {size} bytes", "{n} files, {size} bytes", len(entries), size=size)
        await Dialog(title=tr("Selection"), prompt=text, buttons="ok").execute(self.application)
```

Une commande d'une ligne peut aller à la place dans la section `commands:` du balisage, comme la plupart de celles de
`manager.nml` : `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Quand elle peut s'exécuter.** `refusal()` renvoie la raison du refus, ou `""` ; un élément de menu affiche cette
raison dans son infobulle.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. La touche et l'élément de menu**, dans `manager.nml` : une ligne dans `keys:` et une entrée dans le menu
Panneau.

```nml
from navigator.widgets.manager.commands import ShowSelectionSize
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

Manager(Window):
    keys:
        alt+z: ShowSelectionSize

    SubMenu: text='~P~anel', after='Utilities'
        id: panel_menu
        MenuItem: text='Selection si~z~e', command=ShowSelectionSize
            tooltip: "How many bytes the tagged files hold"
```

L'élément affiche la touche que la table lie ; `key='Alt-Z'` ne sert qu'à une commande qu'aucune table ne lie. Une
commande pour toute l'application va plutôt dans `Navigator.keys` et `main_menu.nml`.

**5. Régénérer et vérifier :**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

La ligne de la commande dans `keybindings.ini` est le nom de sa classe en snake case : renommer la classe renomme
donc le raccourci clavier de l'utilisateur.

## Réglages

Chaque réglage est un champ d'une [`Section`](../../reference/navigator/settings.md#section) de l'objet partagé
`SETTINGS`. Une valeur est réactive : le code qui la lit dans un effet ou une liaison suit ses changements.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Dans le balisage, on s'y lie : `visible: SETTINGS.editor.show_options`.

**En ajouter un**, c'est ajouter un [`Setting`](../../reference/navigator/settings.md#setting) à la section, avec le
code qui le lit. Le type de la valeur par défaut décide de la façon dont le texte du fichier est analysé ; `doc` est
le commentaire dans le fichier et l'infobulle sur la page de configuration.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Une case à cocher demande ensuite son nom à la fin du tuple de groupe de la page (`BEHAVIOR`, `DISPLAY`) et une
légende à la fin des `items` de ces `CheckBoxes` dans le `.nml` de la page de configuration. Une nouvelle section est
aussi ajoutée à `SECTIONS` et annotée sur `Settings`.

Modifier et enregistrer, comme le fait le bouton OK d'une boîte de configuration :

<!-- test -->
```python
from pathlib import Path

from navkit.reactive import effect
from navigator.settings import SETTINGS
from navigator.testing import settle


class Watcher:
    """The effect's owner: it lives as long as this object does."""


fm = SETTINGS.file_manager
seen = []
owner = Watcher()
follow = effect(owner, lambda _: seen.append(fm.beep_after_copy))

fm.beep_after_copy = True
settle()                                   # effects run between batches
assert seen == [False, True]

saved = SETTINGS.save(Path("navigator.ini").resolve(), section="file_manager")
assert "beep_after_copy = yes" in saved.read_text()

follow.dispose()
SETTINGS.reset()
```

`save(section=...)` relit le fichier et ne remplace que cette section, si bien que les modifications faites à la main
ailleurs sont préservées. Depuis une fenêtre qui enregistre souvent, utilisez
`navigator.settings.save_or_say(section, app)`, qui ne signale un échec qu'une fois.

## Lecteurs et `Location`

Les fichiers peuvent se trouver sur le disque, sur un serveur, dans une archive ou en mémoire. Une
[`Location`](../../reference/navigator/lib/drives/location.md#location) dit où ; le
[lecteur](../../reference/navigator/lib/drives/base.md#drive) que `drive_of()` trouve pour elle y lit et y écrit. Un
code destiné à fonctionner sur n'importe quel lecteur prend une `Location` et n'appelle jamais `open()` ni `os.*`
dessus.

<!-- test -->
```python
from pathlib import Path

from navigator.lib.drives import Location, RemoteLocation, drive_of, mount, unmount
from navigator.lib.drives.memory import MemoryDrive

drive = mount(MemoryDrive("demo"))         # the in-memory drive the tests use
try:
    readme = drive.make("/docs/readme.txt", "hello")
    assert str(readme) == "mem://demo/docs/readme.txt"
    assert Location.parse(str(readme)) == readme
    assert not readme.is_local

    folder = readme.parent
    assert drive_of(folder).names(folder) == ["readme.txt"]
    with drive_of(readme).open_read(readme) as file:
        assert file.read() == b"hello"

    try:
        readme.local                      # a local Path only on the disk
    except RemoteLocation:
        pass

    here = Location.of(Path("/tmp"))
    assert here.is_local and here.local == Path("/tmp")
finally:
    unmount(drive.site)
```

Un lecteur déclare ce qu'il sait faire ; demandez-le avant de proposer une commande :

```python
from navigator.lib.drives import DriveGone


def why_not_writable(panel) -> str:
    try:
        if not panel.drive.can("write"):
            return tr("The drive is read-only")
    except DriveGone:
        return tr("The connection is closed")
    return ""
```

## Effectuer une opération sur les fichiers

Deux règles valent pour tout ce qui modifie des fichiers :

- **Hors de la boucle.** Le travail s'exécute dans un thread via
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), qui n'affiche une
  boîte de progression que si cela dure. Le thread et la boucle partagent un
  [`Job`](../../reference/navigator/lib/system/job.md#job) : des champs simples et un drapeau d'arrêt, jamais un
  widget ni un état réactif.
- **Par les hooks `file.*`.** Demandez `before` (un plugin peut refuser) et signalez `after`, sinon un plugin de
  protection est contourné. Les hooks sont déclarés dans `navigator/lib/plugins/hooks.py`.

Une méthode de `Manager` lancée par un gestionnaire, qui tronque les fichiers sélectionnés :

```python
import os

from navkit.hooks import HOOKS
from navkit.i18n import tr
from navigator.lib.plugins.hooks import ask_writes, told_writes
from navigator.lib.system.job import Job
from navigator.lib.system.progress import run_with_progress
from navigator.widgets.editor.loading import progress_box


async def truncate_files(self, panel) -> None:
    paths = [panel.entry_location(entry).local for entry in self.selection(panel)]
    refused = await ask_writes([(path, True) for path in paths], "truncate")
    if refused:
        self.application.root.toast(refused, title=tr("Truncate"))
        return

    job = Job()
    job.position, job.total, job.cancellable = 0, len(paths), True

    def work() -> list:                    # on a thread: no widgets here
        done = []
        for path in paths:
            if job.stopped:
                break
            os.truncate(path, 0)
            done.append(path)
            job.position += 1
        return done

    done = await run_with_progress(self.application, work, job, lambda: progress_box(job, tr("Truncating")))
    told_writes(done, "truncate")
    panel.reload()
```

Une opération qui a son propre hook (copie, suppression, mkdir, renommage...) utilise directement
`HOOKS.before(name, **payload)` et `HOOKS.fire(name, **payload)`, comme le fait F7 :

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.hooks import HOOKS
from navigator.lib.drives import Location
from navigator.widgets.file_ops.make_directory import make_directory_in

base = Path(".").resolve()
told = []


def no_tmp(call):
    if call["name"].startswith("tmp"):
        call.veto("No tmp directories here")


guard = HOOKS.on("file.mkdir", no_tmp, phase="before")
watch = HOOKS.on("file.mkdir", lambda call: told.append(call["made"]))
try:
    assert asyncio.run(make_directory_in(None, base, "tmp1")) is None    # refused
    made = asyncio.run(make_directory_in(None, base, "docs/2026"))
finally:
    guard.cancel()
    watch.cancel()

assert not (base / "tmp1").exists()
assert made.made == [Location.of(base / "docs"), Location.of(base / "docs" / "2026")]
assert told == [made.made]
```

Un worker qui doit poser une question depuis son thread utilise `navigator.lib.plugins.hooks.asker(job, origin)`,
qui transmet la question à la boucle par l'intermédiaire du job. Les longues tâches de copie et de suppression sont
les exemples les plus complets : `navigator/lib/file_ops/filecopy.py` et `fileerase.py`.

## Modèles et base de données

Les tables de Navigator sont des documents de modèle sous `navigator/models/`, un répertoire chacun, construits comme
n'importe quel composant :

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Utilisez-les par leur classe ; la base de données est ouverte dans `main()`, et chaque test en reçoit une vide en
`:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Les requêtes sont rapides mais restent des accès au disque : depuis un gestionnaire, faites-en peu, et faites le
travail en masse dans un thread. [La base de données](12-database.md) traite des modèles, des requêtes et de la
migration.
