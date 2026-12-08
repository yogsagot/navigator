<!-- source: e62469c39342 -->
# Плагин бичих

Плагин бол `plugin.toml`-тэй Python багц бөгөөд Navigator эхлэх үед ачаалагдана. Энэ хуудас нэгийг хоосноос эхлэн
тестлэгдсэн тушаал хүртэл бүтээнэ; [PLUGINS.md](../../../PLUGINS.md) нь плагины бүртгэж болох бүх зүйлийн бүрэн
лавлах бөгөөд [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) ба
[`plugins/git`](../../../plugins/git/README.md) нь ажилладаг жишээнүүд.

## Араг бүтцээс эхлэх

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Репозиторийн хуулбараас ажиллахад `nav` нь `./venv/bin/python -m navigator` байна. Түүний бичих төсөл:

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

Navigator үүнийг плагиныг импортлохгүйгээр уншдаг тул идэвхгүй болгосон эсвэл нийцэхгүй плагин хэзээ ч ажиллахгүй.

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

## Плагины класс

`entry` нь [`Plugin`](../../reference/navigator/plugin.md#plugin)-ий дэд классыг заана. Гурван метод бүгд заавал
биш:

- `register()` эхлэхэд, ямар ч дэлгэцээс өмнө ажиллана: хукуудад бүртгүүлж, тушаал болон цонхны төрлүүдийг бүртгэнэ.
- `start(app)` ажлын талбар зурагдсаны дараа ажиллана: цэсийн зүйл ба товч нэмнэ.
- `stop(app)` гарах замдаа ажиллана.

`self.host`-оор ([`Host`](../../reference/navigator/lib/plugins/README.md#host)) хийсэн бүх зүйл плагин зогсох эсвэл
алдаа гарахад буцаагддаг тул `stop`-д хийх ажил ховор байдаг.

Тохиргоотой, цэсийн зүйл ба товч дээрх тушаалтай, устгалаас татгалздаг хуктай плагин:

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

Тэмдэглэл:

- `register_command` нь ямар ч виджет боловсруулдаггүй тушаалд зориулагдсан; боловсруулагч нь
  `async def handler(app, command)`. Шалтгаантайгаар саарал болгохын тулд `refusal=lambda app, command: "..."`-г
  дамжуулна.
- `register_keys` зөвхөн чөлөөтэй товчнуудыг дүүргэх бөгөөд хэрэглэгчийн өөрийн товчны холболт давуу эрхтэй. Хаана
  ч ажилладаг товчийг `type(app)` дээр, тодорхой газар ажилладаг товчийг виджетийн класс (`Manager`, `FileEditor`)
  дээр холбоно.
- Плагины эзэмшдэг бүх нэр `plugin_<id>`-ээр эхэлнэ: тохиргооны хэсэг, хүснэгт, загварын хүснэгт, цонхны төрөл.
- Бүх бичвэрт `navkit.i18n.tr`-ийг ашиглаж, каталогуудыг `locales/`-д хамт түгээнэ.
- Хукууд, тэдгээрийн өгөгдөл (payload), аль нь хориг (veto) тавьж болохыг
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens)-д жагсаасан.

Боловсруулагч бүрийн баримтлах дүрэм нь Navigator-ийнхтэй ижил: `async def` боловсруулагч, давталт дээр диск
эсвэл сүлжээ байхгүй (`asyncio.to_thread`), харилцах цонхыг хүлээхгүй, `spawn`-оор эхлүүлнэ.

## Тэмдэглэгээ

Плагин `.nml` компонентуудтай байж болно (араг бүтцийн `hello_dialog/`). Navigator плагин ачаалахдаа тэмдэглэгээг
хэзээ ч хөрвүүлдэггүй тул үүсгэсэн хагасууд түүнтэй хамт түгээгдэнэ:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Ачаалах

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator-ийн хайдаг бусад газар: `navigator.ini`-ийн хажууд байгаа `plugins/` (плагины багц бүрд нэг хавтас),
`nav plugin install`-ийн `~/.local/share/navigator/plugins/`-д суулгасан плагинууд, мөн `navigator.plugins` entry
point-той суулгасан багцууд. Импортлогдохгүй эсвэл онцгой тохиолдол үүсгэсэн плагиныг алгасаж, алдааг `errors.log`-д
бичиж, мэдэгдэл (toast) харуулна; энэ нь Navigator-ийг хэзээ ч зогсоохгүй.

## `nav plugin check`

Хувилбар гаргах бүрийн өмнө ажиллуулна; CI ч бас ажиллуулах ёстой.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Асуудал бүр нэг мөр: плагиныг ачаалах эсвэл жагсаалтад орохоос сэргийлдэг зүйл нь *error*, бусад нь *warning*;
алдаа байвал гарах төлөв 1 байна.

## Тестлэх

[`navigator.testing`](../../reference/navigator/testing.md)-д pytest хэрэггүй.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) нь XDG хавтас бүр, тохиргоо, өгөгдлийн сан, хукуудыг
хаягдах төлөвт оруулж, [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) нь хуурамч терминал дээр
плагиныг жинхэнэ ачаалагчаар ачаалсан Navigator үүсгэнэ. `run_app` плагиныг эхлүүлж, төгсгөлд нь зогсооно.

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

Мөн адил, жишээ плагин дээр ажиллуулбал: хамгаалагдсан файл дээрх F8 татгалзагдаж, файл хэвээр үлдэнэ.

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

[Тестлэх](16-testing.md) хуудас `run_app`, `Until` болон бусад хүлээлтийг тайлбарлана.

## Нийтлэх

Wheel-ийг бүтээж (`python -m build`), PyPI эсвэл GitHub release дээр нийтлээд, `plugin-index/entries/<id>.toml`-ийг
нэмэх pull request нээнэ; ингэснээр `nav plugin install <id>` түүнийг олно. Алхмууд
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin)-д бий.
