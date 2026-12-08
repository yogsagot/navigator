<!-- source: e62469c39342 -->
# Écrire un plugin

Un plugin est un paquet Python accompagné d'un `plugin.toml`, chargé au démarrage de Navigator. Cette page en
construit un à partir de rien jusqu'à une commande testée ; [PLUGINS.md](../../../PLUGINS.md) est la référence
complète de ce qu'un plugin peut enregistrer, et
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) et
[`plugins/git`](../../../plugins/git/README.md) sont des plugins qui fonctionnent.

## Partir du squelette

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Depuis une copie du dépôt, `nav` correspond à `./venv/bin/python -m navigator`. Le projet ainsi écrit :

```
navigator-plugin-hello/
  pyproject.toml                 # builds the wheel; the navigator.plugins entry point
  navigator_plugin_hello/
    plugin.toml                  # what the plugin is
    __init__.py                  # the Plugin subclass plugin.toml names
    hello_dialog/                # a .nml component with its generated halves
    locales/                     # translations
    docs/en/README.md            # its F1 page
  tests/test_plugin.py
```

## `plugin.toml`

Navigator le lit sans importer le plugin, si bien qu'un plugin désactivé ou incompatible ne s'exécute jamais.

```toml
id = "hello"                     # lower-case letters and digits: owns every name plugin_hello*
name = "Hello"
version = "0.1.0"
api = 1                          # navigator.plugin.API_VERSION it was written for
entry = "navigator_plugin_hello:HelloPlugin"
description = "Says hello"
license = "MIT"

[data]                           # what `nav plugin remove --purge` deletes
settings = true
tables = false
keybindings = false
```

## La classe du plugin

