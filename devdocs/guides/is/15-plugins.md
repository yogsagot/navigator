<!-- source: e62469c39342 -->
# Að skrifa viðbót

Viðbót er Python-pakki með `plugin.toml`, hlaðinn þegar Navigator ræsist. Þessi síða smíðar eina frá grunni upp í
prófaða skipun; [PLUGINS.md](../../../PLUGINS.md) er fullt uppflettirit um það sem viðbót getur skráð, og
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) og
[`plugins/git`](../../../plugins/git/README.md) eru viðbætur sem virka.

## Byrjaðu á beinagrindinni

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Úr útgáfu af geymslunni (checkout) er `nav` það sama og `./venv/bin/python -m navigator`. Verkefnið sem það skrifar:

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

Navigator les hana án þess að flytja viðbótina inn, svo óvirk eða ósamhæfð viðbót keyrir aldrei.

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

## Klasi viðbótarinnar

`entry` nefnir undirklasa [`Plugin`](../../reference/navigator/plugin.md#plugin). Allar þrjár aðferðirnar eru
valkvæðar:

- `register()` keyrir við ræsingu, á undan öllum skjámyndum: gerstu áskrifandi að krókum, skráðu skipanir og
  gluggategundir.
- `start(app)` keyrir þegar skjáborðið hefur verið teiknað: bættu við valmyndaratriðum og lyklum.
- `stop(app)` keyrir við lokun.

Allt sem er gert í gegnum `self.host` (sem er [`Host`](../../reference/navigator/lib/plugins/README.md#host)) er
afturkallað þegar viðbótin stöðvast eða bregst, svo `stop` hefur sjaldan eitthvað að gera.

Viðbót með stillingu, skipun á valmyndaratriði og lykli, og krók sem neitar eyðingu:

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

Athugasemdir:

- `register_command` er fyrir skipun sem enginn viðmótshluti meðhöndlar; meðhöndlarinn er
  `async def handler(app, command)`. Gefðu `refusal=lambda app, command: "..."` til að gera hana gráa með ástæðu.
- `register_keys` fyllir aðeins lausa lykla, og eigin flýtilyklar notandans ráða. Bindu á `type(app)` fyrir lykil
  sem virkar alls staðar, eða á klasa viðmótshluta (`Manager`, `FileEditor`) fyrir lykil sem virkar þar.
- Hvert nafn sem viðbótin á byrjar á `plugin_<id>`: hlutar stillinga, töflur, stílblöð, gluggategundir.
- Notaðu `navkit.i18n.tr` fyrir hvern texta og láttu þýðingaskrár fylgja í `locales/`.
- Krókar, gögn þeirra (payload) og hverjum þeirra er hægt að neita eru taldir upp í [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Reglurnar sem hver meðhöndlari heldur eru reglur Navigator sjálfs: `async def`-meðhöndlarar, enginn diskur eða net á
lykkjunni (`asyncio.to_thread`), svargluggi ræstur með `spawn` frekar en að beðið sé eftir honum.

## Ívaf

Viðbót getur innihaldið `.nml`-íhluti (`hello_dialog/` í beinagrindinni). Navigator þýðir aldrei ívaf þegar það hleður
viðbót, svo mynduðu helmingarnir fylgja með henni:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Að hlaða henni

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Aðrir staðir sem Navigator leitar á: `plugins/` við hliðina á `navigator.ini` (ein mappa fyrir hvern viðbótarpakka),
viðbæturnar sem `nav plugin install` setti í `~/.local/share/navigator/plugins/`, og uppsettir pakkar með
`navigator.plugins`-inngangspunkt (entry point). Viðbót sem tekst ekki að flytja inn eða kastar villu er sleppt, með
villuna í `errors.log` og tilkynningu; hún stöðvar aldrei Navigator.

## `nav plugin check`

Keyrðu það fyrir hverja útgáfu; CI ætti að gera það líka.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Hvert vandamál er ein lína, *error* fyrir það sem kemur í veg fyrir að viðbótin hlaðist eða sé skráð í skrána yfir
viðbætur, *warning* fyrir hitt; skilagildið er 1 ef villa finnst.

## Að prófa hana

[`navigator.testing`](../../reference/navigator/testing.md) þarf ekki pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) setur allar XDG-möppur, stillingarnar, gagnagrunninn og
krókana í einnota stöðu, og [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) smíðar Navigator á
gerviútstöð (fake terminal) með viðbótina hlaðna af raunverulega hleðslutækinu. `run_app` ræsir viðbótina og stöðvar
hana í lokin.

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

Það sama, keyrt á dæmaviðbótinni: F8 á varða skrá er hafnað, og skráin er kyrr.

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

[Prófanir](16-testing.md) fjalla um `run_app`, `Until` og hinar biðaðferðirnar.

## Útgáfa

Byggðu wheel-pakkann (`python -m build`), gefðu hann út á PyPI eða í GitHub-útgáfu, og opnaðu pull request sem bætir
við `plugin-index/entries/<id>.toml`; þá finnur `nav plugin install <id>` hann. Skrefin eru í
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
