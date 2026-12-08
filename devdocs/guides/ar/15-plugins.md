<!-- source: e62469c39342 -->
# كتابة إضافة

الإضافة حزمة Python فيها `plugin.toml`، تُحمَّل عند بدء Navigator. تبني هذه الصفحة إضافة من لا شيء حتى أمر مختبَر؛ و[PLUGINS.md](../../../PLUGINS.md) هو المرجع الكامل لكل ما يمكن للإضافة تسجيله، و[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) و[`plugins/git`](../../../plugins/git/README.md) إضافتان عاملتان.

## ابدأ من الهيكل

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

عند العمل من نسخة المستودع، `nav` هو `./venv/bin/python -m navigator`. والمشروع الذي يكتبه:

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

يقرؤه Navigator دون استيراد الإضافة، فلا تعمل أبدا إضافة معطّلة أو غير متوافقة.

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

## صنف الإضافة

`entry` يسمّي صنفا فرعيا من [`Plugin`](../../reference/navigator/plugin.md#plugin). والتوابع الثلاثة كلها اختيارية:

- `register()` يعمل عند البدء، قبل أي شاشة: الاشتراك في الخطافات (hooks)، وتسجيل الأوامر وأنواع النوافذ.
- `start(app)` يعمل حالما يُرسم سطح المكتب: إضافة عناصر القوائم والمفاتيح.
- `stop(app)` يعمل عند الخروج.

كل ما يُفعل عبر `self.host` (وهو [`Host`](../../reference/navigator/lib/plugins/README.md#host)) يُلغى عندما تتوقف الإضافة أو تخفق، ولذلك قلّما يكون لـ `stop` عمل.

إضافة فيها إعداد، وأمر على عنصر قائمة ومفتاح، وخطاف يرفض الحذف:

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

ملاحظات:

- `register_command` لأمر لا يعالجه أي ويدجت؛ والمعالج `async def handler(app, command)`. مرّر `refusal=lambda app, command: "..."` لتجعله باهتا مع ذكر السبب.
- `register_keys` لا يملأ إلا المفاتيح الحرة، وروابط المستخدم نفسه لها الغلبة. اربط على `type(app)` لمفتاح يعمل في كل مكان، أو على صنف ويدجت (`Manager`، `FileEditor`) لمفتاح يعمل هناك.
- كل اسم تملكه الإضافة يبدأ بـ `plugin_<id>`: أقسام الإعدادات، والجداول، وأوراق الأنماط، وأنواع النوافذ.
- استعمل `navkit.i18n.tr` لكل تسمية، وأرفق الفهارس في `locales/`.
- الخطافات، وحمولاتها، وأيها يمكن رفضه، مذكورة في [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

القواعد التي يلتزمها كل معالج هي قواعد Navigator نفسها: معالجات `async def`، ولا قرص ولا شبكة على الحلقة (`asyncio.to_thread`)، والحوار يُبدأ بـ `spawn` بدلا من انتظاره.

## الترميز

قد تحمل الإضافة مكوّنات `.nml` (مثل `hello_dialog/` في الهيكل). لا يترجم Navigator الترميز أبدا عند تحميل إضافة، ولذلك تُشحن الأنصاف المولَّدة معها:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## تحميلها

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

أماكن أخرى يبحث فيها Navigator: `plugins/` بجانب `navigator.ini` (مجلد لكل حزمة إضافة)، والإضافات التي ثبّتها `nav plugin install` في `~/.local/share/navigator/plugins/`، والحزم المثبّتة التي لها نقطة دخول `navigator.plugins`. والإضافة التي يخفق استيرادها أو ترفع استثناء تُستبعد، ويُكتب الخطأ في `errors.log` ويظهر إشعار؛ ولا توقف Navigator أبدا.

## `nav plugin check`

شغّله قبل كل إصدار؛ وينبغي أن يشغّله CI أيضا.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

كل مشكلة سطر: *error* لما يمنع تحميل الإضافة أو إدراجها، و*warning* لما سوى ذلك؛ وحالة الخروج 1 عند وجود خطأ.

## اختبارها

[`navigator.testing`](../../reference/navigator/testing.md) لا يحتاج إلى pytest. [`Sandbox`](../../reference/navigator/testing.md#sandbox) يضع كل مجلدات XDG، والإعدادات، وقاعدة البيانات، والخطافات في حالة مؤقتة تُرمى بعد الاستعمال، و[`plugin_app()`](../../reference/navigator/testing.md#plugin_app) يبني Navigator على طرفية وهمية والإضافة محمّلة بالمحمِّل الحقيقي. و`run_app` يشغّل الإضافة ويوقفها في النهاية.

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

الشيء نفسه، مُشغّلا على الإضافة المثال: يُرفض F8 على ملف محمي، ويبقى الملف.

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

يغطي دليل [الاختبار](16-testing.md) كلا من `run_app` و`Until` وسائر طرق الانتظار.

## النشر

ابنِ الـ wheel (`python -m build`)، وانشره على PyPI أو في إصدار على GitHub، وافتح طلب سحب (pull request) يضيف `plugin-index/entries/<id>.toml`؛ وعندها يجده `nav plugin install <id>`. والخطوات في [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
