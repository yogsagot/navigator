<!-- source: e62469c39342 -->
# Навиштани плагин

Плагин бастаи Python бо `plugin.toml` аст, ки ҳангоми оғози Navigator бор карда мешавад. Ин саҳифа плагинро аз сифр то фармони санҷидашуда месозад; [PLUGINS.md](../../../PLUGINS.md) маълумотномаи пурраи он аст, ки плагин чиро сабт карда метавонад, ва [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) ва [`plugins/git`](../../../plugins/git/README.md) плагинҳои коркунанда мебошанд.

## Аз қолаб оғоз кунед

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Дар нусхаи анбор (checkout) `nav` ин `./venv/bin/python -m navigator` аст. Лоиҳае, ки он менависад:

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

Navigator онро бе ворид (import) кардани плагин мехонад, бинобар ин плагини хомӯш ё номувофиқ ҳеҷ гоҳ иҷро намешавад.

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

## Синфи плагин

`entry` зерсинфи [`Plugin`](../../reference/navigator/plugin.md#plugin)-ро номбар мекунад. Ҳар се метод ихтиёрӣ мебошанд:

- `register()` ҳангоми оғоз, пеш аз ҳар экран иҷро мешавад: ба хукҳо обуна шавед, фармонҳо ва навъҳои тирезаро сабт кунед.
- `start(app)` пас аз кашида шудани мизи корӣ иҷро мешавад: бандҳои меню ва тугмаҳоро илова кунед.
- `stop(app)` ҳангоми баромадан иҷро мешавад.

Ҳар чизе, ки тавассути `self.host` (як [`Host`](../../reference/navigator/lib/plugins/README.md#host)) карда шудааст, ҳангоми қатъ шудан ё ноком шудани плагин бекор карда мешавад, бинобар ин `stop` кам вақт коре дорад.

Плагин бо як танзим, як фармон дар банди меню ва тугма, ва як хук, ки нест карданро рад мекунад:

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

Эзоҳҳо:

- `register_command` барои фармонест, ки ягон виҷет онро коркард намекунад; коркардкунанда `async def handler(app, command)` аст. `refusal=lambda app, command: "..."`-ро диҳед, то онро бо сабаб хира кунед.
- `register_keys` танҳо тугмаҳои озодро пур мекунад, ва пайвасти тугмаҳои худи корбар бартарӣ дорад. Барои тугмае, ки дар ҳама ҷо кор мекунад, ба `type(app)` пайваст кунед, ё барои тугмае, ки танҳо дар ҷои муайян кор мекунад, ба синфи виҷет (`Manager`, `FileEditor`).
- Ҳар номе, ки ба плагин тааллуқ дорад, бо `plugin_<id>` оғоз мешавад: бахшҳои танзимот, ҷадвалҳо, ҷадвалҳои услубҳо, навъҳои тиреза.
- Барои ҳар сарлавҳа `navkit.i18n.tr`-ро истифода баред ва каталогҳоро дар `locales/` ҳамроҳ диҳед.
- Хукҳо, бори (payload) онҳо ва кадомашон метавонанд вето шаванд, дар [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) номбар шудаанд.

Қоидаҳое, ки ҳар коркардкунанда риоя мекунад, қоидаҳои худи Navigator мебошанд: коркардкунандаҳои `async def`, ҳеҷ диск ё шабака дар давр не (`asyncio.to_thread`), равзанаи гуфтугӯ бо `spawn` оғоз мешавад, на бо интизор (await).

## Нишонагузорӣ

Плагин метавонад компонентҳои `.nml` дошта бошад (`hello_dialog/`-и қолаб). Navigator ҳангоми бор кардани плагин ҳеҷ гоҳ нишонагузориро компилятсия намекунад, бинобар ин нимаҳои тавлидшуда ҳамроҳи он дода мешаванд:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Бор кардани он

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Ҷойҳои дигаре, ки Navigator меҷӯяд: `plugins/` дар паҳлӯи `navigator.ini` (барои ҳар бастаи плагин як ҷузвдон), плагинҳое, ки `nav plugin install` ба `~/.local/share/navigator/plugins/` гузоштааст, ва бастаҳои насбшуда бо нуқтаи вуруди (entry point) `navigator.plugins`. Плагине, ки ворид намешавад ё истисно мебарорад, бо хато дар `errors.log` ва паёми муваққатӣ (toast) канор гузошта мешавад; он ҳеҷ гоҳ Navigator-ро қатъ намекунад.

## `nav plugin check`

Онро пеш аз ҳар нашр иҷро кунед; CI низ бояд иҷро кунад.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Ҳар мушкил як сатр аст: *error* (хато) барои он чизе, ки бор шудан ё ба рӯйхат дохил шудани плагинро манъ мекунад, *warning* (огоҳӣ) барои боқимонда; ҳангоми хато рамзи баромад 1 аст.

## Санҷиши он

[`navigator.testing`](../../reference/navigator/testing.md) ба pytest эҳтиёҷ надорад. [`Sandbox`](../../reference/navigator/testing.md#sandbox) ҳар ҷузвдони XDG, танзимот, пойгоҳи дода ва хукҳоро ба ҳолати муваққатӣ мегузорад, ва [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) Navigator-ро дар терминали сохта бо плагине, ки боркунандаи воқеӣ бор кардааст, месозад. `run_app` плагинро оғоз мекунад ва дар охир қатъ мекунад.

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

Ҳамин санҷиш, ки бар плагини намунавӣ иҷро мешавад: F8 бар файли муҳофизатшуда рад карда мешавад, ва файл боқӣ мемонад.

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

[Санҷиш](16-testing.md) `run_app`, `Until` ва дигар интизориҳоро фаро мегирад.

## Нашр

Wheel-ро созед (`python -m build`), онро дар PyPI ё нашри GitHub нашр кунед ва дархости кашиш (pull request) кушоед, ки `plugin-index/entries/<id>.toml`-ро илова мекунад; баъд `nav plugin install <id>` онро меёбад. Қадамҳо дар [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) мебошанд.
