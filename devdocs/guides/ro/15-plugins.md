<!-- source: e62469c39342 -->
# Scrierea unui plugin

Un plugin este un pachet Python cu un `plugin.toml`, încărcat când pornește Navigator. Această pagină construiește unul
de la zero până la o comandă testată; [PLUGINS.md](../../../PLUGINS.md) este referința completă a tot ce poate
înregistra un plugin, iar [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py)
și [`plugins/git`](../../../plugins/git/README.md) sunt pluginuri funcționale.

## Pornind de la schelet

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Dintr-o copie de lucru a depozitului, `nav` este `./venv/bin/python -m navigator`. Proiectul pe care îl scrie:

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

Navigator îl citește fără să importe pluginul, astfel încât un plugin dezactivat sau incompatibil nu rulează niciodată.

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

## Clasa pluginului

`entry` numește o subclasă a lui [`Plugin`](../../reference/navigator/plugin.md#plugin). Toate cele trei metode sunt
opționale:

- `register()` rulează la pornire, înaintea oricărui ecran: abonați-vă la hook-uri, înregistrați comenzi și tipuri de
  ferestre.
- `start(app)` rulează după ce desktopul a fost desenat: adăugați elemente de meniu și taste.
- `stop(app)` rulează la ieșire.

Tot ce se face prin `self.host` (un [`Host`](../../reference/navigator/lib/plugins/README.md#host)) este anulat când
pluginul se oprește sau eșuează, așa că `stop` are rareori ceva de făcut.

Un plugin cu o setare, o comandă pe un element de meniu și o tastă, și un hook care refuză o ștergere:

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

Note:

- `register_command` este pentru o comandă pe care nu o tratează niciun widget; handlerul este
  `async def handler(app, command)`. Transmiteți `refusal=lambda app, command: "..."` pentru a o afișa în gri cu un
  motiv.
- `register_keys` ocupă doar tastele libere, iar atribuirile de taste ale utilizatorului au prioritate. Legați pe
  `type(app)` o tastă care funcționează peste tot, sau pe o clasă de widget (`Manager`, `FileEditor`) una care
  funcționează acolo.
- Fiecare nume deținut de plugin începe cu `plugin_<id>`: secțiuni de setări, tabele, foi de stil, tipuri de ferestre.
- Folosiți `navkit.i18n.tr` pentru fiecare etichetă și livrați cataloage în `locales/`.
- Hook-urile, conținutul lor și care dintre ele pot primi veto sunt enumerate în
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Regulile pe care le respectă fiecare handler sunt chiar ale lui Navigator: handlere `async def`, fără disc sau rețea pe
buclă (`asyncio.to_thread`), o casetă de dialog pornită cu `spawn` în loc să fie așteptată.

## Marcaj

Un plugin poate conține componente `.nml` (`hello_dialog/` din schelet). Navigator nu compilează niciodată marcajul
când încarcă un plugin, așa că jumătățile generate se livrează împreună cu el:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Încărcarea lui

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Alte locuri în care caută Navigator: `plugins/` de lângă `navigator.ini` (un director pentru fiecare pachet de
plugin), pluginurile pe care `nav plugin install` le-a pus în `~/.local/share/navigator/plugins/` și pachetele
instalate cu un punct de intrare `navigator.plugins`. Un plugin care nu se poate importa sau care ridică o excepție este
lăsat deoparte, cu eroarea în `errors.log` și o notificare; nu oprește niciodată Navigator.

## `nav plugin check`

Rulați-l înainte de fiecare versiune publicată; la fel ar trebui să facă și CI.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Fiecare problemă este o linie, *error* pentru ce împiedică încărcarea pluginului sau listarea lui, *warning* pentru
rest; codul de ieșire este 1 la o eroare.

## Testarea lui

[`navigator.testing`](../../reference/navigator/testing.md) nu are nevoie de pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) pune fiecare director XDG, setările, baza de date și hook-urile
într-o stare de unică folosință, iar [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) construiește un
Navigator pe un terminal fals, cu pluginul încărcat de încărcătorul real. `run_app` pornește pluginul și îl oprește la
sfârșit.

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

Același lucru, rulat pe pluginul de exemplu: F8 pe un fișier protejat este refuzat, iar fișierul rămâne.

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

[Testare](16-testing.md) tratează `run_app`, `Until` și celelalte așteptări.

## Publicare

Construiți wheel-ul (`python -m build`), publicați-l pe PyPI sau într-o versiune GitHub și deschideți un pull request
care adaugă `plugin-index/entries/<id>.toml`; apoi `nav plugin install <id>` îl găsește. Pașii sunt în
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
