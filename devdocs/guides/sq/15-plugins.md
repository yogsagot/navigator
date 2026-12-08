<!-- source: e62469c39342 -->
# Shkrimi i një shtojce

Një shtojcë është një paketë Python me një `plugin.toml`, që ngarkohet kur niset Navigator. Kjo faqe ndërton një të tillë nga asgjëja deri te një komandë e testuar; [PLUGINS.md](../../../PLUGINS.md) është referenca e plotë e asaj që mund të regjistrojë një shtojcë, ndërsa [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) dhe [`plugins/git`](../../../plugins/git/README.md) janë shtojca që funksionojnë.

## Nisni nga skeleti

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Nga një kopje e depos, `nav` është `./venv/bin/python -m navigator`. Projekti që shkruan:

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

Navigator e lexon pa e importuar shtojcën, kështu që një shtojcë e çaktivizuar ose e papërputhshme nuk ekzekutohet kurrë.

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

## Klasa e shtojcës

`entry` emërton një nënklasë të [`Plugin`](../../reference/navigator/plugin.md#plugin). Të tria metodat janë opsionale:

- `register()` ekzekutohet në nisje, para çdo ekrani: abonohuni te hook-ët, regjistroni komandat dhe llojet e dritareve.
- `start(app)` ekzekutohet sapo të jetë vizatuar desktopi: shtoni zëra menyje dhe taste.
- `stop(app)` ekzekutohet në dalje.

Gjithçka e bërë përmes `self.host` (një [`Host`](../../reference/navigator/lib/plugins/README.md#host)) zhbëhet kur shtojca ndalet ose dështon, kështu që `stop` rrallë ka punë për të bërë.

Një shtojcë me një cilësim, një komandë në një zë menyje dhe një tast, dhe një hook që refuzon një fshirje:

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

Shënime:

- `register_command` është për një komandë që nuk e trajton asnjë widget; trajtuesi është `async def handler(app, command)`. Jepni `refusal=lambda app, command: "..."` për ta bërë gri me një arsye.
- `register_keys` plotëson vetëm tastet e lira, dhe tastet e shkurtra të vetë përdoruesit fitojnë. Lidheni te `type(app)` për një tast që punon kudo, ose te një klasë widget-i (`Manager`, `FileEditor`) për një që punon atje.
- Çdo emër që zotëron shtojca fillon me `plugin_<id>`: seksionet e cilësimeve, tabelat, fletët e stilit, llojet e dritareve.
- Përdorni `navkit.i18n.tr` për çdo titull dhe shpërndani katalogë në `locales/`.
- Hook-ët, ngarkesat e tyre dhe cilët prej tyre mund të vetohen janë renditur në [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Rregullat që ndjek çdo trajtues janë ato të vetë Navigator-it: trajtues `async def`, asnjë qasje në disk apo rrjet në cikël (`asyncio.to_thread`), një kuti dialogu e nisur me `spawn` dhe jo e pritur.

## Shënjimi

Një shtojcë mund të përmbajë komponentë `.nml` (`hello_dialog/` e skeletit). Navigator nuk e kompilon kurrë shënjimin kur ngarkon një shtojcë, kështu që gjysmat e gjeneruara shpërndahen bashkë me të:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Ngarkimi i saj

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Vende të tjera ku kërkon Navigator: `plugins/` pranë `navigator.ini` (një dosje për çdo paketë shtojce), shtojcat që `nav plugin install` vendosi në `~/.local/share/navigator/plugins/` dhe paketat e instaluara me një pikë hyrjeje `navigator.plugins`. Një shtojcë që nuk importohet ose që ngre një përjashtim lihet jashtë, me gabimin në `errors.log` dhe një njoftim (toast); ajo nuk e ndal kurrë Navigator-in.

## `nav plugin check`

Ekzekutojeni para çdo publikimi; po kështu duhet ta bëjë edhe CI.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Çdo problem është një rresht, *error* për atë që e pengon shtojcën të ngarkohet ose të renditet, *warning* për të tjerat; kodi i daljes është 1 kur ka një gabim.

## Testimi i saj

[`navigator.testing`](../../reference/navigator/testing.md) nuk ka nevojë për pytest. [`Sandbox`](../../reference/navigator/testing.md#sandbox) i vendos të gjitha dosjet XDG, cilësimet, bazën e të dhënave dhe hook-ët në një gjendje të përkohshme, dhe [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) ndërton një Navigator mbi një terminal të rremë me shtojcën të ngarkuar nga ngarkuesi i vërtetë. `run_app` e nis shtojcën dhe e ndal në fund.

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

E njëjta gjë, e ekzekutuar mbi shtojcën shembull: F8 mbi një skedar të mbrojtur refuzohet, dhe skedari mbetet.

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

[Testimi](16-testing.md) trajton `run_app`, `Until` dhe pritjet e tjera.

## Publikimi

Ndërtoni wheel-in (`python -m build`), publikojeni në PyPI ose në një publikim (release) në GitHub dhe hapni një pull request që shton `plugin-index/entries/<id>.toml`; pastaj `nav plugin install <id>` e gjen. Hapat janë te [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
