<!-- source: e62469c39342 -->
# Plagin ýazmak

Plagin `plugin.toml` faýly bolan we Navigator başlanda ýüklenýän Python paketidir. Bu sahypa noldan başlap synagdan geçirilen buýruga çenli bir plagin gurýar; [PLUGINS.md](../../../PLUGINS.md) plaginiň hasaba alyp bilýän ähli zadynyň doly salgylanmasydyr, [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) we [`plugins/git`](../../../plugins/git/README.md) bolsa işleýän plaginlerdir.

## Skeletden başlaň

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Çeşme kodunyň göçürmesinde `nav` diýmek `./venv/bin/python -m navigator` diýmekdir. Onuň ýazýan taslamasy:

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

Navigator ony plagini import etmezden okaýar, şonuň üçin öçürilen ýa-da gabat gelmeýän plagin hiç haçan işlemeýär.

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

## Plagin klasy

`entry` [`Plugin`](../../reference/navigator/plugin.md#plugin) klasynyň kiçi klasyny görkezýär. Üç metodyň üçüsi hem hökmany däl:

- `register()` başlanda, islendik ekrandan öň işleýär: ilgeklere ýazylyň, buýruklary we penjire görnüşlerini hasaba alyň.
- `start(app)` iş stoly çyzylandan soň bir gezek işleýär: menýu elementlerini we düwmeleri goşuň.
- `stop(app)` çykyşda işleýär.

`self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)) arkaly edilen ähli zat plagin duranda ýa-da şowsuz bolanda yzyna gaýtarylýar, şonuň üçin `stop` metodynda seýrek iş bolýar.

Sazlamasy, menýu elementinde we düwmede buýrugy hem-de pozmagy ret edýän ilgegi bolan plagin:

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

Bellikler:

- `register_command` hiç bir widjetiň işlemeýän buýrugy üçin; işleýji `async def handler(app, command)`. Ony sebäbi bilen çal reňkde görkezmek üçin `refusal=lambda app, command: "..."` beriň.
- `register_keys` diňe boş düwmeleri doldurýar, ulanyjynyň öz baglamalary bolsa ýeňýär. Hemme ýerde işleýän düwme üçin `type(app)`-a, belli bir ýerde işleýän düwme üçin widjet klasyna (`Manager`, `FileEditor`) baglaň.
- Plaginiň eýeçiligindäki her at `plugin_<id>` bilen başlaýar: sazlama bölümleri, tablisalar, stil tablisalary, penjire görnüşleri.
- Her ýazgy üçin `navkit.i18n.tr` ulanyň we kataloglary `locales/` içinde ýollaň.
- Ilgekler, olaryň maglumatlary we haýsylarynyň weto edilip bilinjekdigi [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) içinde sanalýar.

Her işleýjiniň saklaýan düzgünleri Navigator-yň öz düzgünleridir: `async def` işleýjiler, siklde disk ýa-da tor ýok (`asyncio.to_thread`), dialog penjiresi garaşylman däl-de, `spawn` bilen başladylýar.

## Belgileme

Plaginde `.nml` komponentleri bolup biler (skeletiň `hello_dialog/` bukjasy). Navigator plagini ýükläninde belgilemäni hiç haçan kompilirlemeýär, şonuň üçin döredilen ýarymlar onuň bilen bile ýollanýar:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Ony ýüklemek

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator-yň gözleýän beýleki ýerleri: `navigator.ini` ýanyndaky `plugins/` (her plagin paketi üçin bir bukja), `nav plugin install` buýrugynyň `~/.local/share/navigator/plugins/` içine goýan plaginleri we `navigator.plugins` giriş nokady bolan gurnalan paketler. Import edilmeýän ýa-da kadadan çykma döredýän plagin ýalňyşlygy `errors.log` içinde we habarnama bilen çetde galdyrylýar; ol Navigator-y hiç haçan duruzmaýar.

## `nav plugin check`

Ony her çykarylyşdan öň işlediň; CI hem işletmeli.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Her mesele bir setirdir: plagini ýüklemäge ýa-da sanawa goşulmaga päsgel berýän zat üçin *error* (ýalňyşlyk), galanlary üçin *warning* (duýduryş); ýalňyşlykda çykyş kody 1 bolýar.

## Ony synagdan geçirmek

[`navigator.testing`](../../reference/navigator/testing.md) pytest talap etmeýär. [`Sandbox`](../../reference/navigator/testing.md#sandbox) ähli XDG bukjalaryny, sazlamalary, maglumat bazasyny we ilgekleri wagtlaýyn ýagdaýa geçirýär, [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) bolsa hakyky ýükleýji bilen plagin ýüklenen Navigator-y ýasama terminalda gurýar. `run_app` plagini işe girizýär we ahyrynda duruzýar.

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

Şol bir zat, mysal plagine garşy işledilen: goralýan faýlda `F8` ret edilýär we faýl galýar.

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

[Testirlemek](16-testing.md) `run_app`, `Until` we beýleki garaşmalary düşündirýär.

## Çap etmek

Wheel-i guruň (`python -m build`), ony PyPI-da ýa-da GitHub çykarylyşynda çap ediň we `plugin-index/entries/<id>.toml` goşýan pull request açyň; şondan soň `nav plugin install <id>` ony tapýar. Ädimler [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) içinde.
