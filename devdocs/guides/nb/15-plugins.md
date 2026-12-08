<!-- source: e62469c39342 -->
# Skrive en utvidelse

En utvidelse er en Python-pakke med en `plugin.toml`, lastet når Navigator starter. Denne siden bygger en fra ingenting
til en testet kommando; [PLUGINS.md](../../../PLUGINS.md) er den fullstendige referansen over hva en utvidelse kan
registrere, og [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) og
[`plugins/git`](../../../plugins/git/README.md) er fungerende eksempler.

## Start fra skjelettet

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Fra en utsjekket kopi er `nav` det samme som `./venv/bin/python -m navigator`. Prosjektet den skriver:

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

Navigator leser den uten å importere utvidelsen, så en deaktivert eller inkompatibel utvidelse kjører aldri.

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

## Utvidelsesklassen

`entry` angir en underklasse av [`Plugin`](../../reference/navigator/plugin.md#plugin). Alle tre metodene er valgfrie:

- `register()` kjører ved start, før noe skjermbilde: abonner på kroker, registrer kommandoer og vindustyper.
- `start(app)` kjører når skrivebordet er tegnet: legg til menyvalg og taster.
- `stop(app)` kjører på vei ut.

Alt som gjøres gjennom `self.host` (en [`Host`](../../reference/navigator/lib/plugins/README.md#host)), angres når
utvidelsen stopper eller feiler, så `stop` har sjelden noe å gjøre.

En utvidelse med en innstilling, en kommando på et menyvalg og en tast, og en krok som nekter en sletting:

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

Merknader:

- `register_command` er for en kommando som ingen widget behandler; behandleren er `async def handler(app, command)`.
  Send med `refusal=lambda app, command: "..."` for å gjøre den grå med en grunn.
- `register_keys` fyller bare ledige taster, og brukerens egne bindinger vinner. Bind på `type(app)` for en tast som
  virker overalt, eller på en widgetklasse (`Manager`, `FileEditor`) for en som virker der.
- Hvert navn utvidelsen eier, begynner med `plugin_<id>`: innstillingsseksjoner, tabeller, stilark, vindustyper.
- Bruk `navkit.i18n.tr` for hver tekst og lever kataloger i `locales/`.
- Kroker, nyttelastene deres og hvilke som kan stanses med veto, er listet i [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Reglene hver behandler følger, er Navigators egne: `async def`-behandlere, ingen disk eller nettverk på løkken
(`asyncio.to_thread`), en dialogboks startet med `spawn` i stedet for å ventes på.

## Markering

En utvidelse kan inneholde `.nml`-komponenter (skjelettets `hello_dialog/`). Navigator kompilerer aldri markering når
den laster en utvidelse, så de genererte halvdelene følger med:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Laste den

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Andre steder Navigator leter: `plugins/` ved siden av `navigator.ini` (én mappe per utvidelsespakke), utvidelsene som
`nav plugin install` har lagt i `~/.local/share/navigator/plugins/`, og installerte pakker med et
`navigator.plugins`-inngangspunkt. En utvidelse som ikke lar seg importere eller kaster et unntak, utelates, med feilen
i `errors.log` og et varsel; den stopper aldri Navigator.

## `nav plugin check`

Kjør den før hver utgivelse; CI bør også gjøre det.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Hvert problem er en linje, *error* for det som hindrer utvidelsen i å lastes eller bli listet, *warning* for resten;
avslutningsstatusen er 1 ved en feil.

## Teste den

[`navigator.testing`](../../reference/navigator/testing.md) trenger ikke pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) setter hver XDG-mappe, innstillingene, databasen og krokene i
en tilstand som kastes etterpå, og [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) bygger en Navigator
på en falsk terminal med utvidelsen lastet av den ekte lasteren. `run_app` starter utvidelsen og stopper den til slutt.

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

Det samme, kjørt mot eksempelutvidelsen: F8 på en beskyttet fil blir nektet, og filen blir værende.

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

[Testing](16-testing.md) dekker `run_app`, `Until` og de andre ventefunksjonene.

## Publisering

Bygg wheel-pakken (`python -m build`), publiser den på PyPI eller i en GitHub-utgivelse, og åpne en pull request som legger
til `plugin-index/entries/<id>.toml`; da finner `nav plugin install <id>` den. Stegene står i
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
