<!-- source: e62469c39342 -->
# Escriure un connector

Un connector és un paquet de Python amb un `plugin.toml`, que es carrega quan s'inicia Navigator. Aquesta pàgina en construeix un del no-res fins a una ordre amb proves; [PLUGINS.md](../../../PLUGINS.md) és la referència completa del que pot registrar un connector, i [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) i [`plugins/git`](../../../plugins/git/README.md) són connectors que funcionen.

## Començar per l'esquelet

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Des d'una còpia del repositori, `nav` és `./venv/bin/python -m navigator`. El projecte que escriu:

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

Navigator el llegeix sense importar el connector, de manera que un connector desactivat o incompatible no s'executa mai.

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

## La classe del connector

`entry` anomena una subclasse de [`Plugin`](../../reference/navigator/plugin.md#plugin). Els tres mètodes són opcionals:

- `register()` s'executa a l'inici, abans de cap pantalla: subscriure's a ganxos, registrar ordres i tipus de finestra.
- `start(app)` s'executa un cop pintat l'escriptori: afegir entrades del menú i tecles.
- `stop(app)` s'executa en sortir.

Tot el que es fa a través de `self.host` (un [`Host`](../../reference/navigator/lib/plugins/README.md#host)) es desfà quan el connector s'atura o falla, de manera que `stop` rarament té feina.

Un connector amb un paràmetre, una ordre en una entrada del menú i una tecla, i un ganxo que es nega a un esborrat:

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

Notes:

- `register_command` és per a una ordre que cap giny no gestiona; el gestor és `async def handler(app, command)`. Passeu `refusal=lambda app, command: "..."` per mostrar-la en gris amb un motiu.
- `register_keys` només omple les tecles lliures, i les assignacions pròpies de l'usuari tenen prioritat. Assigneu-la a `type(app)` per a una tecla que funcioni a tot arreu, o a una classe de giny (`Manager`, `FileEditor`) per a una que funcioni allà.
- Cada nom que és propietat del connector comença amb `plugin_<id>`: seccions de paràmetres, taules, fulls d'estils, tipus de finestra.
- Feu servir `navkit.i18n.tr` per a cada rètol i distribuïu catàlegs a `locales/`.
- Els ganxos, les seves dades i quins es poden vetar són a [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Les regles que compleix cada gestor són les de Navigator mateix: gestors `async def`, ni disc ni xarxa al bucle (`asyncio.to_thread`), i un quadre de diàleg engegat amb `spawn` en lloc d'esperat.

## Marcatge

Un connector pot contenir components `.nml` (el `hello_dialog/` de l'esquelet). Navigator no compila mai el marcatge quan carrega un connector, de manera que les meitats generades s'hi distribueixen:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Carregar-lo

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Altres llocs on mira Navigator: `plugins/` al costat de `navigator.ini` (un directori per paquet de connector), els connectors que `nav plugin install` ha posat a `~/.local/share/navigator/plugins/`, i els paquets instal·lats amb un punt d'entrada `navigator.plugins`. Un connector que no es pot importar o que llança una excepció queda fora, amb l'error a `errors.log` i una notificació; no atura mai Navigator.

## `nav plugin check`

Executeu-lo abans de cada versió; la CI també ho hauria de fer.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Cada problema és una línia, *error* per al que impedeix que el connector es carregui o es llisti, *warning* per a la resta; l'estat de sortida és 1 si hi ha un error.

## Provar-lo

[`navigator.testing`](../../reference/navigator/testing.md) no necessita pytest. [`Sandbox`](../../reference/navigator/testing.md#sandbox) posa tots els directoris XDG, els paràmetres, la base de dades i els ganxos en un estat d'un sol ús, i [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) construeix un Navigator sobre un terminal fals amb el connector carregat pel carregador real. `run_app` engega el connector i l'atura al final.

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

El mateix, executat amb el connector d'exemple: F8 sobre un fitxer protegit es denega, i el fitxer es queda.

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

[Proves](16-testing.md) tracta `run_app`, `Until` i les altres esperes.

## Publicar

Construïu el wheel (`python -m build`), publiqueu-lo a PyPI o en una versió de GitHub, i obriu una pull request que afegeixi `plugin-index/entries/<id>.toml`; aleshores `nav plugin install <id>` el troba. Els passos són a [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