`entry` désigne une sous-classe de [`Plugin`](../../reference/navigator/plugin.md#plugin). Ses trois méthodes sont
toutes facultatives :

- `register()` s'exécute au démarrage, avant tout écran : s'abonner aux hooks, enregistrer des commandes et des types
  de fenêtres.
- `start(app)` s'exécute une fois le bureau dessiné : ajouter des éléments de menu et des touches.
- `stop(app)` s'exécute à la sortie.

Tout ce qui est fait via `self.host` (un [`Host`](../../reference/navigator/lib/plugins/README.md#host)) est défait
quand le plugin s'arrête ou échoue, si bien que `stop` a rarement quelque chose à faire.

Un plugin avec un réglage, une commande sur un élément de menu et une touche, et un hook qui refuse une suppression :

```python
from __future__ import annotations

from typing import Any, cast

from navkit.commands import Command
from navkit.i18n import tr

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting


class HelloData(Section):
    """[plugin_hello] in navigator.ini."""

    name = "plugin_hello"
    title = "Hello"

    greeting: str = Setting("Hello from a plugin", doc="What the Hello box says")
    keep_mask: str = Setting("*.keep", doc="Names F8 refuses to erase")


def settings() -> HelloData:
    return cast(HelloData, getattr(SETTINGS, HelloData.name))


class ShowHello(Command):
    """Utilities > Hello: its title is what the command palette lists."""

    title = "Hello"


async def show_hello(app: Any, command: ShowHello) -> None:
    """Runs on the loop: start the dialog, never wait for it here."""
    from navml.widgets.dialog.dialog import Dialog

    app.shell.spawn(Dialog(title=tr("Hello"), prompt=settings().greeting, buttons="ok").execute(app))


def refuse_kept(call: Any) -> None:
    """file.erase, before: a match refuses the whole erase, and Navigator shows the reason."""
    import fnmatch

    kept = [source.name for source in call["sources"] if fnmatch.fnmatch(source.name, settings().keep_mask)]
    if kept:
        call.veto(tr("Kept: {names}").format(names=", ".join(kept)))


class HelloPlugin(Plugin):
    sections = (HelloData,)             # registered for it before register()

    def register(self) -> None:
        self.host.register_command(ShowHello, show_hello)
        self.host.on("file.erase", refuse_kept, phase="before")

    async def start(self, app: Any) -> None:
        self.host.add_menu_item(app.shell.menu.utilities, tr("~H~ello..."), ShowHello)
        self.host.register_keys(type(app), {"ctrl+shift+h": ShowHello})
```

Remarques :

- `register_command` sert à une commande qu'aucun widget ne traite ; le gestionnaire est
  `async def handler(app, command)`. Passez `refusal=lambda app, command: "..."` pour la griser avec une raison.
- `register_keys` ne remplit que les touches libres, et les raccourcis clavier de l'utilisateur l'emportent. Liez sur
  `type(app)` une touche qui fonctionne partout, ou sur une classe de widget (`Manager`, `FileEditor`) une touche qui
  fonctionne là.
- Chaque nom que possède le plugin commence par `plugin_<id>` : sections de réglages, tables, feuilles de style, types
  de fenêtres.
- Utilisez `navkit.i18n.tr` pour chaque légende et livrez des catalogues dans `locales/`.
- Les hooks, leurs données et ceux qui peuvent recevoir un veto sont listés dans
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Les règles que respecte chaque gestionnaire sont celles de Navigator : des gestionnaires `async def`, ni disque ni
réseau sur la boucle (`asyncio.to_thread`), une boîte de dialogue lancée avec `spawn` plutôt qu'attendue.

## Balisage

Un plugin peut contenir des composants `.nml` (le `hello_dialog/` du squelette). Navigator ne compile jamais le
balisage quand il charge un plugin, donc les moitiés générées sont livrées avec lui :

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Le charger

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Autres endroits où Navigator cherche : `plugins/` à côté de `navigator.ini` (un répertoire par paquet de plugin), les
plugins que `nav plugin install` a placés dans `~/.local/share/navigator/plugins/`, et les paquets installés qui ont
un point d'entrée `navigator.plugins`. Un plugin dont l'import échoue ou qui lève une exception est laissé de côté,
avec l'erreur dans `errors.log` et une notification ; il n'arrête jamais Navigator.

## `nav plugin check`

Exécutez-le avant chaque version ; la CI devrait le faire aussi.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Chaque problème occupe une ligne : *error* (erreur) pour ce qui empêche le plugin de se charger ou d'être listé,
*warning* (avertissement) pour le reste ; le code de sortie vaut 1 en cas d'erreur.

## Le tester

[`navigator.testing`](../../reference/navigator/testing.md) n'a pas besoin de pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) met chaque répertoire XDG, les réglages, la base de données
et les hooks dans un état jetable, et [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) construit un
Navigator sur un faux terminal avec le plugin chargé par le vrai chargeur. `run_app` démarre le plugin et l'arrête à
la fin.

```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.testing import Sandbox, Until, plugin_app, run_app

PACKAGE = Path(__file__).resolve().parent.parent / "navigator_plugin_hello"


def started(app) -> bool:
    return app.plugins.get("hello").state == "started"


def test_the_key_opens_the_box(tmp_path):
    with Sandbox(tmp_path):
        app = plugin_app(PACKAGE)
        seen = {}
        run_app(app, [
            Until(started),
            KeyEvent("h", ctrl=True, shift=True),
            Until(lambda a: a.modal is not None),
            lambda a: seen.update(prompt=str(a.modal.prompt)),
            KeyEvent("escape"),
        ])
        assert seen["prompt"] == "Hello from a plugin"
        assert app.plugins.get("hello").state == "stopped"
```

La même chose, exécutée sur le plugin d'exemple : F8 sur un fichier protégé est refusé, et le fichier reste.

<!-- test -->
```python
from pathlib import Path

import navigator
from navkit.events import KeyEvent
from navigator.testing import Sandbox, Until, plugin_app, run_app

PACKAGE = Path(navigator.__file__).parent.parent / "examples/plugins/protect/navigator_plugin_protect"
files = Path("files").resolve()
files.mkdir()
(files / "notes.keep").write_text("keep me")


def started(app) -> bool:
    return app.plugins.get("protect").state == "started"


with Sandbox(Path("home").resolve()):
    app = plugin_app(PACKAGE, directory=files)
    toasts = []
    run_app(app, [
        Until(started),
        lambda a: setattr(a.shell, "toast", lambda text, **kw: toasts.append(text)),
        Until(lambda a: a.manager.left.items),
        KeyEvent("end"),                        # the cursor on notes.keep
        KeyEvent("f8"),
        Until(lambda a: a.modal is not None),   # the Delete box
        KeyEvent("enter"),
        Until(lambda a: toasts),
    ])

assert (files / "notes.keep").exists()
assert toasts == ["Protected: notes.keep"]
assert app.plugins.get("protect").state == "stopped"
```

[Tests](16-testing.md) traite de `run_app`, d'`Until` et des autres attentes.

## Publier

Construisez la wheel (`python -m build`), publiez-la sur PyPI ou dans une release GitHub, et ouvrez une pull request
qui ajoute `plugin-index/entries/<id>.toml` ; `nav plugin install <id>` la trouve alors. Les étapes sont dans
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
