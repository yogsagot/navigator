<!-- source: e62469c39342 -->
# Плагин жазуу

Плагин -- `plugin.toml` файлы бар Python пакети, Navigator ишке киргенде жүктөлөт. Бул барак плагинди нөлдөн
тестирленген буйрукка чейин курат; плагин эмнелерди каттай аларынын толук маалымдамасы --
[PLUGINS.md](../../../PLUGINS.md), ал эми
[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) жана
[`plugins/git`](../../../plugins/git/README.md) -- иштеп турган плагиндер.

## Каркастан баштоо

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Репозиторийдин көчүрмөсүндө `nav` -- бул `./venv/bin/python -m navigator`. Ал жазган долбоор:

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

Navigator аны плагинди импорттобостон окуйт, ошондуктан өчүрүлгөн же шайкеш келбеген плагин эч качан иштебейт.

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

## Плагиндин классы

`entry` [`Plugin`](../../reference/navigator/plugin.md#plugin) классынын туунду классын атайт. Үч методдун баары тең
милдеттүү эмес:

- `register()` ишке киргизүүдө, ар кандай экрандан мурун иштейт: хуктарга жазылуу, буйруктарды жана терезе
  түрлөрүн каттоо.
- `start(app)` иш такта тартылгандан кийин бир жолу иштейт: меню пункттарын жана баскычтарды кошуу.
- `stop(app)` чыгып баратканда иштейт.

`self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)) аркылуу жасалгандын баары плагин
токтогондо же иштебей калганда жокко чыгарылат, ошондуктан `stop` методунда иш сейрек болот.

Жөндөөсү, меню пунктунда жана баскычта буйругу, ошондой эле өчүрүүдөн баш тарткан хугу бар плагин:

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

Эскертүүлөр:

- `register_command` эч бир виджет иштетпеген буйрук үчүн; иштеткич -- `async def handler(app, command)`. Аны себеби
  менен боз кылуу үчүн `refusal=lambda app, command: "..."` бериңиз.
- `register_keys` бош баскычтарды гана толтурат, колдонуучунун өз байлоолору жеңет. Бардык жерде иштеген баскыч
  үчүн `type(app)` классына, белгилүү бир жерде иштеген баскыч үчүн виджеттин классына (`Manager`, `FileEditor`)
  байлаңыз.
- Плагинге таандык ар бир аталыш `plugin_<id>` менен башталат: жөндөөлөрдүн бөлүмдөрү, таблицалар, стилдер
  таблицалары, терезе түрлөрү.
- Ар бир жазуу үчүн `navkit.i18n.tr` колдонуңуз жана каталогдорду `locales/` ичинде жеткириңиз.
- Хуктар, алардын маалыматтары жана кайсыларына вето коюуга болору
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) ичинде саналган.

Ар бир иштеткич сактаган эрежелер -- Navigator'дун өз эрежелери: `async def` иштеткичтер, циклде диск же тармак жок
(`asyncio.to_thread`), диалог күтүлбөйт, `spawn` менен ишке киргизилет.

## Белгилөө

Плагин `.nml` компоненттерин кармай алат (каркастагы `hello_dialog/`). Navigator плагинди жүктөгөндө белгилөөнү эч
качан компиляцияламайт, ошондуктан түзүлгөн жарымдар плагин менен бирге жеткирилет:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Аны жүктөө

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator издеген башка жерлер: `navigator.ini` жанындагы `plugins/` (ар бир плагин пакети үчүн бир папка),
`nav plugin install` буйругу `~/.local/share/navigator/plugins/` ичине койгон плагиндер жана `navigator.plugins`
кирүү чекити бар орнотулган пакеттер. Импорттолбогон же өзгөчө кырдаал чыгарган плагин четке калтырылат, ката
`errors.log` ичине жазылат жана калкыма билдирүү көрсөтүлөт; ал Navigator'ду эч качан токтотпойт.

## `nav plugin check`

Аны ар бир чыгарылыштан мурун иштетиңиз; CI да иштетиши керек.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Ар бир көйгөй -- бир сап: плагиндин жүктөлүшүнө же тизмеге кошулушуна тоскоол болгон нерсе үчүн *error* (ката),
калганы үчүн *warning* (эскертүү); ката болсо, чыгуу статусу 1.

## Аны тестирлөө

[`navigator.testing`](../../reference/navigator/testing.md) үчүн pytest керек эмес.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) ар бир XDG папкасын, жөндөөлөрдү, маалымат базасын жана
хуктарды убактылуу абалга коёт, ал эми [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) плагинди
чыныгы жүктөгүч менен жүктөп, жасалма терминалда Navigator курат. `run_app` плагинди иштетет жана аягында токтотот.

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

Ошол эле нерсе мисал плагинге каршы: корголгон файлда F8 четке кагылат жана файл калат.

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

[Тестирлөө](16-testing.md) `run_app`, `Until` жана башка күтүүлөрдү карайт.

## Жарыялоо

Wheel пакетин куруңуз (`python -m build`), аны PyPI'га же GitHub релизине жарыялаңыз жана
`plugin-index/entries/<id>.toml` кошкон pull request ачыңыз; андан кийин `nav plugin install <id>` аны табат.
Кадамдар [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) ичинде.
