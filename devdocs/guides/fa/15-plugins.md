<!-- source: e62469c39342 -->
# نوشتن یک افزونه

افزونه یک بستهٔ Python با یک `plugin.toml` است که هنگام آغاز Navigator بارگذاری می‌شود. این صفحه یک افزونه را از
هیچ تا یک فرمان آزموده‌شده می‌سازد؛ [PLUGINS.md](../../../PLUGINS.md) مرجع کامل چیزهایی است که یک افزونه می‌تواند
ثبت کند، و [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) و
[`plugins/git`](../../../plugins/git/README.md) افزونه‌هایی کارا هستند.

## آغاز از اسکلت

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

در یک نسخهٔ checkout، `nav` همان `./venv/bin/python -m navigator` است. پروژه‌ای که می‌نویسد:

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

Navigator آن را بی‌آنکه افزونه را وارد کند می‌خواند، پس افزونهٔ غیرفعال یا ناسازگار هرگز اجرا نمی‌شود.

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

## کلاس افزونه

`entry` یک زیرکلاس [`Plugin`](../../reference/navigator/plugin.md#plugin) را نام می‌برد. هر سه متد اختیاری‌اند:

- `register()` در آغاز، پیش از هر صفحه‌ای، اجرا می‌شود: مشترک شدن در هوک‌ها، ثبت فرمان‌ها و انواع پنجره.
- `start(app)` پس از رسم شدن میزکار اجرا می‌شود: افزودن گزینه‌های منو و کلیدها.
- `stop(app)` هنگام خروج اجرا می‌شود.

هر کاری که از راه `self.host` (یک [`Host`](../../reference/navigator/lib/plugins/README.md#host)) انجام شود، هنگام
توقف یا شکست افزونه بازگردانده می‌شود، پس `stop` به ندرت کاری برای انجام دارد.

افزونه‌ای با یک تنظیم، یک فرمان روی یک گزینهٔ منو و یک کلید، و هوکی که یک حذف را نمی‌پذیرد:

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

نکته‌ها:

- `register_command` برای فرمانی است که هیچ ویجتی آن را نمی‌گرداند؛ گرداننده `async def handler(app, command)` است.
  `refusal=lambda app, command: "..."` را بدهید تا با یک دلیل خاکستری شود.
- `register_keys` تنها کلیدهای آزاد را پر می‌کند، و کلیدهای میانبر خود کاربر برنده‌اند. برای کلیدی که همه جا کار
  کند روی `type(app)` پیوند دهید، یا روی یک کلاس ویجت (`Manager`، `FileEditor`) برای کلیدی که آنجا کار کند.
- هر نامی که افزونه مالک آن است با `plugin_<id>` آغاز می‌شود: بخش‌های تنظیمات، جدول‌ها، برگه‌های سبک، انواع پنجره.
- برای هر عنوان `navkit.i18n.tr` را به کار ببرید و کاتالوگ‌ها را در `locales/` همراه افزونه بفرستید.
- هوک‌ها، داده‌هایشان و اینکه کدام‌ها را می‌توان وتو کرد در
  [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) فهرست شده‌اند.

قاعده‌هایی که هر گرداننده رعایت می‌کند همان قاعده‌های خود Navigator‌اند: گرداننده‌های `async def`، هیچ دیسک یا
شبکه‌ای روی حلقه (`asyncio.to_thread`)، و کادر گفتگویی که با `spawn` آغاز می‌شود نه اینکه منتظرش بمانند.

## نشانه‌گذاری

یک افزونه می‌تواند مؤلفه‌های `.nml` داشته باشد (`hello_dialog/` در اسکلت). Navigator هنگام بارگذاری یک افزونه هرگز
نشانه‌گذاری را کامپایل نمی‌کند، پس نیمه‌های تولیدشده همراه آن فرستاده می‌شوند:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## بارگذاری آن

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

جاهای دیگری که Navigator می‌گردد: `plugins/` در کنار `navigator.ini` (یک پوشه برای هر بستهٔ افزونه)، افزونه‌هایی که
`nav plugin install` در `~/.local/share/navigator/plugins/` گذاشته است، و بسته‌های نصب‌شده‌ای که نقطهٔ ورود
`navigator.plugins` دارند. افزونه‌ای که وارد نشود یا استثنا پرتاب کند کنار گذاشته می‌شود، با خطا در `errors.log` و
یک اعلان کوتاه (toast)؛ هرگز Navigator را متوقف نمی‌کند.

## `nav plugin check`

پیش از هر انتشار اجرایش کنید؛ CI هم باید چنین کند.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

هر مشکل یک خط است: *error* برای چیزی که مانع بارگذاری یا فهرست شدن افزونه می‌شود، *warning* برای بقیه؛ وضعیت
خروج در صورت وجود خطا 1 است.

## آزمودن آن

[`navigator.testing`](../../reference/navigator/testing.md) به pytest نیازی ندارد.
[`Sandbox`](../../reference/navigator/testing.md#sandbox) همهٔ پوشه‌های XDG، تنظیمات، پایگاه داده و هوک‌ها را در
حالتی دورریختنی می‌گذارد، و [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) یک Navigator روی یک
پایانهٔ ساختگی می‌سازد که افزونه با بارگذار واقعی در آن بارگذاری شده است. `run_app` افزونه را آغاز می‌کند و در پایان
متوقفش می‌کند.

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

همین، روی افزونهٔ نمونه اجرا شده: F8 روی یک فایل محافظت‌شده پذیرفته نمی‌شود، و فایل می‌ماند.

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

[آزمون‌ها](16-testing.md) `run_app`، `Until` و دیگر انتظارها را شرح می‌دهد.

## انتشار

wheel را بسازید (`python -m build`)، آن را روی PyPI یا یک انتشار GitHub منتشر کنید، و یک pull request باز کنید که
`plugin-index/entries/<id>.toml` را بیفزاید؛ آنگاه `nav plugin install <id>` آن را پیدا می‌کند. گام‌ها در
[PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) آمده‌اند.
