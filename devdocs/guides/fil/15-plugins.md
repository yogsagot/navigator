<!-- source: e62469c39342 -->
# Pagsulat ng plugin

Ang plugin ay isang Python package na may `plugin.toml`, na nilo-load kapag nagsimula ang Navigator. Bumubuo ang
pahinang ito ng isa mula sa wala hanggang sa isang na-test na utos; ang [PLUGINS.md](../../../PLUGINS.md) ang buong
sanggunian ng lahat ng puwedeng i-register ng plugin, at ang
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) at
[`plugins/git`](../../../plugins/git/README.md) ay mga gumaganang plugin.

## Simulan sa skeleton

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Mula sa checkout, ang `nav` ay `./venv/bin/python -m navigator`. Ang proyektong isinusulat nito:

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

Binabasa ito ng Navigator nang hindi ini-import ang plugin, kaya hindi kailanman tumatakbo ang naka-disable o hindi
tugmang plugin.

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

## Ang class ng plugin

Pinapangalanan ng `entry` ang isang subclass ng [`Plugin`](../../reference/navigator/plugin.md#plugin). Opsyonal ang
lahat ng tatlong method:

- Tumatakbo ang `register()` sa pagsisimula, bago ang anumang screen: mag-subscribe sa mga hook, mag-register ng mga
  utos at uri ng window.
- Tumatakbo ang `start(app)` kapag naiguhit na ang desktop: magdagdag ng mga item ng menu at mga key.
- Tumatakbo ang `stop(app)` sa paglabas.

Ang lahat ng ginawa sa pamamagitan ng `self.host` (isang
[`Host`](../../reference/navigator/lib/plugins/README.md#host)) ay binabawi kapag huminto o pumalya ang plugin, kaya
bihirang may gawain ang `stop`.

Isang plugin na may setting, isang utos sa item ng menu at sa key, at isang hook na tumatanggi sa isang erase:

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

Mga tala:

- Ang `register_command` ay para sa utos na walang widget na humahawak; ang handler ay
  `async def handler(app, command)`. Ipasa ang `refusal=lambda app, command: "..."` para gawin itong kulay-abo na may
  dahilan.
- Pinupunan lang ng `register_keys` ang mga bakanteng key, at nananaig ang sariling binding ng user. Mag-bind sa
  `type(app)` para sa key na gumagana kahit saan, o sa class ng widget (`Manager`, `FileEditor`) para sa key na gumagana
  doon.
- Bawat pangalang pag-aari ng plugin ay nagsisimula sa `plugin_<id>`: mga section ng setting, mga table, mga stylesheet,
  mga uri ng window.
- Gamitin ang `navkit.i18n.tr` para sa bawat caption at isama ang mga catalogue sa `locales/`.
- Nakalista sa [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) ang mga hook, ang mga payload nila
  at kung alin ang puwedeng i-veto.

Ang mga panuntunang sinusunod ng bawat handler ay ang sa Navigator mismo: `async def` na mga handler, walang disk o
network sa loop (`asyncio.to_thread`), at dialog na sinisimulan sa `spawn` sa halip na ina-await.

## Markup

Maaaring may hawak na `.nml` na mga component ang plugin (ang `hello_dialog/` ng skeleton). Hindi kailanman kino-compile
ng Navigator ang markup kapag nilo-load nito ang plugin, kaya kasama ng plugin ang mga generated na kalahati:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Pag-load nito

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Iba pang lugar na tinitingnan ng Navigator: ang `plugins/` sa tabi ng `navigator.ini` (isang direktoryo bawat package
ng plugin), ang mga plugin na inilagay ng `nav plugin install` sa `~/.local/share/navigator/plugins/`, at ang mga
naka-install na package na may entry point na `navigator.plugins`. Ang plugin na pumalya sa pag-import o nagre-raise ng
exception ay hindi isinasama, kasama ang error sa `errors.log` at isang toast; hindi nito kailanman pinipigilan ang
Navigator.

## `nav plugin check`

Patakbuhin ito bago ang bawat release; dapat ding gawin ito ng CI.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Isang linya ang bawat problema, *error* para sa pumipigil sa pag-load ng plugin o sa pagkakalista nito, *warning* para sa
iba; ang exit status ay 1 kapag may error.

## Pag-test nito

Hindi kailangan ng [`navigator.testing`](../../reference/navigator/testing.md) ang pytest. Inilalagay ng
[`Sandbox`](../../reference/navigator/testing.md#sandbox) ang bawat XDG directory, ang mga setting, ang database at ang
mga hook sa isang pansamantalang estado, at bumubuo ang [`plugin_app()`](../../reference/navigator/testing.md#plugin_app)
ng Navigator sa isang pekeng terminal na naka-load ang plugin sa pamamagitan ng totoong loader. Sinisimulan ng `run_app`
ang plugin at itinitigil ito sa dulo.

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

Ganoon din, pinatakbo sa halimbawang plugin: tinatanggihan ang F8 sa isang protektadong file, at nananatili ang file.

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

Tinatalakay ng [Pagte-test](16-testing.md) ang `run_app`, `Until` at ang iba pang paghihintay.

## Paglalathala

I-build ang wheel (`python -m build`), ilathala ito sa PyPI o sa isang GitHub release, at magbukas ng pull request na
nagdaragdag ng `plugin-index/entries/<id>.toml`; pagkatapos ay mahahanap ito ng `nav plugin install <id>`. Nasa
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) ang mga hakbang.
