<!-- source: e62469c39342 -->
# Як написати плагін

Плагін — це пакет Python із файлом `plugin.toml`, який завантажується під час запуску Navigator. На цій сторінці
плагін будується з нуля до протестованої команди; [PLUGINS.md](../../../PLUGINS.md) — повний довідник того, що
плагін може зареєструвати, а [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py)
і [`plugins/git`](../../../plugins/git/README.md) — робочі приклади.

## Почніть із заготовки

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

У робочій копії репозиторію `nav` — це `./venv/bin/python -m navigator`. Проєкт, який створює команда:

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

Navigator читає його, не імпортуючи плагін, тож вимкнений або несумісний плагін ніколи не виконується.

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

## Клас плагіна

`entry` вказує на підклас [`Plugin`](../../reference/navigator/plugin.md#plugin). Усі три методи необов'язкові:

- `register()` виконується під час запуску, до появи будь-якого екрана: підпишіться на хуки, зареєструйте команди та
  види вікон.
- `start(app)` виконується, щойно робочий стіл намальовано: додайте пункти меню і клавіші.
- `stop(app)` виконується під час виходу.

Усе, що зроблено через `self.host` (об'єкт [`Host`](../../reference/navigator/lib/plugins/README.md#host)),
скасовується, коли плагін зупиняється або дає збій, тож у `stop` рідко буває робота.

Плагін із налаштуванням, командою на пункті меню й клавіші та хуком, який забороняє видалення:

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

Примітки:

- `register_command` призначено для команди, яку не обробляє жоден віджет; обробник — `async def handler(app, command)`.
  Передайте `refusal=lambda app, command: "..."`, щоб зробити її сірою з поясненням причини.
- `register_keys` заповнює лише вільні клавіші, а власні призначення користувача мають перевагу. Призначайте на
  `type(app)` для клавіші, що працює всюди, або на клас віджета (`Manager`, `FileEditor`) для клавіші, що працює там.
- Кожна назва, якою володіє плагін, починається з `plugin_<id>`: секції налаштувань, таблиці, таблиці стилів, види
  вікон.
- Використовуйте `navkit.i18n.tr` для кожного напису і постачайте каталоги в `locales/`.
- Хуки, їхні дані та те, на які з них можна накласти вето, перелічено в [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Правила, яких дотримується кожен обробник, — ті самі, що й у Navigator: обробники `async def`, жодного звертання до
диска чи мережі в циклі (`asyncio.to_thread`), діалог запускається через `spawn`, а не очікується.

## Розмітка

Плагін може містити компоненти `.nml` (як `hello_dialog/` у заготовці). Navigator ніколи не компілює розмітку під час
завантаження плагіна, тож згенеровані половини постачаються разом із ним:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Завантаження

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Інші місця, де Navigator шукає плагіни: `plugins/` поруч із `navigator.ini` (по каталогу на кожен пакет плагіна),
плагіни, які `nav plugin install` поклав у `~/.local/share/navigator/plugins/`, і встановлені пакети з точкою входу
`navigator.plugins`. Плагін, який не вдається імпортувати або який викидає виняток, пропускається: помилка
записується в `errors.log` і показується спливне повідомлення; Navigator він ніколи не зупиняє.

## `nav plugin check`

Запускайте її перед кожним випуском; CI теж має це робити.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Кожна проблема — це рядок: *error* для того, що не дає плагіну завантажитися або потрапити до списку, *warning* для
решти; код завершення — 1, якщо є помилка.

## Як його тестувати

[`navigator.testing`](../../reference/navigator/testing.md) не потребує pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) переводить усі каталоги XDG, налаштування, базу даних і
хуки в тимчасовий стан, а [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) створює Navigator на
фальшивому терміналі з плагіном, завантаженим справжнім завантажувачем. `run_app` запускає плагін і зупиняє його в
кінці.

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

Те саме для прикладу плагіна: F8 на захищеному файлі отримує відмову, і файл залишається.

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

`run_app`, `Until` та інші очікування описано в розділі [Тестування](16-testing.md).

## Публікація

Зберіть wheel (`python -m build`), опублікуйте його на PyPI або в релізі на GitHub і відкрийте pull request, що
додає `plugin-index/entries/<id>.toml`; після цього `nav plugin install <id>` його знайде. Кроки описано в
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
