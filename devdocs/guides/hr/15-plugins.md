<!-- source: e62469c39342 -->
# Pisanje dodatka

Dodatak je Python paket s datotekom `plugin.toml`, koji se učitava pri pokretanju Navigatora. Ova stranica gradi
dodatak od nule do testirane naredbe; [PLUGINS.md](../../../PLUGINS.md) je potpuni priručnik o tome što dodatak može
registrirati, a [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) i
[`plugins/git`](../../../plugins/git/README.md) su dodaci koji rade.

## Početak od kostura

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Iz kopije repozitorija `nav` je `./venv/bin/python -m navigator`. Projekt koji stvara:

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

Navigator čita tu datoteku bez uvoza dodatka, pa se onemogućeni ili nekompatibilni dodatak nikad ne izvodi.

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

## Klasa dodatka

`entry` imenuje podklasu klase [`Plugin`](../../reference/navigator/plugin.md#plugin). Sve tri metode su neobavezne:

- `register()` se izvodi pri pokretanju, prije ijednog zaslona: pretplata na kuke, registracija naredbi i vrsta
  prozora.
- `start(app)` se izvodi kad je radna površina iscrtana: dodavanje stavki izbornika i tipki.
- `stop(app)` se izvodi pri izlasku.

Sve što je učinjeno kroz `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)) poništava se
kad se dodatak zaustavi ili ne uspije, pa `stop` rijetko ima posla.

Dodatak s postavkom, naredbom na stavki izbornika i tipki te kukom koja odbija brisanje:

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

Napomene:

- `register_command` je za naredbu koju ne obrađuje nijedan widget; rukovatelj je `async def handler(app, command)`.
  Proslijedite `refusal=lambda app, command: "..."` da je prikažete sivo s razlogom.
- `register_keys` popunjava samo slobodne tipke, a korisnikovi vlastiti prečaci imaju prednost. Vežite na
  `type(app)` za tipku koja radi svugdje ili na klasu widgeta (`Manager`, `FileEditor`) za tipku koja radi ondje.
- Svako ime koje dodatak posjeduje počinje s `plugin_<id>`: odjeljci postavki, tablice, stilske tablice, vrste
  prozora.
- Za svaki naziv koristite `navkit.i18n.tr` i isporučite kataloge u `locales/`.
- Kuke, njihovi podaci i koje se od njih mogu vetom odbiti navedeni su u [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Pravila koja poštuje svaki rukovatelj ista su kao Navigatorova: rukovatelji `async def`, nikakav disk ni mreža na
petlji (`asyncio.to_thread`), dijaloški okvir pokrenut pomoću `spawn`, a ne čekan.

## Označavanje

Dodatak može sadržavati `.nml` komponente (`hello_dialog/` u kosturu). Navigator nikad ne prevodi označavanje kad
učitava dodatak, pa se generirane polovice isporučuju s njim:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Učitavanje

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Druga mjesta na kojima Navigator traži: `plugins/` pokraj `navigator.ini` (jedna mapa za svaki paket dodatka),
dodaci koje je `nav plugin install` stavio u `~/.local/share/navigator/plugins/` i instalirani paketi s ulaznom
točkom `navigator.plugins`. Dodatak koji se ne uspije uvesti ili baci iznimku izostavlja se, uz pogrešku u
`errors.log` i skočnu obavijest; nikad ne zaustavlja Navigator.

## `nav plugin check`

Pokrenite ga prije svakog izdanja; CI bi također trebao.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Svaki je problem jedan redak, *error* za ono što sprječava učitavanje ili navođenje dodatka, *warning* za ostalo;
izlazni status je 1 kod pogreške.

## Testiranje

[`navigator.testing`](../../reference/navigator/testing.md) ne treba pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) stavlja svaku XDG mapu, postavke, bazu podataka i kuke u
privremeno stanje za jednokratnu upotrebu, a [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) stvara
Navigator na lažnom terminalu s dodatkom koji je učitao pravi učitavač. `run_app` pokreće dodatak i na kraju ga
zaustavlja.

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

Isto, pokrenuto na primjeru dodatka: F8 na zaštićenoj datoteci se odbija, a datoteka ostaje.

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

[Testiranje](16-testing.md) opisuje `run_app`, `Until` i ostala čekanja.

## Objavljivanje

Izgradite wheel (`python -m build`), objavite ga na PyPI-ju ili u izdanju na GitHubu i otvorite pull request koji
dodaje `plugin-index/entries/<id>.toml`; tada ga `nav plugin install <id>` pronalazi. Koraci su u
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
