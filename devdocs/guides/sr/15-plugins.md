<!-- source: e62469c39342 -->
# Писање прикључка

Прикључак је Python пакет са датотеком `plugin.toml`, који се учитава када се Navigator покрене. Ова страница га гради од нуле до тестиране наредбе; [PLUGINS.md](../../../PLUGINS.md) је потпуни приручник о свему што прикључак може да региструје, а [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) и [`plugins/git`](../../../plugins/git/README.md) су прикључци који раде.

## Почните од костура

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Из клонираног спремишта, `nav` је `./venv/bin/python -m navigator`. Пројекат који пише:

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

Navigator га чита без увоза прикључка, па се онемогућен или некомпатибилан прикључак никада не извршава.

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

## Класа прикључка

`entry` именује поткласу класе [`Plugin`](../../reference/navigator/plugin.md#plugin). Све три методе су необавезне:

- `register()` се извршава при покретању, пре било ког екрана: претплатите се на куке, региструјте наредбе и врсте прозора.
- `start(app)` се извршава када је радна површ исцртана: додајте ставке менија и тастере.
- `stop(app)` се извршава на изласку.

Све што се уради преко `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)) поништава се када се прикључак заустави или откаже, па `stop` ретко има посла.

Прикључак са подешавањем, наредбом на ставци менија и тастеру, и куком која одбија брисање:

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

Напомене:

- `register_command` служи за наредбу коју ниједан виџет не обрађује; руковалац (handler) је `async def handler(app, command)`. Проследите `refusal=lambda app, command: "..."` да бисте је засивели уз разлог.
- `register_keys` попуњава само слободне тастере, а корисникове сопствене пречице имају предност. Вежите на `type(app)` за тастер који ради свуда, или на класу виџета (`Manager`, `FileEditor`) за тастер који ради тамо.
- Свако име које прикључак поседује почиње са `plugin_<id>`: одељци подешавања, табеле, табеле стилова, врсте прозора.
- Користите `navkit.i18n.tr` за сваки натпис и испоручите каталоге у `locales/`.
- Куке, њихови подаци и које од њих могу да се ставе на вето наведени су у [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Правила која сваки руковалац поштује иста су као у самом програму Navigator: руковаоци `async def`, без диска или мреже у петљи (`asyncio.to_thread`), дијалог покренут помоћу `spawn` уместо да се на њега чека (await).

## Означавање

Прикључак може да садржи `.nml` компоненте (`hello_dialog/` у костуру). Navigator никада не преводи означавање када учитава прикључак, па се генерисане половине испоручују уз њега:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Учитавање

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Друга места на којима Navigator тражи: `plugins/` поред `navigator.ini` (по једна фасцикла за сваки пакет прикључка), прикључци које је `nav plugin install` ставио у `~/.local/share/navigator/plugins/`, и инсталирани пакети са улазном тачком `navigator.plugins`. Прикључак који не успе да се увезе или баци изузетак изоставља се, уз грешку у `errors.log` и обавештење (toast); он никада не зауставља Navigator.

## `nav plugin check`

Покрените га пре сваког издања; CI би требало такође.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Сваки проблем је један ред: *error* за оно што спречава учитавање прикључка или његово навођење у индексу, *warning* за остало; излазни статус је 1 када постоји грешка.

## Тестирање

[`navigator.testing`](../../reference/navigator/testing.md) не захтева pytest. [`Sandbox`](../../reference/navigator/testing.md#sandbox) ставља сваку XDG фасциклу, подешавања, базу података и куке у привремено стање, а [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) прави Navigator на лажном терминалу, са прикључком који је учитао прави учитавач. `run_app` покреће прикључак и на крају га зауставља.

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

Исто, покренуто над примером прикључка: F8 на заштићеној датотеци се одбија и датотека остаје.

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

[Тестирање](16-testing.md) описује `run_app`, `Until` и друга чекања.

## Објављивање

Направите wheel (`python -m build`), објавите га на PyPI или у GitHub издању и отворите pull request који додаје `plugin-index/entries/<id>.toml`; тада га `nav plugin install <id>` налази. Кораци су у [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
