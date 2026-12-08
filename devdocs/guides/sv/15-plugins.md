<!-- source: e62469c39342 -->
# Skriva ett insticksprogram

Ett insticksprogram är ett Python-paket med en `plugin.toml`, som läses in när Navigator startar. Den här sidan bygger
ett från ingenting till ett testat kommando; [PLUGINS.md](../../../PLUGINS.md) är den fullständiga referensen över vad
ett insticksprogram kan registrera, och
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) och
[`plugins/git`](../../../plugins/git/README.md) är fungerande exempel.

## Börja från skelettet

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Från en utcheckning är `nav` detsamma som `./venv/bin/python -m navigator`. Projektet som skrivs:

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

Navigator läser den utan att importera insticksprogrammet, så ett inaktiverat eller inkompatibelt insticksprogram körs
aldrig.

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

## Insticksprogrammets klass

`entry` namnger en underklass till [`Plugin`](../../reference/navigator/plugin.md#plugin). Alla tre metoderna är
valfria:

- `register()` körs vid start, före någon skärm: prenumerera på krokar, registrera kommandon och fönstertyper.
- `start(app)` körs när skrivbordet har ritats: lägg till menyalternativ och tangenter.
- `stop(app)` körs på vägen ut.

Allt som görs genom `self.host` (en [`Host`](../../reference/navigator/lib/plugins/README.md#host)) ångras när
insticksprogrammet stoppas eller fallerar, så `stop` har sällan något att göra.

Ett insticksprogram med en inställning, ett kommando på ett menyalternativ och en tangent, och en krok (hook) som
vägrar en borttagning:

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

Anmärkningar:

- `register_command` är för ett kommando som ingen widget hanterar; hanteraren är `async def handler(app, command)`.
  Skicka `refusal=lambda app, command: "..."` för att tona ned det med en orsak.
- `register_keys` fyller bara lediga tangenter, och användarens egna bindningar vinner. Bind på `type(app)` för en
  tangent som fungerar överallt, eller på en widgetklass (`Manager`, `FileEditor`) för en som fungerar där.
- Varje namn som insticksprogrammet äger börjar med `plugin_<id>`: inställningssektioner, tabeller, formatmallar,
  fönstertyper.
- Använd `navkit.i18n.tr` för varje bildtext och leverera kataloger i `locales/`.
- Krokarna, deras data och vilka av dem som kan stoppas med veto listas i
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Reglerna som varje hanterare följer är Navigators egna: `async def`-hanterare, ingen disk eller nätverk på loopen
(`asyncio.to_thread`), en dialogruta som startas med `spawn` i stället för att inväntas.

## Markup

Ett insticksprogram kan innehålla `.nml`-komponenter (skelettets `hello_dialog/`). Navigator kompilerar aldrig markup
när det läser in ett insticksprogram, så de genererade halvorna levereras med det:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Läsa in det

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Andra ställen där Navigator letar: `plugins/` bredvid `navigator.ini` (en katalog per insticksprogrampaket), de
insticksprogram som `nav plugin install` lade i `~/.local/share/navigator/plugins/`, och installerade paket med en
`navigator.plugins`-ingångspunkt. Ett insticksprogram som inte kan importeras eller kastar ett undantag utelämnas, med
felet i `errors.log` och ett meddelande (toast); det stoppar aldrig Navigator.

## `nav plugin check`

Kör det före varje utgåva; CI bör också göra det.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Varje problem är en rad, *error* för det som hindrar insticksprogrammet från att läsas in eller listas, *warning* för
resten; slutstatus är 1 vid ett fel.

## Testa det

[`navigator.testing`](../../reference/navigator/testing.md) behöver ingen pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) sätter varje XDG-katalog, inställningarna, databasen och
krokarna i ett tillstånd som kastas efteråt, och [`plugin_app()`](../../reference/navigator/testing.md#plugin_app)
bygger en Navigator på en låtsasterminal med insticksprogrammet inläst av den riktiga inläsaren. `run_app` startar
insticksprogrammet och stoppar det i slutet.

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

Samma sak, körd mot exempelinsticksprogrammet: F8 på en skyddad fil vägras, och filen finns kvar.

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

[Testning](16-testing.md) går igenom `run_app`, `Until` och de andra väntefunktionerna.

## Publicera

Bygg wheel-filen (`python -m build`), publicera den på PyPI eller i en GitHub-utgåva, och öppna en pull request som lägger
till `plugin-index/entries/<id>.toml`; därefter hittar `nav plugin install <id>` det. Stegen finns i
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
