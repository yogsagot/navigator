<!-- source: e62469c39342 -->
# Plagin yozish

Plagin `plugin.toml` ga ega Python paketi boʻlib, Navigator ishga tushganda yuklanadi. Bu sahifa plaginni noldan
testlangan buyruqqacha quradi; [PLUGINS.md](../../../PLUGINS.md) plagin roʻyxatdan oʻtkaza oladigan hamma narsaning
toʻliq maʼlumotnomasi, [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py)
va [`plugins/git`](../../../plugins/git/README.md) esa ishlaydigan plaginlardir.

## Skeletdan boshlash

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Repozitoriy nusxasida `nav` bu `./venv/bin/python -m navigator`. U yozadigan loyiha:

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

Navigator uni plaginni import qilmasdan oʻqiydi, shuning uchun oʻchirilgan yoki mos kelmaydigan plagin hech qachon
ishga tushmaydi.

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

## Plagin sinfi

`entry` [`Plugin`](../../reference/navigator/plugin.md#plugin) ning quyi sinfini nomlaydi. Uchala metod ham
ixtiyoriy:

- `register()` ishga tushishda, hech qanday ekrandan oldin bajariladi: hooklarga obuna boʻling, buyruqlar va oyna
  turlarini roʻyxatdan oʻtkazing.
- `start(app)` ish stoli chizilgandan keyin bajariladi: menyu bandlari va tugmalarni qoʻshing.
- `stop(app)` chiqishda bajariladi.

`self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)) orqali qilingan hamma narsa plagin
toʻxtaganda yoki ishdan chiqqanda bekor qilinadi, shuning uchun `stop` da kamdan-kam ish boʻladi.

Sozlamaga, menyu bandi va tugmaga biriktirilgan buyruqqa hamda oʻchirishni rad etadigan hookka ega plagin:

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

Izohlar:

- `register_command` hech qaysi vidjet bajarmaydigan buyruq uchun; ishlovchi `async def handler(app, command)`.
  Buyruqni sababi bilan kulrang qilish uchun `refusal=lambda app, command: "..."` ni bering.
- `register_keys` faqat boʻsh tugmalarni toʻldiradi, foydalanuvchining oʻz tugma biriktirishlari esa ustun keladi.
  Hamma joyda ishlaydigan tugma uchun `type(app)` ga, faqat oʻsha yerda ishlaydigan tugma uchun vidjet sinfiga
  (`Manager`, `FileEditor`) biriktiring.
- Plaginga tegishli har bir nom `plugin_<id>` bilan boshlanadi: sozlamalar boʻlimlari, jadvallar, uslublar
  jadvallari, oyna turlari.
- Har bir yozuv uchun `navkit.i18n.tr` dan foydalaning va kataloglarni `locales/` da yetkazing.
- Hooklar, ularning maʼlumotlari va qaysilarini veto qilish mumkinligi
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) da sanab oʻtilgan.

Har bir ishlovchi rioya qiladigan qoidalar Navigatorning oʻz qoidalaridir: `async def` ishlovchilar, siklda disk yoki
tarmoq yoʻq (`asyncio.to_thread`), muloqot oynasi await qilinmaydi, `spawn` bilan ishga tushiriladi.

## Belgilash

Plagin `.nml` komponentlarini saqlashi mumkin (skeletdagi `hello_dialog/`). Navigator plaginni yuklaganda
belgilashni hech qachon kompilyatsiya qilmaydi, shuning uchun generatsiya qilingan yarmlar u bilan birga yetkaziladi:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Uni yuklash

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator qaraydigan boshqa joylar: `navigator.ini` yonidagi `plugins/` (har bir plagin paketi uchun bitta jild),
`nav plugin install` `~/.local/share/navigator/plugins/` ga qoʻygan plaginlar va `navigator.plugins` kirish nuqtasiga
(entry point) ega oʻrnatilgan paketlar. Import qilinmaydigan yoki istisno chiqaradigan plagin chetda qoldiriladi,
xatosi `errors.log` ga yoziladi va bildirishnoma koʻrsatiladi; u hech qachon Navigatorni toʻxtatmaydi.

## `nav plugin check`

Uni har bir relizdan oldin ishga tushiring; CI ham shunday qilishi kerak.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Har bir muammo bitta satr: plaginning yuklanishiga yoki roʻyxatga kiritilishiga toʻsqinlik qiladigan narsa uchun
*error*, qolganlari uchun *warning*; xato boʻlsa, chiqish holati 1.

## Uni testlash

[`navigator.testing`](../../reference/navigator/testing.md) pytest ni talab qilmaydi.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) har bir XDG jildini, sozlamalarni, maʼlumotlar bazasini
va hooklarni tashlab yuboriladigan holatga qoʻyadi,
[`plugin_app()`](../../reference/navigator/testing.md#plugin_app) esa soxta terminalda, plagin haqiqiy yuklovchi
bilan yuklangan Navigatorni quradi. `run_app` plaginni ishga tushiradi va oxirida toʻxtatadi.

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

Xuddi shu narsa misol plaginda: himoyalangan faylda `F8` rad etiladi va fayl joyida qoladi.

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

[Testlash](16-testing.md) `run_app`, `Until` va boshqa kutishlarni yoritadi.

## Nashr qilish

Wheel ni yigʻing (`python -m build`), uni PyPI da yoki GitHub relizida nashr qiling va
`plugin-index/entries/<id>.toml` ni qoʻshadigan pull request oching; shundan keyin `nav plugin install <id>` uni
topadi. Qadamlar [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) da.
