<!-- source: e62469c39342 -->
# پلگ ان لکھنا

پلگ ان ایک Python پیکیج ہے جس میں `plugin.toml` ہوتی ہے، اور جو Navigator کے شروع ہونے پر لوڈ ہوتا ہے۔ یہ صفحہ ایک پلگ ان کو صفر سے ایک ٹیسٹ شدہ کمانڈ تک بناتا ہے؛ [PLUGINS.md](../../../PLUGINS.md) ان تمام چیزوں کا مکمل حوالہ ہے جو پلگ ان رجسٹر کر سکتا ہے، اور [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) اور [`plugins/git`](../../../plugins/git/README.md) کام کرتے ہوئے پلگ انز ہیں۔

## ڈھانچے سے آغاز

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

checkout سے `nav` کا مطلب ہے `./venv/bin/python -m navigator`۔ یہ جو پروجیکٹ لکھتا ہے:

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

Navigator اسے پلگ ان امپورٹ کیے بغیر پڑھتا ہے، اس لیے غیر فعال یا غیر مطابقت پذیر پلگ ان کبھی نہیں چلتا۔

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

## پلگ ان کلاس

`entry` ایک [`Plugin`](../../reference/navigator/plugin.md#plugin) سب کلاس کا نام دیتی ہے۔ تینوں میتھڈز اختیاری ہیں:

- `register()` آغاز پر چلتا ہے، کسی بھی اسکرین سے پہلے: ہُکس کو سبسکرائب کریں، کمانڈز اور ونڈو کی اقسام رجسٹر کریں۔
- `start(app)` ڈیسک ٹاپ ڈرا ہو جانے کے بعد چلتا ہے: مینو آئٹمز اور کلیدیں شامل کریں۔
- `stop(app)` باہر نکلتے وقت چلتا ہے۔

`self.host` (ایک [`Host`](../../reference/navigator/lib/plugins/README.md#host)) کے ذریعے کیا گیا سب کچھ پلگ ان کے رکنے یا ناکام ہونے پر واپس لے لیا جاتا ہے، اس لیے `stop` کے پاس شاذ ہی کوئی کام ہوتا ہے۔

ایک پلگ ان جس میں ایک ترتیب، مینو آئٹم اور کلید پر ایک کمانڈ، اور حذف سے انکار کرنے والا ایک ہُک ہے:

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

نوٹس:

- `register_command` ایسی کمانڈ کے لیے ہے جسے کوئی ویجٹ ہینڈل نہیں کرتا؛ ہینڈلر `async def handler(app, command)` ہے۔ وجہ کے ساتھ اسے خاکستری (غیر فعال) کرنے کے لیے `refusal=lambda app, command: "..."` دیں۔
- `register_keys` صرف خالی کلیدیں بھرتا ہے، اور صارف کی اپنی بندشیں غالب رہتی ہیں۔ ہر جگہ کام کرنے والی کلید کے لیے `type(app)` پر بائنڈ کریں، یا کسی ویجٹ کلاس (`Manager`، `FileEditor`) پر اس کلید کے لیے جو وہاں کام کرے۔
- پلگ ان کی ملکیت کا ہر نام `plugin_<id>` سے شروع ہوتا ہے: ترتیبات کے سیکشن، جدول، اسٹائل شیٹس، ونڈو کی اقسام۔
- ہر عنوان کے لیے `navkit.i18n.tr` استعمال کریں اور `locales/` میں کیٹلاگ شامل کریں۔
- ہُکس، ان کے payloads اور ان میں سے کن کو ویٹو کیا جا سکتا ہے، [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) میں درج ہیں۔

ہر ہینڈلر جن قواعد کی پابندی کرتا ہے وہ Navigator کے اپنے ہیں: `async def` ہینڈلرز، لوپ پر نہ ڈسک نہ نیٹ ورک (`asyncio.to_thread`)، اور ڈائیلاگ باکس `spawn` سے شروع کیا جائے، await نہ کیا جائے۔

## مارک اپ

پلگ ان میں `.nml` کمپوننٹس ہو سکتے ہیں (ڈھانچے کا `hello_dialog/`)۔ Navigator پلگ ان لوڈ کرتے وقت کبھی مارک اپ کمپائل نہیں کرتا، اس لیے جنریٹ شدہ نصف اس کے ساتھ شامل ہوتے ہیں:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## اسے لوڈ کرنا

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

دوسری جگہیں جہاں Navigator دیکھتا ہے: `navigator.ini` کے ساتھ `plugins/` (ہر پلگ ان پیکیج کی ایک ڈائریکٹری)، وہ پلگ انز جو `nav plugin install` نے `~/.local/share/navigator/plugins/` میں رکھے، اور `navigator.plugins` entry point والے انسٹال شدہ پیکیجز۔ جو پلگ ان امپورٹ میں ناکام ہو یا ایکسیپشن پھینکے اسے چھوڑ دیا جاتا ہے، غلطی `errors.log` میں اور ایک ٹوسٹ کے ساتھ؛ یہ Navigator کو کبھی نہیں روکتا۔

## `nav plugin check`

اسے ہر ریلیز سے پہلے چلائیں؛ CI کو بھی چلانا چاہیے۔

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

ہر مسئلہ ایک لائن ہے: *error* اس کے لیے جو پلگ ان کو لوڈ ہونے یا فہرست میں آنے سے روکے، *warning* باقی کے لیے؛ کسی error پر exit status 1 ہوتا ہے۔

## اسے ٹیسٹ کرنا

[`navigator.testing`](../../reference/navigator/testing.md) کو pytest کی ضرورت نہیں۔ [`Sandbox`](../../reference/navigator/testing.md#sandbox) ہر XDG ڈائریکٹری، ترتیبات، ڈیٹا بیس اور ہُکس کو ایک عارضی حالت میں رکھتا ہے، اور [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) ایک جعلی ٹرمینل پر Navigator بناتا ہے جس میں پلگ ان اصل لوڈر سے لوڈ ہوتا ہے۔ `run_app` پلگ ان کو شروع کرتا ہے اور آخر میں روک دیتا ہے۔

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

یہی ٹیسٹ، مثالی پلگ ان پر چلایا گیا: محفوظ فائل پر F8 سے انکار ہوتا ہے، اور فائل باقی رہتی ہے۔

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

[ٹیسٹنگ](16-testing.md) `run_app`، `Until` اور دوسرے انتظاروں کا احاطہ کرتا ہے۔

## شائع کرنا

wheel بنائیں (`python -m build`)، اسے PyPI یا GitHub ریلیز پر شائع کریں، اور `plugin-index/entries/<id>.toml` شامل کرنے والی pull request کھولیں؛ پھر `nav plugin install <id>` اسے ڈھونڈ لیتا ہے۔ اقدامات [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) میں ہیں۔
