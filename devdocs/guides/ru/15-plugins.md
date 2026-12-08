<!-- source: e62469c39342 -->
# Написание плагина

Плагин — это пакет Python с файлом `plugin.toml`, загружаемый при запуске Navigator. На этой странице плагин строится
с нуля до проверенной тестом команды; [PLUGINS.md](../../../PLUGINS.md) — полный справочник того, что плагин может
зарегистрировать, а
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) и
[`plugins/git`](../../../plugins/git/README.md) — работающие плагины.

## Начните с заготовки

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

В рабочей копии репозитория `nav` — это `./venv/bin/python -m navigator`. Проект, который создаётся:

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

Navigator читает его, не импортируя плагин, поэтому отключённый или несовместимый плагин никогда не выполняется.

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

## Класс плагина

`entry` указывает подкласс [`Plugin`](../../reference/navigator/plugin.md#plugin). Все три метода необязательны:

- `register()` выполняется при запуске, до появления какого-либо экрана: подпишитесь на хуки, зарегистрируйте команды
  и виды окон.
- `start(app)` выполняется, когда рабочий стол уже нарисован: добавьте пункты меню и клавиши.
- `stop(app)` выполняется при завершении.

Всё, что сделано через `self.host` (это [`Host`](../../reference/navigator/lib/plugins/README.md#host)), отменяется,
когда плагин останавливается или даёт сбой, поэтому у `stop` редко бывает работа.

Плагин с параметром, командой в пункте меню и на клавише и хуком, который отказывает в удалении:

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

Примечания:

- `register_command` предназначен для команды, которую не обрабатывает ни один виджет; обработчик —
  `async def handler(app, command)`. Передайте `refusal=lambda app, command: "..."`, чтобы показать её серой с
  указанием причины.
- `register_keys` занимает только свободные клавиши, а собственные назначения пользователя имеют приоритет. Назначайте
  на `type(app)` клавишу, которая работает везде, или на класс виджета (`Manager`, `FileEditor`) — клавишу, которая
  работает в нём.
- Каждое имя, которым владеет плагин, начинается с `plugin_<id>`: разделы параметров, таблицы, таблицы стилей, виды
  окон.
- Используйте `navkit.i18n.tr` для каждой надписи и поставляйте каталоги в `locales/`.
- Хуки, их данные и то, на какие из них можно наложить вето, перечислены в
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Правила, которые соблюдает каждый обработчик, — те же, что у самого Navigator: обработчики `async def`, никакого диска
или сети в цикле (`asyncio.to_thread`), диалог запускается через `spawn`, а не ожидается.

## Разметка

Плагин может содержать компоненты `.nml` (`hello_dialog/` в заготовке). Navigator никогда не компилирует разметку при
загрузке плагина, поэтому сгенерированные половины поставляются вместе с ним:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Загрузка

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Другие места, где ищет Navigator: `plugins/` рядом с `navigator.ini` (по каталогу на каждый пакет плагина), плагины,
которые `nav plugin install` поместил в `~/.local/share/navigator/plugins/`, и установленные пакеты с точкой входа
`navigator.plugins`. Плагин, который не удаётся импортировать или который выбрасывает исключение, пропускается, ошибка
записывается в `errors.log` и показывается во всплывающем уведомлении; Navigator он никогда не останавливает.

## `nav plugin check`

Запускайте её перед каждым выпуском; CI тоже должна.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Каждая проблема — это строка: *error* (ошибка) для того, что мешает плагину загрузиться или попасть в список,
*warning* (предупреждение) для остального; при ошибке код завершения — 1.

## Тестирование

[`navigator.testing`](../../reference/navigator/testing.md) не требует pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) переводит все каталоги XDG, параметры, базу данных и хуки во
временное состояние, а [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) создаёт Navigator на поддельном
терминале с плагином, загруженным настоящим загрузчиком. `run_app` запускает плагин и в конце останавливает его.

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

То же самое на примере плагина: F8 на защищённом файле получает отказ, и файл остаётся.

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

[Тестирование](16-testing.md) описывает `run_app`, `Until` и другие ожидания.

## Публикация

Соберите wheel (`python -m build`), опубликуйте его на PyPI или в выпуске на GitHub и откройте pull request, который
добавляет `plugin-index/entries/<id>.toml`; после этого `nav plugin install <id>` его найдёт. Шаги описаны в
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
