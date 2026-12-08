<!-- source: e62469c39342 -->
# Een plugin schrijven

Een plugin is een Python-pakket met een `plugin.toml`, dat wordt geladen wanneer Navigator start. Deze pagina bouwt er
een vanaf niets tot een geteste opdracht; [PLUGINS.md](../../../PLUGINS.md) is de volledige referentie van wat een
plugin kan registreren, en [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py)
en [`plugins/git`](../../../plugins/git/README.md) zijn werkende voorbeelden.

## Begin met het skelet

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Vanuit een checkout is `nav` gelijk aan `./venv/bin/python -m navigator`. Het project dat het schrijft:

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

Navigator leest dit bestand zonder de plugin te importeren, zodat een uitgeschakelde of incompatibele plugin nooit
draait.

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

## De pluginklasse

`entry` noemt een subklasse van [`Plugin`](../../reference/navigator/plugin.md#plugin). Alle drie de methoden zijn
optioneel:

- `register()` draait bij de start, vóór enig scherm: abonneer op hooks, registreer opdrachten en venstersoorten.
- `start(app)` draait zodra het bureaublad getekend is: voeg menu-items en toetsen toe.
- `stop(app)` draait bij het afsluiten.

Alles wat via `self.host` (een [`Host`](../../reference/navigator/lib/plugins/README.md#host)) wordt gedaan, wordt
ongedaan gemaakt wanneer de plugin stopt of faalt, dus `stop` heeft zelden werk te doen.

Een plugin met een instelling, een opdracht op een menu-item en een toets, en een hook die een verwijdering weigert:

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

Opmerkingen:

- `register_command` is voor een opdracht die geen widget afhandelt; de handler is
  `async def handler(app, command)`. Geef `refusal=lambda app, command: "..."` mee om hem met een reden grijs te maken.
- `register_keys` vult alleen vrije toetsen, en de eigen toetsenbindingen van de gebruiker winnen. Bind op `type(app)`
  voor een toets die overal werkt, of op een widgetklasse (`Manager`, `FileEditor`) voor een toets die daar werkt.
- Elke naam die de plugin bezit, begint met `plugin_<id>`: instellingensecties, tabellen, stylesheets,
  venstersoorten.
- Gebruik `navkit.i18n.tr` voor elk opschrift en lever catalogi mee in `locales/`.
- De hooks, hun payloads en welke een veto toestaan, staan in [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

De regels die elke handler volgt, zijn die van Navigator zelf: `async def`-handlers, geen schijf of netwerk op de loop
(`asyncio.to_thread`), een dialoogvenster gestart met `spawn` in plaats van erop te wachten.

## Opmaak

Een plugin mag `.nml`-componenten bevatten (de `hello_dialog/` van het skelet). Navigator compileert nooit opmaak
wanneer het een plugin laadt, dus de gegenereerde helften worden meegeleverd:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Laden

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Andere plekken waar Navigator zoekt: `plugins/` naast `navigator.ini` (een map per pluginpakket), de plugins die
`nav plugin install` in `~/.local/share/navigator/plugins/` zet, en geïnstalleerde pakketten met een entry point
`navigator.plugins`. Een plugin die niet te importeren is of een exceptie opwerpt, wordt overgeslagen, met de fout in
`errors.log` en een melding; hij houdt Navigator nooit tegen.

## `nav plugin check`

Draai het vóór elke release; CI zou dat ook moeten doen.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Elk probleem is een regel, *error* voor wat de plugin verhindert te laden of in de lijst te komen, *warning* voor de
rest; de exitstatus is 1 bij een error.

## Testen

[`navigator.testing`](../../reference/navigator/testing.md) heeft geen pytest nodig.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) zet elke XDG-map, de instellingen, de database en de hooks in
een wegwerptoestand, en [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) bouwt een Navigator op een
nepterminal met de plugin geladen door de echte loader. `run_app` start de plugin en stopt hem aan het eind.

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

Hetzelfde, uitgevoerd tegen de voorbeeldplugin: F8 op een beschermd bestand wordt geweigerd, en het bestand blijft.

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

[Testen](16-testing.md) behandelt `run_app`, `Until` en de andere wachtmiddelen.

## Publiceren

Bouw het wheel (`python -m build`), publiceer het op PyPI of in een GitHub-release, en open een pull request dat
`plugin-index/entries/<id>.toml` toevoegt; daarna vindt `nav plugin install <id>` het. De stappen staan in
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
