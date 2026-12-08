<!-- source: e62469c39342 -->
# Osagarri bat idaztea

Osagarri bat `plugin.toml` fitxategi bat duen Python pakete bat da, Navigator abiaraztean kargatzen dena. Orri honek bat eraikitzen du hutsetik probatutako komando bateraino; [PLUGINS.md](../../../PLUGINS.md) da osagarri batek erregistra dezakeen guztiaren erreferentzia osoa, eta [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) eta [`plugins/git`](../../../plugins/git/README.md) dabiltzan adibideak dira.

## Eskeletotik abiatu

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Deskarga batetik (checkout), `nav` `./venv/bin/python -m navigator` da. Idazten duen proiektua:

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

Navigatorrek osagarria inportatu gabe irakurtzen du, eta horrela desgaitutako edo bateraezina den osagarri bat ez da inoiz exekutatzen.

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

## Osagarriaren klasea

`entry` gakoak [`Plugin`](../../reference/navigator/plugin.md#plugin) azpiklase bat izendatzen du. Hiru metodoak aukerakoak dira:

- `register()` abiaraztean exekutatzen da, edozein pantailaren aurretik: harpidetu amuetara, erregistratu komandoak eta leiho-motak.
- `start(app)` mahaigaina margotu ondoren exekutatzen da: gehitu menu-sarrerak eta teklak.
- `stop(app)` irteteko bidean exekutatzen da.

`self.host` bidez ([`Host`](../../reference/navigator/lib/plugins/README.md#host) bat) egindako guztia desegin egiten da osagarria gelditzen denean edo huts egiten duenean, beraz `stop` metodoak gutxitan izaten du zereginik.

Ezarpen bat, menu-sarrera batean eta tekla batean dagoen komando bat, eta ezabatze bati uko egiten dion amu bat dituen osagarri bat:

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

Oharrak:

- `register_command` inongo widgetek kudeatzen ez duen komando baterako da; kudeatzailea `async def handler(app, command)` da. Pasatu `refusal=lambda app, command: "..."` arrazoi batekin grisez jartzeko.
- `register_keys` metodoak tekla libreak bakarrik betetzen ditu, eta erabiltzailearen laster-teklek irabazten dute. Lotu `type(app)` klasean leku guztietan dabilen tekla baterako, edo widget-klase batean (`Manager`, `FileEditor`) han dabilen baterako.
- Osagarriaren izen guztiak `plugin_<id>` aurrizkiarekin hasten dira: ezarpen-atalak, taulak, estilo-orriak, leiho-motak.
- Erabili `navkit.i18n.tr` epigrafe guztietarako, eta banatu katalogoak `locales/` karpetan.
- Amuak, haien datuak eta zeintzuei jar dakiekeen betoa [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) fitxategian daude zerrendatuta.

Kudeatzaile guztiek betetzen dituzten arauak Navigatorrenak berak dira: `async def` kudeatzaileak, ez diskorik ez sarerik begiztan (`asyncio.to_thread`), eta elkarrizketa-koadroa `spawn` bidez abiarazten da, ez `await` bidez itxaroten.

## Markaketa

Osagarri batek `.nml` osagaiak izan ditzake (eskeletoaren `hello_dialog/`). Navigatorrek ez du inoiz markaketa konpilatzen osagarri bat kargatzean, beraz sortutako erdiak harekin batera banatzen dira:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Kargatzea

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigatorrek begiratzen duen beste leku batzuk: `plugins/`, `navigator.ini`-ren ondoan (karpeta bat osagarri-pakete bakoitzeko), `nav plugin install` komandoak `~/.local/share/navigator/plugins/` karpetan jarritako osagarriak, eta `navigator.plugins` sarrera-puntua duten instalatutako paketeak. Inportatzean huts egiten duen edo salbuespena jaurtitzen duen osagarri bat kanpoan geratzen da, errorea `errors.log` fitxategian eta jakinarazpen batekin; ez du inoiz Navigator geldiarazten.

## `nav plugin check`

Exekutatu argitalpen bakoitzaren aurretik; CIk ere bai.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Arazo bakoitza lerro bat da: *error* osagarria kargatzea edo zerrendatzea galarazten duenerako, *warning* gainerakoetarako; irteera-egoera 1 da errore bat dagoenean.

## Probatzea

[`navigator.testing`](../../reference/navigator/testing.md) moduluak ez du pytest behar. [`Sandbox`](../../reference/navigator/testing.md#sandbox) klaseak XDG karpeta guztiak, ezarpenak, datu-basea eta amuak behin erabiltzeko egoera batean jartzen ditu, eta [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) funtzioak terminal faltsu batean Navigator bat eraikitzen du, osagarria benetako kargatzaileak kargatuta. `run_app` funtzioak osagarria abiarazten du eta amaieran gelditzen du.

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

Gauza bera, adibideko osagarriaren aurka exekutatuta: babestutako fitxategi baten gaineko F8-ri uko egiten zaio, eta fitxategia bertan geratzen da.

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

[Probak](16-testing.md) orriak `run_app`, `Until` eta gainerako itxaroteak azaltzen ditu.

## Argitaratzea

Eraiki wheel-a (`python -m build`), argitaratu PyPIn edo GitHubeko argitalpen batean, eta ireki `plugin-index/entries/<id>.toml` gehitzen duen pull request bat; orduan `nav plugin install <id>` komandoak aurkituko du. Urratsak [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) fitxategian daude.
