<!-- source: e62469c39342 -->
# Писане на плъгин

Плъгинът е пакет на Python с файл `plugin.toml`, който се зарежда при стартирането на Navigator. Тази страница
изгражда плъгин от нищо до тествана команда; [PLUGINS.md](../../../PLUGINS.md) е пълният справочник за всичко, което
плъгинът може да регистрира, а
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) и
[`plugins/git`](../../../plugins/git/README.md) са работещи примери.

## Започнете от скелета

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

В изтеглено копие на хранилището `nav` е `./venv/bin/python -m navigator`. Проектът, който командата създава:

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

Navigator го чете, без да импортира плъгина, така че изключен или несъвместим плъгин никога не се изпълнява.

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

## Класът на плъгина

`entry` посочва подклас на [`Plugin`](../../reference/navigator/plugin.md#plugin). И трите метода не са задължителни:

- `register()` се изпълнява при стартиране, преди какъвто и да е екран: абонира се за куки, регистрира команди и
  видове прозорци.
- `start(app)` се изпълнява, след като работният плот е изрисуван: добавя елементи в менюто и клавиши.
- `stop(app)` се изпълнява при излизане.

Всичко, направено чрез `self.host` (обект [`Host`](../../reference/navigator/lib/plugins/README.md#host)), се
отменя, когато плъгинът спре или се провали, така че `stop` рядко има какво да прави.

Плъгин с настройка, команда в елемент на менюто и на клавиш, и кука, която отказва изтриване:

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

Бележки:

- `register_command` е за команда, която никой уиджет не обработва; обработчикът е `async def handler(app, command)`.
  Подайте `refusal=lambda app, command: "..."`, за да я посивите с обяснение.
- `register_keys` заема само свободни клавиши, а собствените клавишни комбинации на потребителя имат предимство.
  Обвържете с `type(app)` за клавиш, който работи навсякъде, или с клас на уиджет (`Manager`, `FileEditor`) за
  клавиш, който работи там.
- Всяко име, което плъгинът притежава, започва с `plugin_<id>`: раздели с настройки, таблици, стилови листове, видове
  прозорци.
- Използвайте `navkit.i18n.tr` за всеки надпис и доставяйте каталози в `locales/`.
- Куките, данните им и кои от тях могат да бъдат отказани (вето) са изброени в
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Правилата, които спазва всеки обработчик, са тези на самия Navigator: обработчици `async def`, без достъп до диск или
мрежа в цикъла (`asyncio.to_thread`), диалогов прозорец, стартиран със `spawn`, а не изчакван.

## Маркиране

Плъгинът може да съдържа компоненти `.nml` (`hello_dialog/` в скелета). Navigator никога не компилира маркиране при
зареждане на плъгин, затова генерираните половини се доставят с него:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Зареждане

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Други места, където Navigator търси: `plugins/` до `navigator.ini` (по една папка за всеки пакет с плъгин),
плъгините, които `nav plugin install` е поставил в `~/.local/share/navigator/plugins/`, и инсталираните пакети с
входна точка `navigator.plugins`. Плъгин, който не успее да се импортира или хвърли изключение, се пропуска, като
грешката се записва в `errors.log` и се показва известие; той никога не спира Navigator.

## `nav plugin check`

Изпълнявайте я преди всяко издание; CI също трябва да го прави.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Всеки проблем е един ред: *error* за това, което пречи на плъгина да се зареди или да бъде включен в индекса,
*warning* за останалото; кодът на изход е 1 при грешка.

## Тестване

[`navigator.testing`](../../reference/navigator/testing.md) не изисква pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) поставя всички XDG папки, настройките, базата данни и куките
във временно състояние, а [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) създава Navigator върху
фалшив терминал със заредения от истинския зареждач плъгин. `run_app` стартира плъгина и го спира накрая.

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

Същото, изпълнено с примерния плъгин: F8 върху защитен файл е отказано и файлът остава.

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

[Тестване](16-testing.md) описва `run_app`, `Until` и останалите изчаквания.

## Публикуване

Изградете wheel (`python -m build`), публикувайте го в PyPI или в издание в GitHub и отворете pull request, който
добавя `plugin-index/entries/<id>.toml`; тогава `nav plugin install <id>` ще го намери. Стъпките са описани в
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
