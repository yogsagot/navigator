<!-- source: e62469c39342 -->
# Pisanje vtičnika

Vtičnik je paket Python z datoteko `plugin.toml`, ki se naloži ob zagonu Navigatorja. Ta stran ga zgradi iz nič do
preizkušenega ukaza; [PLUGINS.md](../../../PLUGINS.md) je popoln priročnik o tem, kaj lahko vtičnik registrira,
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) in
[`plugins/git`](../../../plugins/git/README.md) pa sta delujoča vtičnika.

## Začnite z ogrodjem

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Iz delovne kopije repozitorija je `nav` enako kot `./venv/bin/python -m navigator`. Projekt, ki ga zapiše:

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

Navigator ga prebere, ne da bi uvozil vtičnik, zato onemogočen ali nezdružljiv vtičnik nikoli ne teče.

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

## Razred vtičnika

`entry` poimenuje podrazred [`Plugin`](../../reference/navigator/plugin.md#plugin). Vse tri metode so neobvezne:

- `register()` se izvede ob zagonu, pred vsakim zaslonom: naročite se na kavlje, registrirajte ukaze in vrste oken.
- `start(app)` se izvede, ko je namizje izrisano: dodajte menijske ukaze in tipke.
- `stop(app)` se izvede ob izhodu.

Vse, kar je narejeno prek `self.host` (primerek [`Host`](../../reference/navigator/lib/plugins/README.md#host)), se
razveljavi, ko se vtičnik ustavi ali odpove, zato ima `stop` le redko kaj dela.

Vtičnik z nastavitvijo, ukazom na menijskem ukazu in tipki ter kavljem, ki zavrne brisanje:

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

Opombe:

- `register_command` je za ukaz, ki ga ne obravnava noben gradnik; obravnavalnik je `async def handler(app, command)`.
  Podajte `refusal=lambda app, command: "..."`, da ga zatemnite z razlogom.
- `register_keys` zapolni le proste tipke, uporabnikove lastne bližnjice tipkovnice pa imajo prednost. Vežite na
  `type(app)` za tipko, ki deluje povsod, ali na razred gradnika (`Manager`, `FileEditor`) za tipko, ki deluje tam.
- Vsako ime, ki pripada vtičniku, se začne s `plugin_<id>`: razdelki nastavitev, tabele, slogovne datoteke, vrste oken.
- Za vsak napis uporabite `navkit.i18n.tr` in kataloge priložite v `locales/`.
- Kavlji, njihovi podatki in kateri od njih se dajo zavrniti, so našteti v [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Pravila, ki jih upošteva vsak obravnavalnik, so Navigatorjeva lastna: obravnavalniki `async def`, nobenega dostopa do
diska ali omrežja v zanki (`asyncio.to_thread`), pogovorno okno, zagnano s `spawn` namesto počakano z `await`.

## Oznake

Vtičnik lahko vsebuje komponente `.nml` (`hello_dialog/` v ogrodju). Navigator ob nalaganju vtičnika oznak nikoli ne
prevaja, zato so generirane polovice priložene:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Nalaganje

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Druga mesta, kjer Navigator išče: `plugins/` poleg `navigator.ini` (mapa za vsak paket vtičnika), vtičniki, ki jih je
`nav plugin install` namestil v `~/.local/share/navigator/plugins/`, in nameščeni paketi z vstopno točko
`navigator.plugins`. Vtičnik, ki ga ni mogoče uvoziti ali ki sproži izjemo, je izpuščen, z napako v `errors.log` in
obvestilom; Navigatorja nikoli ne ustavi.

## `nav plugin check`

Poženite ga pred vsako izdajo; CI naj ga tudi.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Vsaka težava je ena vrstica, *error* za to, kar preprečuje nalaganje vtičnika ali njegov vpis v seznam, *warning* za
ostalo; izhodna koda je ob napaki 1.

## Testiranje

[`navigator.testing`](../../reference/navigator/testing.md) ne potrebuje pytesta.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) postavi vse mape XDG, nastavitve, podatkovno zbirko in kavlje
v začasno stanje, [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) pa zgradi Navigator na lažnem
terminalu z vtičnikom, ki ga naloži pravi nalagalnik. `run_app` vtičnik zažene in ga na koncu ustavi.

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

Isto, pognano na primeru vtičnika: F8 na zaščiteni datoteki je zavrnjen in datoteka ostane.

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

[Testiranje](16-testing.md) opisuje `run_app`, `Until` in druga čakanja.

## Objava

Zgradite wheel (`python -m build`), ga objavite na PyPI ali v izdaji na GitHubu in odprite pull request, ki doda
`plugin-index/entries/<id>.toml`; nato ga `nav plugin install <id>` najde. Koraki so v
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
