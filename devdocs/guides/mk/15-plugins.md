<!-- source: e62469c39342 -->
# Пишување приклучок

Приклучокот е пакет на Python со `plugin.toml`, вчитан кога Navigator се стартува. Оваа страница гради еден од ништо
до тестирана команда; [PLUGINS.md](../../../PLUGINS.md) е целосната референца за сè што приклучокот може да
регистрира, а [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) и
[`plugins/git`](../../../plugins/git/README.md) се приклучоци што работат.

## Почнете од скелетот

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Од клонирано складиште, `nav` е `./venv/bin/python -m navigator`. Проектот што го пишува:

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

Navigator го чита без да го увезе приклучокот, па оневозможен или некомпатибилен приклучок никогаш не се извршува.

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

## Класата на приклучокот

`entry` именува подкласа на [`Plugin`](../../reference/navigator/plugin.md#plugin). Сите три методи се незадолжителни:

- `register()` се извршува при стартувањето, пред кој било екран: претплатете се на куки, регистрирајте команди и
  видови прозорци.
- `start(app)` се извршува штом е исцртана работната површина: додајте ставки во менито и тастери.
- `stop(app)` се извршува на излегување.

Сè што е направено преку `self.host` (еден [`Host`](../../reference/navigator/lib/plugins/README.md#host)) се
поништува кога приклучокот запира или паѓа, па `stop` ретко има работа.

Приклучок со поставка, команда на ставка од менито и тастер, и кука што одбива бришење:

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

Белешки:

- `register_command` е за команда што ниеден виџет не ја ракува; ракувачот е `async def handler(app, command)`.
  Предајте `refusal=lambda app, command: "..."` за да ја направите сивкава, со причина.
- `register_keys` ги пополнува само слободните тастери, а сопствените кратенки на корисникот имаат предност. Врзете
  на `type(app)` за тастер што работи насекаде, или на класа на виџет (`Manager`, `FileEditor`) за тастер што работи
  таму.
- Секое име што го поседува приклучокот почнува со `plugin_<id>`: делови од поставките, табели, листови со стилови,
  видови прозорци.
- Користете `navkit.i18n.tr` за секој натпис и испорачувајте каталози во `locales/`.
- Куките, нивните податоци и кои од нив можат да се стават под вето се наведени во
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Правилата што ги почитува секој ракувач се правилата на самиот Navigator: ракувачи `async def`, без диск или мрежа
на циклусот (`asyncio.to_thread`), дијалог стартуван со `spawn` наместо да се чека.

## Јазикот за означување

Приклучокот може да содржи компоненти `.nml` (`hello_dialog/` во скелетот). Navigator никогаш не го компајлира
означувањето кога вчитува приклучок, па генерираните половини се испорачуваат со него:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Вчитување

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Други места каде што Navigator бара: `plugins/` до `navigator.ini` (по една папка за секој пакет на приклучок),
приклучоците што `nav plugin install` ги става во `~/.local/share/navigator/plugins/`, и инсталираните пакети со
влезна точка `navigator.plugins`. Приклучок што не успева да се увезе или фрла исклучок е изоставен, со грешката во
`errors.log` и известување; тој никогаш не го запира Navigator.

## `nav plugin check`

Извршувајте ја пред секое издание; така треба и CI.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Секој проблем е еден ред, *error* за она што го спречува вчитувањето или наведувањето на приклучокот, *warning* за
останатото; излезниот статус е 1 при грешка.

## Тестирање

[`navigator.testing`](../../reference/navigator/testing.md) не бара pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) ги става сите XDG-папки, поставките, базата на податоци и
куките во состојба за фрлање, а [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) гради Navigator на
лажен терминал со приклучокот вчитан од вистинскиот вчитувач. `run_app` го стартува приклучокот и го запира на крајот.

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

Истото, извршено врз примерниот приклучок: F8 на заштитена датотека е одбиено, а датотеката останува.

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

[Тестирање](16-testing.md) ги опфаќа `run_app`, `Until` и другите чекања.

## Објавување

Изградете го wheel-от (`python -m build`), објавете го на PyPI или во издание на GitHub и отворете pull request што
додава `plugin-index/entries/<id>.toml`; потоа `nav plugin install <id>` го наоѓа. Чекорите се во
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
