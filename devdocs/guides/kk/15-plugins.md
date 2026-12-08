<!-- source: e62469c39342 -->
# Плагин жазу

Плагин — `plugin.toml` файлы бар, Navigator іске қосылғанда жүктелетін Python пакеті. Бұл бет бос орыннан бастап тестіленген пәрменге дейін бір плагин құрастырады; плагин тіркей алатынның толық анықтамалығы — [PLUGINS.md](../../../PLUGINS.md), ал [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) және [`plugins/git`](../../../plugins/git/README.md) — жұмыс істеп тұрған плагиндер.

## Қаңқадан бастау

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Репозиторий көшірмесінде `nav` дегеніміз — `./venv/bin/python -m navigator`. Ол жазатын жоба:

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

Navigator оны плагинді импорттамай оқиды, сондықтан өшірілген немесе үйлесімсіз плагин ешқашан орындалмайды.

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

## Плагин класы

`entry` [`Plugin`](../../reference/navigator/plugin.md#plugin) ішкі класын атайды. Үш әдістің бәрі міндетті емес:

- `register()` іске қосылғанда, кез келген экраннан бұрын орындалады: хуктарға жазылыңыз, пәрмендер мен терезе түрлерін тіркеңіз.
- `start(app)` жұмыс үстелі сызылған соң орындалады: мәзір тармақтары мен пернелерді қосыңыз.
- `stop(app)` шығар жолда орындалады.

`self.host` (бір [`Host`](../../reference/navigator/lib/plugins/README.md#host)) арқылы жасалғанның бәрі плагин тоқтағанда немесе сәтсіздікке ұшырағанда кері қайтарылады, сондықтан `stop` әдісінде әдетте жұмыс аз болады.

Баптауы, мәзір тармағы мен пернедегі пәрмені және жоюдан бас тартатын хугы бар плагин:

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

Ескертпелер:

- `register_command` ешбір виджет өңдемейтін пәрменге арналған; өңдеуіш — `async def handler(app, command)`. Оны себебімен сұр түске бояу үшін `refusal=lambda app, command: "..."` беріңіз.
- `register_keys` тек бос пернелерді толтырады, ал пайдаланушының өз перне тағайындаулары басым болады. Барлық жерде жұмыс істейтін перне үшін `type(app)` класына, ал белгілі бір жерде жұмыс істейтін перне үшін виджет класына (`Manager`, `FileEditor`) байлаңыз.
- Плагинге тиесілі әр атау `plugin_<id>` деп басталады: баптаулар бөлімдері, кестелер, стильдер кестелері, терезе түрлері.
- Әр жазу үшін `navkit.i18n.tr` қолданыңыз және каталогтарды `locales/` ішінде бірге жеткізіңіз.
- Хуктар, олардың деректері (payload) және қайсысына вето қоюға болатыны [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) ішінде тізілген.

Әр өңдеуіш сақтайтын ережелер — Navigator-дың өз ережелері: `async def` өңдеуіштері, циклде диск пен желіге қатынау жоқ (`asyncio.to_thread`), диалог күтілмей, `spawn` арқылы іске қосылады.

## Белгілеу

Плагинде `.nml` компоненттері болуы мүмкін (қаңқадағы `hello_dialog/`). Navigator плагинді жүктегенде белгілеуді ешқашан компиляцияламайды, сондықтан генерацияланған жартылары онымен бірге жеткізіледі:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Оны жүктеу

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator іздейтін басқа орындар: `navigator.ini` жанындағы `plugins/` (әр плагин пакетіне бір бума), `nav plugin install` орнатқан плагиндер `~/.local/share/navigator/plugins/` ішінде және `navigator.plugins` кіру нүктесі бар орнатылған пакеттер. Импортталмаған немесе ерекше жағдай лақтырған плагин сыртта қалдырылады: қатесі `errors.log` ішіне жазылады және хабарландыру көрсетіледі; ол Navigator-ды ешқашан тоқтатпайды.

## `nav plugin check`

Оны әр шығарылым алдында іске қосыңыз; CI да солай істеуі керек.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Әр мәселе — бір жол: плагиннің жүктелуіне немесе тізімге енуіне кедергі келтіретін нәрсе үшін *error* (қате), қалғаны үшін *warning* (ескерту); қате болса, шығу коды — 1.

## Оны тестілеу

[`navigator.testing`](../../reference/navigator/testing.md) pytest-ті қажет етпейді. [`Sandbox`](../../reference/navigator/testing.md#sandbox) барлық XDG бумаларын, баптауларды, дерекқорды және хуктарды лақтырып тасталатын күйге қояды, ал [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) жалған терминалда плагині нақты жүктеуіш арқылы жүктелген Navigator құрады. `run_app` плагинді іске қосады және соңында тоқтатады.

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

Сол тест мысал плагинге қарсы: қорғалған файлда F8 басу қабылданбайды, файл орнында қалады.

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

`run_app`, `Until` және басқа күтулер [Тестілеу](16-testing.md) бетінде қарастырылған.

## Жариялау

Wheel құрастырыңыз (`python -m build`), оны PyPI-да немесе GitHub шығарылымында жариялаңыз және `plugin-index/entries/<id>.toml` қосатын pull request ашыңыз; содан кейін `nav plugin install <id>` оны табады. Қадамдар [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) ішінде.
