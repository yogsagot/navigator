<!-- source: e62469c39342 -->
# Напісанне плагіна

Плагін — гэта пакет Python з файлам `plugin.toml`, які загружаецца пры запуску Navigator. Гэтая старонка будуе
плагін з нуля да пратэсціраванай каманды; [PLUGINS.md](../../../PLUGINS.md) — поўны даведнік таго, што плагін можа
зарэгістраваць, а
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) і
[`plugins/git`](../../../plugins/git/README.md) — працоўныя плагіны.

## Пачніце з шкілета

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

У рабочай копіі рэпазіторыя `nav` — гэта `./venv/bin/python -m navigator`. Праект, які ствараецца:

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

Navigator чытае яго, не імпартуючы плагін, таму адключаны або несумяшчальны плагін ніколі не выконваецца.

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

`entry` называе падклас [`Plugin`](../../reference/navigator/plugin.md#plugin). Усе тры метады неабавязковыя:

- `register()` выконваецца пры запуску, да любога экрана: падпіска на хукі, рэгістрацыя каманд і відаў вокнаў.
- `start(app)` выконваецца, калі працоўны стол ужо намаляваны: даданне пунктаў меню і клавіш.
- `stop(app)` выконваецца пры завяршэнні.

Усё, што зроблена праз `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)), адмяняецца,
калі плагін спыняецца або дае збой, таму ў `stop` рэдка ёсць праца.

Плагін з наладай, камандай на пункце меню і клавішы і хукам, які адмаўляе ў выдаленні:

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

Заўвагі:

- `register_command` — для каманды, якую не апрацоўвае ніводны віджэт; апрацоўшчык — `async def handler(app, command)`.
  Перадайце `refusal=lambda app, command: "..."`, каб зрабіць яе шэрай з указаннем прычыны.
- `register_keys` займае толькі вольныя клавішы, і ўласныя спалучэнні клавіш карыстальніка маюць прыярытэт.
  Прывязвайце да `type(app)` клавішу, якая працуе ўсюды, або да класа віджэта (`Manager`, `FileEditor`) клавішу,
  якая працуе там.
- Кожнае імя, якое належыць плагіну, пачынаецца з `plugin_<id>`: раздзелы налад, табліцы, табліцы стыляў, віды
  вокнаў.
- Выкарыстоўвайце `navkit.i18n.tr` для кожнага надпісу і пастаўляйце каталогі ў `locales/`.
- Хукі, іх даныя і тое, якія з іх можна адхіліць (вета), пералічаны ў
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Правілы, якіх трымаецца кожны апрацоўшчык, — гэта правілы самога Navigator: апрацоўшчыкі `async def`, ніякіх
зваротаў да дыска або сеткі ў цыкле (`asyncio.to_thread`), дыялог запускаецца праз `spawn`, а не чакаецца.

## Разметка

Плагін можа змяшчаць кампаненты `.nml` (`hello_dialog/` у шкілеце). Navigator ніколі не кампілюе разметку пры
загрузцы плагіна, таму згенераваныя паловы пастаўляюцца разам з ім:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Загрузка плагіна

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Іншыя месцы, дзе Navigator шукае: `plugins/` побач з `navigator.ini` (па тэчцы на кожны пакет плагіна), плагіны,
якія `nav plugin install` паклаў у `~/.local/share/navigator/plugins/`, і ўсталяваныя пакеты з кропкай уваходу
`navigator.plugins`. Плагін, які не імпартуецца або выклікае выключэнне, прапускаецца, а памылка трапляе ў
`errors.log` і ва ўсплывальнае паведамленне; Navigator ён ніколі не спыняе.

## `nav plugin check`

Запускайце яго перад кожным выпускам; CI таксама павінна гэта рабіць.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Кожная праблема — адзін радок: *error* для таго, што не дае плагіну загрузіцца або трапіць у спіс, *warning* для
астатняга; пры памылцы код выхаду — 1.

## Тэсціраванне плагіна

[`navigator.testing`](../../reference/navigator/testing.md) не патрабуе pytest.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) змяшчае кожную тэчку XDG, налады, базу даных і хукі ў
часовы стан, які потым выкідаецца, а [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) будуе
Navigator на фіктыўным тэрмінале з плагінам, загружаным сапраўдным загрузчыкам. `run_app` запускае плагін і
спыняе яго ў канцы.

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

Тое ж самае на прыкладзе плагіна: F8 на абароненым файле адхіляецца, і файл застаецца.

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

[Тэсціраванне](16-testing.md) апісвае `run_app`, `Until` і іншыя чаканні.

## Публікацыя

Збярыце wheel (`python -m build`), апублікуйце яго на PyPI або ў выпуску на GitHub і адкрыйце pull request, які
дадае `plugin-index/entries/<id>.toml`; пасля гэтага `nav plugin install <id>` яго знойдзе. Крокі апісаны ў
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
