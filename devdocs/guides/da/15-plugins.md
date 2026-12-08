<!-- source: e62469c39342 -->
# At skrive et plugin

Et plugin er en Python-pakke med en `plugin.toml`, som indlæses, når Navigator starter. Denne side bygger et fra
bunden op til en testet kommando; [PLUGINS.md](../../../PLUGINS.md) er den fulde reference over, hvad et plugin kan
registrere, og [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) og
[`plugins/git`](../../../plugins/git/README.md) er fungerende eksempler.

## Start fra skelettet

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Fra en checkout er `nav` det samme som `./venv/bin/python -m navigator`. Projektet, det skriver:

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

Navigator læser den uden at importere pluginnet, så et deaktiveret eller inkompatibelt plugin kører aldrig.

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

## Plugin-klassen

`entry` angiver en underklasse af [`Plugin`](../../reference/navigator/plugin.md#plugin). Alle tre metoder er
valgfrie:

- `register()` kører ved start, før nogen skærm: abonnér på hooks, registrér kommandoer og vinduestyper.
- `start(app)` kører, når skrivebordet er tegnet: tilføj menupunkter og taster.
- `stop(app)` kører på vej ud.

Alt, hvad der gøres gennem `self.host` (en [`Host`](../../reference/navigator/lib/plugins/README.md#host)), fortrydes,
når pluginnet stopper eller fejler, så `stop` sjældent har noget at gøre.

Et plugin med en indstilling, en kommando på et menupunkt og en tast samt et hook, der afviser en sletning:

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

Bemærkninger:

- `register_command` er til en kommando, som ingen widget håndterer; handleren er `async def handler(app, command)`.
  Giv `refusal=lambda app, command: "..."` for at gråtone den med en begrundelse.
- `register_keys` udfylder kun ledige taster, og brugerens egne tastebindinger vinder. Bind på `type(app)` for en
  tast, der virker overalt, eller på en widgetklasse (`Manager`, `FileEditor`) for en, der virker dér.
- Hvert navn, pluginnet ejer, begynder med `plugin_<id>`: indstillingssektioner, tabeller, stylesheets, vinduestyper.
- Brug `navkit.i18n.tr` til hver tekst, og lever kataloger med i `locales/`.
- Hooks, deres data, og hvilke af dem der kan nedlægges veto mod, er opført i
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Reglerne, som enhver handler overholder, er Navigators egne: `async def`-handlere, ingen disk eller netværk på løkken
(`asyncio.to_thread`), en dialogboks startet med `spawn` i stedet for at blive ventet på.

## Markup

Et plugin kan indeholde `.nml`-komponenter (skelettets `hello_dialog/`). Navigator kompilerer aldrig markup, når det
indlæser et plugin, så de genererede halvdele leveres med:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Indlæsning

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Andre steder, Navigator kigger: `plugins/` ved siden af `navigator.ini` (en mappe pr. plugin-pakke), de plugins,
`nav plugin install` har lagt i `~/.local/share/navigator/plugins/`, og installerede pakker med et
`navigator.plugins`-entry point. Et plugin, der ikke kan importeres eller rejser en undtagelse, udelades, med fejlen i
`errors.log` og en toast; det stopper aldrig Navigator.

## `nav plugin check`

Kør den før hver udgivelse; det bør CI også.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Hvert problem er en linje, *error* for det, der forhindrer pluginnet i at blive indlæst eller opført, *warning* for
resten; afslutningsstatus er 1 ved en fejl.

## Test af pluginnet

[`navigator.testing`](../../reference/navigator/testing.md) kræver ikke pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) sætter hver XDG-mappe, indstillingerne, databasen og hooks i
en tilstand, der kan smides væk, og [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) bygger en
Navigator på en falsk terminal med pluginnet indlæst af den rigtige indlæser. `run_app` starter pluginnet og stopper
det til sidst.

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

Det samme, kørt mod eksempelpluginnet: F8 på en beskyttet fil afvises, og filen bliver.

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

[Test](16-testing.md) dækker `run_app`, `Until` og de andre ventefunktioner.

## Udgivelse

Byg wheel-filen (`python -m build`), udgiv den på PyPI eller som en GitHub-release, og åbn en pull request, der
tilføjer `plugin-index/entries/<id>.toml`; så finder `nav plugin install <id>` den. Trinnene står i
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
