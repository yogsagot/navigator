<!-- source: e62469c39342 -->
# Spraudņa rakstīšana

Spraudnis ir Python pakotne ar `plugin.toml`, ko ielādē, kad Navigator startē. Šī lapa izveido spraudni no nekā līdz
notestētai komandai; [PLUGINS.md](../../../PLUGINS.md) ir pilna rokasgrāmata par visu, ko spraudnis var reģistrēt, bet
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) un
[`plugins/git`](../../../plugins/git/README.md) ir strādājoši spraudņi.

## Sākums no sagataves

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Repozitorija kopijā `nav` ir `./venv/bin/python -m navigator`. Projekts, ko tas uzraksta:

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

Navigator to nolasa, neimportējot spraudni, tāpēc atspējots vai nesaderīgs spraudnis nekad netiek palaists.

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

## Spraudņa klase

`entry` nosauc [`Plugin`](../../reference/navigator/plugin.md#plugin) apakšklasi. Visas trīs metodes nav obligātas:

- `register()` izpildās startējot, pirms jebkura ekrāna: abonējiet āķus, reģistrējiet komandas un logu veidus.
- `start(app)` izpildās, kad darbvirsma ir uzzīmēta: pievienojiet izvēlnes vienumus un taustiņus.
- `stop(app)` izpildās, programmai beidzot darbu.

Viss, kas izdarīts caur `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)), tiek atsaukts,
kad spraudnis apstājas vai kļūdās, tāpēc `stop` reti ir kas darāms.

Spraudnis ar iestatījumu, komandu izvēlnes vienumā un uz taustiņa, un āķi, kas atsaka dzēšanu:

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

Piezīmes:

- `register_command` ir komandai, ko neapstrādā neviens logrīks; apstrādātājs ir `async def handler(app, command)`.
  Nododiet `refusal=lambda app, command: "..."`, lai to pelēkotu ar iemeslu.
- `register_keys` aizpilda tikai brīvos taustiņus, un lietotāja paša piesaistes ir noteicošās. Piesaistiet uz
  `type(app)` taustiņam, kas darbojas visur, vai uz logrīka klases (`Manager`, `FileEditor`) taustiņam, kas darbojas
  tur.
- Katrs nosaukums, kas pieder spraudnim, sākas ar `plugin_<id>`: iestatījumu sadaļas, tabulas, stila lapas, logu
  veidi.
- Izmantojiet `navkit.i18n.tr` katram parakstam un piegādājiet katalogus direktorijā `locales/`.
- Āķi, to dati un tas, kurus no tiem var vetot, ir uzskaitīti
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Noteikumi, kurus ievēro katrs apstrādātājs, ir paša Navigator noteikumi: `async def` apstrādātāji, nekāda diska vai
tīkla darba ciklā (`asyncio.to_thread`), dialogs tiek palaists ar `spawn`, nevis gaidīts.

## Iezīmēšana

Spraudnī var būt `.nml` komponenti (sagataves `hello_dialog/`). Navigator nekad nekompilē iezīmēšanu, ielādējot
spraudni, tāpēc ģenerētās puses tiek piegādātas kopā ar to:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Ielāde

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Citas vietas, kur Navigator meklē: `plugins/` blakus `navigator.ini` (direktorija katrai spraudņa pakotnei), spraudņi,
ko `nav plugin install` ievietojis `~/.local/share/navigator/plugins/`, un instalētas pakotnes ar `navigator.plugins`
ieejas punktu. Spraudnis, ko neizdodas importēt vai kas izraisa izņēmumu, tiek izlaists, kļūda tiek ierakstīta
`errors.log` un parādīta uznirstošā paziņojumā; tas nekad neaptur Navigator.

## `nav plugin check`

Palaidiet to pirms katra laidiena; tāpat jādara CI.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Katra problēma ir viena rinda: *error* tam, kas neļauj spraudnim ielādēties vai tikt iekļautam sarakstā, *warning*
visam pārējam; kļūdas gadījumā izejas statuss ir 1.

## Testēšana

[`navigator.testing`](../../reference/navigator/testing.md) neprasa pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) pārceļ katru XDG direktoriju, iestatījumus, datubāzi un āķus
vienreizējas lietošanas stāvoklī, bet [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) izveido
Navigator uz viltota termināļa ar spraudni, ko ielādējis īstais ielādētājs. `run_app` palaiž spraudni un beigās to
aptur.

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

Tas pats ar piemēra spraudni: F8 uz aizsargāta faila tiek atteikts, un fails paliek.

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

Nodaļa [Testēšana](16-testing.md) aptver `run_app`, `Until` un citus gaidīšanas veidus.

## Publicēšana

Izveidojiet wheel pakotni (`python -m build`), publicējiet to PyPI vai GitHub laidienā un atveriet pull request, kas
pievieno `plugin-index/entries/<id>.toml`; tad `nav plugin install <id>` to atradīs. Soļi aprakstīti
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
