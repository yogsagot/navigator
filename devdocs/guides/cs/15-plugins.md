<!-- source: e62469c39342 -->
# Psaní zásuvného modulu

Zásuvný modul je balíček Pythonu se souborem `plugin.toml`, načtený při startu Navigatoru. Tato stránka ho sestaví od
nuly až po otestovaný příkaz; [PLUGINS.md](../../../PLUGINS.md) je úplná reference toho, co může zásuvný modul
registrovat, a [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) a
[`plugins/git`](../../../plugins/git/README.md) jsou funkční příklady.

## Začněte od kostry

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Z pracovní kopie repozitáře je `nav` totéž co `./venv/bin/python -m navigator`. Projekt, který vytvoří:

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

Navigator ho čte bez importu zásuvného modulu, takže vypnutý nebo nekompatibilní zásuvný modul se nikdy nespustí.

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

## Třída zásuvného modulu

`entry` jmenuje podtřídu [`Plugin`](../../reference/navigator/plugin.md#plugin). Všechny tři metody jsou nepovinné:

- `register()` běží při startu, před jakoukoli obrazovkou: přihlaste se k hookům, registrujte příkazy a druhy oken.
- `start(app)` běží, jakmile je plocha vykreslena: přidejte položky nabídek a klávesy.
- `stop(app)` běží při ukončení.

Vše, co se udělá přes `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)), se vrátí zpět, když
se zásuvný modul zastaví nebo selže, takže `stop` má práci jen zřídka.

Zásuvný modul s nastavením, příkazem na položce nabídky a na klávese a s hookem, který odmítne mazání:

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

Poznámky:

- `register_command` je pro příkaz, který neobsluhuje žádný widget; obsluha je `async def handler(app, command)`.
  Předejte `refusal=lambda app, command: "..."`, chcete-li ho zašednout s uvedením důvodu.
- `register_keys` obsadí jen volné klávesy a uživatelova vlastní přiřazení mají přednost. Na `type(app)` přiřaďte
  klávesu, která má fungovat všude, na třídu widgetu (`Manager`, `FileEditor`) klávesu, která má fungovat tam.
- Každý název, který zásuvnému modulu patří, začíná `plugin_<id>`: sekce nastavení, tabulky, šablony stylů, druhy
  oken.
- Pro každý popisek používejte `navkit.i18n.tr` a katalogy dodávejte v `locales/`.
- Hooky, jejich data a to, které lze vetovat, uvádí [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Pravidla, která dodržuje každá obsluha, jsou stejná jako v samotném Navigatoru: obsluhy `async def`, žádný disk ani
síť na smyčce (`asyncio.to_thread`), dialogové okno spuštěné přes `spawn`, ne očekávané pomocí await.

## Značkování

Zásuvný modul může obsahovat komponenty `.nml` (v kostře `hello_dialog/`). Navigator při načítání zásuvného modulu
značkování nikdy nekompiluje, takže generované poloviny se dodávají s ním:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Načtení

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Další místa, kde Navigator hledá: `plugins/` vedle `navigator.ini` (adresář pro každý balíček zásuvného modulu),
zásuvné moduly, které `nav plugin install` uložil do `~/.local/share/navigator/plugins/`, a nainstalované balíčky se
vstupním bodem `navigator.plugins`. Zásuvný modul, který se nepodaří importovat nebo který vyvolá výjimku, je
vynechán, s chybou v `errors.log` a s oznámením; Navigator nikdy nezastaví.

## `nav plugin check`

Spouštějte ho před každým vydáním; CI by mělo také.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Každý problém je jeden řádek, *error* pro to, co zásuvnému modulu brání v načtení nebo v zařazení do seznamu,
*warning* pro ostatní; při chybě je návratový kód 1.

## Testování

[`navigator.testing`](../../reference/navigator/testing.md) nepotřebuje pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) uvede všechny adresáře XDG, nastavení, databázi a hooky do
jednorázového stavu a [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) sestaví Navigator na falešném
terminálu se zásuvným modulem načteným skutečným zavaděčem. `run_app` zásuvný modul spustí a na konci zastaví.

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

Totéž proti ukázkovému zásuvnému modulu: F8 na chráněném souboru je odmítnuto a soubor zůstane.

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

[Testování](16-testing.md) popisuje `run_app`, `Until` a další čekání.

## Zveřejnění

Sestavte wheel (`python -m build`), zveřejněte ho na PyPI nebo ve vydání na GitHubu a otevřete pull request, který
přidá `plugin-index/entries/<id>.toml`; pak ho `nav plugin install <id>` najde. Postup je v
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
