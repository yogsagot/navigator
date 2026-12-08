<!-- source: e62469c39342 -->
# Bővítmény írása

A bővítmény egy `plugin.toml` fájllal rendelkező Python-csomag, amelyet a Navigator induláskor tölt be. Ez az oldal a semmiből egy tesztelt parancsig épít fel egyet; a [PLUGINS.md](../../../PLUGINS.md) a teljes referencia arról, mit regisztrálhat egy bővítmény, az [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) és a [`plugins/git`](../../../plugins/git/README.md) pedig működő bővítmények.

## Kiindulás a vázból

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Egy forráskód-másolatból a `nav` a `./venv/bin/python -m navigator` parancsnak felel meg. A létrehozott projekt:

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

## A `plugin.toml`

A Navigator a bővítmény importálása nélkül olvassa be, így egy letiltott vagy nem kompatibilis bővítmény sosem fut.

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

## A bővítményosztály

Az `entry` egy [`Plugin`](../../reference/navigator/plugin.md#plugin) alosztályt nevez meg. Mindhárom metódus elhagyható:

- A `register()` induláskor fut, minden képernyő előtt: hookokra iratkozzon fel, parancsokat és ablakfajtákat regisztráljon.
- A `start(app)` akkor fut, amikor az asztal már ki van rajzolva: menüpontokat és billentyűket adjon hozzá.
- A `stop(app)` kilépéskor fut.

Minden, amit a `self.host` (egy [`Host`](../../reference/navigator/lib/plugins/README.md#host)) révén végez, visszavonódik, amikor a bővítmény leáll vagy hibát okoz, így a `stop` metódusnak ritkán van dolga.

Egy bővítmény egy beállítással, egy menüpontra és billentyűre tett paranccsal, valamint egy törlést elutasító hookkal:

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

Megjegyzések:

- A `register_command` olyan parancshoz való, amelyet egyetlen widget sem kezel; a kezelő `async def handler(app, command)`. Adja meg a `refusal=lambda app, command: "..."` argumentumot, hogy a parancs indoklással szürkén jelenjen meg.
- A `register_keys` csak a szabad billentyűket tölti ki, és a felhasználó saját billentyű-hozzárendelései győznek. A `type(app)` osztályra kössön, ha a billentyűnek mindenhol működnie kell, vagy egy widgetosztályra (`Manager`, `FileEditor`), ha csak ott.
- Minden név, amely a bővítményé, `plugin_<id>` előtaggal kezdődik: a beállítási szakaszok, a táblák, a stíluslapok, az ablakfajták.
- Minden feliratra a `navkit.i18n.tr` függvényt használja, és a katalógusokat a `locales/` könyvtárban szállítsa.
- A hookokat, a hasznos adataikat és azt, hogy melyiket lehet megvétózni, a [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) sorolja fel.

A szabályok, amelyeket minden kezelő betart, a Navigator sajátjai: `async def` kezelők, nincs lemez- vagy hálózati hozzáférés az eseményhurkon (`asyncio.to_thread`), a párbeszédablakot a `spawn` indítja, nem várnak rá.

## Jelölés

Egy bővítmény tartalmazhat `.nml` komponenseket (a váz `hello_dialog/` könyvtára). A Navigator a bővítmény betöltésekor sosem fordítja le a jelölést, ezért a generált felek a bővítménnyel együtt kerülnek szállításra:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Betöltés

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

További helyek, ahol a Navigator keres: a `navigator.ini` melletti `plugins/` (bővítménycsomagonként egy könyvtár), a `nav plugin install` által a `~/.local/share/navigator/plugins/` könyvtárba tett bővítmények, valamint a `navigator.plugins` belépési ponttal rendelkező telepített csomagok. Az a bővítmény, amelyet nem sikerül importálni, vagy kivételt dob, kimarad, a hiba az `errors.log` fájlba és egy értesítésbe kerül; a Navigatort sosem állítja le.

## A `nav plugin check`

Futtassa minden kiadás előtt; a CI-nek is ezt kellene tennie.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Minden probléma egy sor: *error* az, ami megakadályozza a bővítmény betöltését vagy listázását, *warning* minden más; a kilépési állapot hiba esetén 1.

## A tesztelése

A [`navigator.testing`](../../reference/navigator/testing.md) nem igényel pytestet. A [`Sandbox`](../../reference/navigator/testing.md#sandbox) minden XDG-könyvtárat, a beállításokat, az adatbázist és a hookokat eldobható állapotba helyezi, a [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) pedig egy hamis terminálon futó Navigatort épít fel, amelybe a valódi betöltő tölti be a bővítményt. A `run_app` elindítja a bővítményt, és a végén leállítja.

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

Ugyanez a példabővítményen futtatva: az F8 egy védett fájlon elutasításra kerül, és a fájl megmarad.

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

A [Tesztelés](16-testing.md) a `run_app`, az `Until` és a többi várakozás leírását tartalmazza.

## Közzététel

Építse meg a wheelt (`python -m build`), tegye közzé a PyPI-on vagy egy GitHub-kiadásban, és nyisson egy pull requestet, amely hozzáadja a `plugin-index/entries/<id>.toml` fájlt; ezután a `nav plugin install <id>` megtalálja. A lépések a [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) fájlban vannak.
