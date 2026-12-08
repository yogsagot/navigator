<!-- source: e62469c39342 -->
# প্লাগইন লেখা

একটি প্লাগইন হলো একটি `plugin.toml` সহ একটি Python প্যাকেজ, যা Navigator চালু হওয়ার সময় লোড হয়। এই পাতা শূন্য থেকে একটি টেস্ট করা কমান্ড পর্যন্ত একটি প্লাগইন তৈরি করে; একটি প্লাগইন কী কী রেজিস্টার করতে পারে তার পূর্ণ রেফারেন্স হলো [PLUGINS.md](../../../PLUGINS.md), এবং [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) ও [`plugins/git`](../../../plugins/git/README.md) চালু অবস্থার উদাহরণ।

## কাঠামো থেকে শুরু করুন

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

একটি চেকআউট থেকে, `nav` হলো `./venv/bin/python -m navigator`। এটি যে প্রজেক্ট লেখে:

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

Navigator প্লাগইনটি ইমপোর্ট না করেই এটি পড়ে, তাই নিষ্ক্রিয় বা অসামঞ্জস্যপূর্ণ প্লাগইন কখনো চলে না।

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

## প্লাগইন ক্লাস

`entry` একটি [`Plugin`](../../reference/navigator/plugin.md#plugin) সাবক্লাসের নাম দেয়। তিনটি মেথডই ঐচ্ছিক:

- `register()` চালু হওয়ার সময়, কোনো স্ক্রিনের আগে চলে: হুকে সাবস্ক্রাইব করুন, কমান্ড ও উইন্ডোর ধরন রেজিস্টার করুন।
- `start(app)` ডেস্কটপ আঁকা হয়ে গেলে একবার চলে: মেনু আইটেম ও কী যোগ করুন।
- `stop(app)` বেরিয়ে যাওয়ার পথে চলে।

`self.host` (একটি [`Host`](../../reference/navigator/lib/plugins/README.md#host)) দিয়ে করা সব কিছু প্লাগইন থামলে বা ব্যর্থ হলে উল্টে দেওয়া হয়, তাই `stop`-এর করার মতো কাজ কদাচিৎ থাকে।

একটি সেটিং, একটি মেনু আইটেম ও একটি কী-তে একটি কমান্ড, এবং মুছে ফেলা প্রত্যাখ্যান করে এমন একটি হুক সহ একটি প্লাগইন:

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

টীকা:

- `register_command` এমন কমান্ডের জন্য যাকে কোনো উইজেট হ্যান্ডল করে না; হ্যান্ডলারটি `async def handler(app, command)`। একটি কারণ দেখিয়ে এটি ধূসর করতে `refusal=lambda app, command: "..."` দিন।
- `register_keys` কেবল খালি কীগুলো পূরণ করে, এবং ব্যবহারকারীর নিজের বাইন্ডিং জেতে। সব জায়গায় কাজ করে এমন কী-র জন্য `type(app)`-এ বাইন্ড করুন, অথবা কোনো উইজেট ক্লাসে (`Manager`, `FileEditor`) যেখানে কী-টি কেবল সেখানেই কাজ করে।
- প্লাগইনের নিজের প্রতিটি নাম `plugin_<id>` দিয়ে শুরু হয়: সেটিংসের সেকশন, টেবিল, স্টাইলশিট, উইন্ডোর ধরন।
- প্রতিটি ক্যাপশনের জন্য `navkit.i18n.tr` ব্যবহার করুন এবং `locales/`-এ ক্যাটালগ সাথে দিন।
- হুক, তাদের পেলোড এবং কোনগুলোতে ভেটো দেওয়া যায় তার তালিকা আছে [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens)-এ।

প্রতিটি হ্যান্ডলার যে নিয়মগুলো মানে সেগুলো Navigator-এর নিজস্ব: `async def` হ্যান্ডলার, লুপে কোনো ডিস্ক বা নেটওয়ার্ক নয় (`asyncio.to_thread`), ডায়ালগ `spawn` দিয়ে শুরু করা, await করা নয়।

## মার্কআপ

একটি প্লাগইনে `.nml` কম্পোনেন্ট থাকতে পারে (কাঠামোর `hello_dialog/`)। Navigator প্লাগইন লোড করার সময় কখনো মার্কআপ কম্পাইল করে না, তাই জেনারেট করা অংশগুলো প্লাগইনের সাথেই দেওয়া হয়:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## এটি লোড করা

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator আর যেখানে খোঁজে: `navigator.ini`-এর পাশে `plugins/` (প্রতিটি প্লাগইন প্যাকেজের জন্য একটি ডিরেক্টরি), `nav plugin install` যে প্লাগইনগুলো `~/.local/share/navigator/plugins/`-এ রাখে, এবং `navigator.plugins` এন্ট্রি পয়েন্ট সহ ইনস্টল করা প্যাকেজ। যে প্লাগইন ইমপোর্ট হতে ব্যর্থ হয় বা exception তোলে, সেটি বাদ পড়ে, ত্রুটিটি `errors.log`-এ যায় এবং একটি টোস্ট দেখায়; এটি কখনো Navigator-কে থামায় না।

## `nav plugin check`

প্রতিটি রিলিজের আগে এটি চালান; CI-ও চালানো উচিত।

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

প্রতিটি সমস্যা একটি লাইন: যা প্লাগইনকে লোড হতে বা তালিকাভুক্ত হতে বাধা দেয় তার জন্য *error*, বাকিগুলোর জন্য *warning*; error থাকলে exit status হয় 1।

## টেস্ট করা

[`navigator.testing`](../../reference/navigator/testing.md)-এর pytest লাগে না। [`Sandbox`](../../reference/navigator/testing.md#sandbox) প্রতিটি XDG ডিরেক্টরি, সেটিংস, ডেটাবেস ও হুকগুলোকে একটি ফেলে দেওয়ার মতো অবস্থায় রাখে, এবং [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) একটি নকল টার্মিনালে একটি Navigator তৈরি করে, যাতে প্লাগইনটি আসল লোডার দিয়ে লোড করা থাকে। `run_app` প্লাগইনটি চালু করে এবং শেষে থামায়।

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

একই জিনিস, উদাহরণ প্লাগইনের উপর চালানো: সুরক্ষিত ফাইলে F8 প্রত্যাখ্যাত হয়, এবং ফাইলটি থেকে যায়।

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

[টেস্টিং](16-testing.md) `run_app`, `Until` ও অন্য অপেক্ষাগুলো নিয়ে আলোচনা করে।

## প্রকাশ করা

হুইল তৈরি করুন (`python -m build`), সেটি PyPI-তে বা একটি GitHub রিলিজে প্রকাশ করুন, এবং `plugin-index/entries/<id>.toml` যোগ করে একটি pull request খুলুন; তারপর `nav plugin install <id>` এটি খুঁজে পায়। ধাপগুলো আছে [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin)-এ।
