<!-- source: e62469c39342 -->
# Písanie zásuvného modulu

Zásuvný modul je balík Pythonu so súborom `plugin.toml`, ktorý sa načíta pri štarte Navigatora. Táto stránka ho
postaví od nuly až po otestovaný príkaz; [PLUGINS.md](../../../PLUGINS.md) je úplný prehľad toho, čo môže zásuvný
modul registrovať, a
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) a
[`plugins/git`](../../../plugins/git/README.md) sú funkčné príklady.

## Začnite od kostry

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Z pracovnej kópie repozitára je `nav` príkaz `./venv/bin/python -m navigator`. Projekt, ktorý vytvorí:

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

Navigator ho číta bez importovania zásuvného modulu, takže vypnutý alebo nekompatibilný zásuvný modul sa nikdy
nespustí.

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

## Trieda zásuvného modulu

`entry` určuje podtriedu [`Plugin`](../../reference/navigator/plugin.md#plugin). Všetky tri metódy sú voliteľné:

- `register()` beží pri štarte, pred akoukoľvek obrazovkou: prihlásenie na hooky, registrácia príkazov a druhov okien.
- `start(app)` beží, keď je pracovná plocha vykreslená: pridanie položiek ponuky a klávesov.
- `stop(app)` beží pri ukončení.

Všetko, čo sa urobí cez `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)), sa vráti späť,
keď sa zásuvný modul zastaví alebo zlyhá, takže `stop` má prácu len zriedka.

Zásuvný modul s nastavením, príkazom na položke ponuky a klávese a hookom, ktorý odmietne mazanie:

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

- `register_command` je pre príkaz, ktorý neobsluhuje žiadny widget; obsluha je `async def handler(app, command)`.
  Odovzdajte `refusal=lambda app, command: "..."`, ak ho chcete zašedniť s uvedením dôvodu.
- `register_keys` obsadí len voľné klávesy a používateľove vlastné klávesové skratky majú prednosť. Naviažte na
  `type(app)` kláves, ktorý funguje všade, alebo na triedu widgetu (`Manager`, `FileEditor`) kláves, ktorý funguje
  tam.
- Každý názov, ktorý zásuvný modul vlastní, začína na `plugin_<id>`: sekcie nastavení, tabuľky, šablóny štýlov, druhy
  okien.
- Pre každý popis použite `navkit.i18n.tr` a katalógy dodajte v `locales/`.
- Hooky, ich údaje a ktoré z nich sa dajú vetovať, uvádza [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Pravidlá, ktoré dodržiava každá obsluha, sú tie isté ako v Navigatore: obsluhy `async def`, žiadny disk ani sieť
v slučke (`asyncio.to_thread`), dialógové okno spustené cez `spawn`, nie očakávané cez await.

## Značkovanie

Zásuvný modul môže obsahovať komponenty `.nml` (`hello_dialog/` v kostre). Navigator pri načítaní zásuvného modulu
nikdy neprekladá značkovanie, takže generované polovice sa dodávajú s ním:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Načítanie

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Ďalšie miesta, kde Navigator hľadá: `plugins/` vedľa `navigator.ini` (adresár pre každý balík zásuvného modulu),
zásuvné moduly, ktoré `nav plugin install` uložil do `~/.local/share/navigator/plugins/`, a nainštalované balíky
so vstupným bodom `navigator.plugins`. Zásuvný modul, ktorý sa nepodarí importovať alebo ktorý vyvolá výnimku, sa
vynechá, chyba sa zapíše do `errors.log` a zobrazí sa vyskakovacie oznámenie; Navigator nikdy nezastaví.

## `nav plugin check`

Spustite ho pred každým vydaním; CI by malo tiež.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Každý problém je jeden riadok: *error* pre to, čo bráni načítaniu zásuvného modulu alebo jeho uvedeniu v zozname,
*warning* pre ostatné; pri chybe je návratový kód 1.

## Testovanie

[`navigator.testing`](../../reference/navigator/testing.md) nepotrebuje pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) uvedie každý adresár XDG, nastavenia, databázu aj hooky do
dočasného stavu a [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) vytvorí Navigator na falošnom
termináli so zásuvným modulom načítaným skutočným zavádzačom. `run_app` zásuvný modul spustí a na konci ho zastaví.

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

To isté spustené na príklade zásuvného modulu: F8 na chránenom súbore sa odmietne a súbor zostane.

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

`run_app`, `Until` a ďalšie čakania opisuje [Testovanie](16-testing.md).

## Zverejnenie

Zostavte wheel (`python -m build`), zverejnite ho na PyPI alebo vo vydaní na GitHube a otvorte pull request, ktorý
pridá `plugin-index/entries/<id>.toml`; potom ho `nav plugin install <id>` nájde. Postup je v
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
