<!-- source: e62469c39342 -->
# Spraudņa raksteišona

Spraudņs ir Python pakotne ar `plugin.toml`, kuru īluodej, kod Navigator suocās. Itei lopa izveidoj spraudni nu
nikuo leidz notestātai komandai; [PLUGINS.md](../../../PLUGINS.md) ir pylna rūkysgruomota par vysu, kū spraudņs var
registrēt, a [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) i
[`plugins/git`](../../../plugins/git/README.md) ir struoduojūši spraudni.

## Suoc nu sagataves

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Repozitorija kopejā `nav` ir `./venv/bin/python -m navigator`. Projekts, kuru jis īroksta:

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

Navigator jū nūlosa, naimportejūt spraudņa, tuopec atslēgts voi nasadereigs spraudņs nikod nateik palaists.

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

`entry` nūsauc [`Plugin`](../../reference/navigator/plugin.md#plugin) apakšklasi. Vysys treis metodis nav
obligatys:

- `register()` izpyldās suokumā, pyrma jebkura ekrana: abonej uoķus (hook), registrej komandys i lūgu veidus.
- `start(app)` izpyldās, kod dorbavērsma ir nūzeimāta: pīlic izvieļnis īrokstus i tausteņus.
- `stop(app)` izpyldās, programai beidzūt dorbu.

Vyss, kas izdareits cauri `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)), teik atsaukts,
kod spraudņs apsastuoj voi nūīt klaidā, tuopec `stop` reši ir kas dareits.

Spraudņs ar īstatejumu, komandu izvieļnis īrokstā i iz tausteņa, i uoķi, kas atsoka dziešonu:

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

Pīzeimis:

- `register_command` ir komandai, kuru naapstruodoj nivīns lūgreiks (widget); apstruoduotuojs ir
  `async def handler(app, command)`. Nūdūd `refusal=lambda app, command: "..."`, kab jū palākuotu ar īmeslu.
- `register_keys` aizpylda viņ breivūs tausteņus, i lītuotuoja pošys pīsaistis ir nūteicūšys. Pīsaisti iz
  `type(app)` tausteņam, kas struodoj vysur, voi iz lūgreika klasis (`Manager`, `FileEditor`) tausteņam, kas struodoj
  tī.
- Kotrs nūsaukums, kas pīdar spraudņam, suocās ar `plugin_<id>`: īstatejumu sadaļys, tabulys, stilu lopys, lūgu
  veidi.
- Lītoj `navkit.i18n.tr` kotram parakstam i pīgaduoj katalogus direktorejā `locales/`.
- Uoķi, jūs dati i tys, kurus nu jim var vetuot, ir uzskaiteiti
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Nūteikumi, kurus īvāroj kotrs apstruoduotuojs, ir paša Navigator nūteikumi: `async def` apstruoduotuoji, nikaida
diska voi teikla dorba ciklā (`asyncio.to_thread`), dialogs teik palaists ar `spawn`, na gaideits.

## Īzeimēšona

Spraudnī var byut `.nml` komponenti (sagataves `hello_dialog/`). Navigator nikod nakompilej īzeimēšonys, īluodejūt
spraudni, tuopec ģenerātuos pusis teik pīgaduotys kūpā ar jū:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Īluode

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Cytys vītys, kur Navigator meklej: `plugins/` blokus `navigator.ini` (direktoreja kotrai spraudņa pakotnei),
spraudni, kurus `nav plugin install` īlics `~/.local/share/navigator/plugins/`, i instalātys pakotnis ar
`navigator.plugins` īejis punktu. Spraudņs, kuru naizadūd importēt voi kas izraisa izjāmumu, teik izlaists, klaida
teik īraksteita `errors.log` i parūdeita iznyrstūšā ziņuojumā; jis nikod naaptur Navigator.

## `nav plugin check`

Palaid jū pyrma kotra laidīņa; tai pat juodora CI.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Kotra problema ir vīna rinda: *error* tam, kas naļaun spraudņam īsaluodēt voi tikt īkļautam sarokstā, *warning*
vysam cytam; klaidys gadīņā izejis statuss ir 1.

## Testēšona

[`navigator.testing`](../../reference/navigator/testing.md) naprosa pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) puorceļ kotru XDG direktoreju, īstatejumus, datubazi i
uoķus vīnreizejis lītuošonys stuovūklī, a [`plugin_app()`](../../reference/navigator/testing.md#plugin_app)
izveidoj Navigator iz vylteiga termināļa ar spraudni, kuru īluodējs eistais īluodātuojs. `run_app` palaiž spraudni
i golā jū aptur.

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

Tys pats ar pīmāra spraudni: F8 iz aizsorguota faila teik atsaceits, i fails palīk.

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

Nūdaļa [Testēšona](16-testing.md) apskota `run_app`, `Until` i cytus gaidiešonys veidus.

## Publicēšona

Izveidoj wheel pakotni (`python -m build`), publicej jū PyPI voi GitHub laidīnī i attaisi pull request, kas pīlīk
`plugin-index/entries/<id>.toml`; tod `nav plugin install <id>` jū atrass. Sūli aprakstāti
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
