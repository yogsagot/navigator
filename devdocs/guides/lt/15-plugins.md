<!-- source: e62469c39342 -->
# Papildinio rašymas

Papildinys yra Python paketas su `plugin.toml`, įkeliamas paleidžiant Navigator. Šiame puslapyje papildinys sukuriamas
nuo nulio iki ištestuotos komandos; [PLUGINS.md](../../../PLUGINS.md) yra išsamus žinynas apie viską, ką papildinys
gali užregistruoti, o [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) ir
[`plugins/git`](../../../plugins/git/README.md) yra veikiantys papildiniai.

## Pradėkite nuo griaučių

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Iš saugyklos kopijos `nav` yra `./venv/bin/python -m navigator`. Projektas, kurį ji sukuria:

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

Navigator jį perskaito neimportuodamas papildinio, todėl išjungtas ar nesuderinamas papildinys niekada nevykdomas.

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

## Papildinio klasė

`entry` nurodo [`Plugin`](../../reference/navigator/plugin.md#plugin) poklasį. Visi trys metodai neprivalomi:

- `register()` vykdomas paleidžiant, prieš bet kokį ekraną: prenumeruokite kabliukus, registruokite komandas ir langų
  rūšis.
- `start(app)` vykdomas, kai darbalaukis jau nupieštas: pridėkite meniu punktus ir klavišus.
- `stop(app)` vykdomas išeinant.

Viskas, kas padaryta per `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)), atšaukiama, kai
papildinys sustoja ar sugenda, todėl `stop` retai turi ką veikti.

Papildinys su nustatymu, komanda meniu punkte ir klavišu bei kabliuku, kuris atmeta šalinimą:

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

Pastabos:

- `register_command` skirtas komandai, kurios neapdoroja joks valdiklis; apdorojimo funkcija yra
  `async def handler(app, command)`. Perduokite `refusal=lambda app, command: "..."`, kad ji būtų rodoma pilkai su
  priežastimi.
- `register_keys` užpildo tik laisvus klavišus, o naudotojo paties priskyrimai laimi. Klavišui, veikiančiam visur,
  susiekite su `type(app)`, o klavišui, veikiančiam tik ten, -- su valdiklio klase (`Manager`, `FileEditor`).
- Kiekvienas papildiniui priklausantis pavadinimas prasideda `plugin_<id>`: nustatymų skyriai, lentelės, stilių lapai,
  langų rūšys.
- Kiekvienam užrašui naudokite `navkit.i18n.tr` ir pateikite katalogus kataloge `locales/`.
- Kabliukai, jų duomenys ir kuriuos iš jų galima vetuoti, išvardyti [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Taisyklės, kurių laikosi kiekviena apdorojimo funkcija, yra pačios Navigator: `async def` apdorojimo funkcijos, jokio
disko ar tinklo įvykių cikle (`asyncio.to_thread`), dialogo langas paleidžiamas su `spawn`, o ne laukiamas.

## Žymėjimas

Papildinyje gali būti `.nml` komponentų (griaučių `hello_dialog/`). Įkeldamas papildinį Navigator niekada nekompiliuoja
žymėjimo, todėl sugeneruotos pusės pateikiamos kartu:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Papildinio įkėlimas

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Kitos vietos, kur Navigator ieško: `plugins/` šalia `navigator.ini` (po katalogą kiekvienam papildinio paketui),
papildiniai, kuriuos `nav plugin install` įdėjo į `~/.local/share/navigator/plugins/`, ir įdiegti paketai su
`navigator.plugins` įėjimo tašku. Papildinys, kurio nepavyksta importuoti arba kuris iškelia išimtį, praleidžiamas, o
klaida įrašoma į `errors.log` ir parodomas pranešimas; Navigator jis niekada nesustabdo.

## `nav plugin check`

Paleiskite ją prieš kiekvieną leidimą; CI turėtų taip pat.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Kiekviena problema yra eilutė: *error* tam, kas trukdo papildiniui įsikelti ar patekti į sąrašą, *warning* visa kita;
išėjimo būsena yra 1, jei yra klaida.

## Papildinio testavimas

[`navigator.testing`](../../reference/navigator/testing.md) nereikia pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) kiekvieną XDG katalogą, nustatymus, duomenų bazę ir kabliukus
paverčia vienkartine būsena, o [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) sukuria Navigator ant
netikro terminalo su papildiniu, įkeltu tikru įkėlikliu. `run_app` papildinį paleidžia ir pabaigoje sustabdo.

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

Tas pats su pavyzdiniu papildiniu: F8 ant apsaugoto failo atmetamas, ir failas lieka.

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

[Testavimas](16-testing.md) aprašo `run_app`, `Until` ir kitus laukimo būdus.

## Publikavimas

Sukurkite wheel paketą (`python -m build`), paskelbkite jį PyPI ar GitHub leidime ir atverkite pull request, kuris
prideda `plugin-index/entries/<id>.toml`; tada `nav plugin install <id>` jį randa. Žingsniai aprašyti
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
