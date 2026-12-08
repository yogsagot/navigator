<!-- source: e62469c39342 -->
# Plugina kirjutamine

Plugin on Pythoni pakett failiga `plugin.toml`, mis laaditakse Navigatori käivitumisel. See leht ehitab ühe nullist
kuni testitud käsuni; [PLUGINS.md](../../../PLUGINS.md) on täielik teatmik selle kohta, mida plugin registreerida
saab, ning [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) ja
[`plugins/git`](../../../plugins/git/README.md) on töötavad pluginad.

## Alustage karkassist

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Lähtekoodi koopiast on `nav` sama mis `./venv/bin/python -m navigator`. Projekt, mille see kirjutab:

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

Navigator loeb seda pluginat importimata, nii et keelatud või ühildumatu plugin ei käivitu kunagi.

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

## Plugina klass

`entry` nimetab [`Plugin`](../../reference/navigator/plugin.md#plugin)-i alamklassi. Kõik kolm meetodit on
valikulised:

- `register()` käivitub alguses, enne ühtegi ekraani: konksude tellimine, käskude ja aknaliikide registreerimine.
- `start(app)` käivitub, kui töölaud on joonistatud: menüükäskude ja klahvide lisamine.
- `stop(app)` käivitub väljumisel.

Kõik, mis on tehtud `self.host`-i (üks [`Host`](../../reference/navigator/lib/plugins/README.md#host)) kaudu, võetakse
tagasi, kui plugin peatub või ebaõnnestub, nii et `stop`-il on harva midagi teha.

Plugin, millel on säte, käsk menüükäsu ja klahviga ning konks, mis keeldub kustutamisest:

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

Märkused:

- `register_command` on käsu jaoks, mida ükski vidin ei käsitle; käsitleja on `async def handler(app, command)`.
  Andke `refusal=lambda app, command: "..."`, et muuta see põhjusega halliks.
- `register_keys` täidab ainult vabu klahve ja kasutaja enda klahviseosed võidavad. Siduge `type(app)`-iga klahvi
  jaoks, mis töötab kõikjal, või vidinaklassiga (`Manager`, `FileEditor`) klahvi jaoks, mis töötab seal.
- Iga nimi, mis pluginale kuulub, algab `plugin_<id>`-ga: sätete jaotised, tabelid, stiililehed, aknaliigid.
- Kasutage iga pealkirja jaoks `navkit.i18n.tr`-i ja tarnige tõlkekataloogid kataloogis `locales/`.
- Konksud, nende andmed ja see, millistele saab vetot panna, on loetletud failis
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Reeglid, mida iga käsitleja järgib, on Navigatori enda omad: `async def` käsitlejad, ei mingit ketast ega võrku
tsüklis (`asyncio.to_thread`), dialoogiaken käivitatakse `spawn`-iga, mitte ei oodata.

## Märgistus

Pluginal võivad olla `.nml`-komponendid (karkassi `hello_dialog/`). Navigator ei kompileeri pluginat laadides kunagi
märgistust, nii et genereeritud pooled tarnitakse koos sellega:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Selle laadimine

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Teised kohad, kust Navigator otsib: `plugins/` faili `navigator.ini` kõrval (kataloog iga pluginapaketi kohta),
pluginad, mille `nav plugin install` pani kataloogi `~/.local/share/navigator/plugins/`, ja paigaldatud paketid, millel
on `navigator.plugins` sisenemispunkt. Plugin, mille importimine ebaõnnestub või mis tõstatab erindi, jäetakse välja,
viga läheb faili `errors.log` ja ilmub hüpikteade; see ei peata kunagi Navigatori.

## `nav plugin check`

Käivitage see enne iga väljalaset; CI peaks seda samuti tegema.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Iga probleem on üks rida: *error* selle kohta, mis takistab plugina laadimist või loendisse kandmist, *warning*
ülejäänu kohta; vea korral on väljumiskood 1.

## Selle testimine

[`navigator.testing`](../../reference/navigator/testing.md) ei vaja pytesti.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) paneb kõik XDG kataloogid, seaded, andmebaasi ja konksud
äraviskamisolekusse ning [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) ehitab Navigatori
võltsterminalile, plugin laaditud päris laaduriga. `run_app` käivitab plugina ja peatab selle lõpus.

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

Sama, käivitatuna näidisplugina vastu: F8 kaitstud failil lükatakse tagasi ja fail jääb alles.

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

[Testimine](16-testing.md) käsitleb `run_app`-i, `Until`-i ja teisi ootamisviise.

## Avaldamine

Ehitage wheel (`python -m build`), avaldage see PyPI-s või GitHubi väljalaskes ja avage tõmbetaotlus, mis lisab
`plugin-index/entries/<id>.toml`; seejärel leiab `nav plugin install <id>` selle üles. Sammud on failis
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
