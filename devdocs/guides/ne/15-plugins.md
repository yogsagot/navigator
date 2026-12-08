<!-- source: e62469c39342 -->
# प्लगइन लेख्ने

प्लगइन `plugin.toml` भएको Python प्याकेज हो, जुन Navigator सुरु हुँदा लोड हुन्छ। यो पृष्ठले शून्यबाट सुरु गरेर टेस्ट गरिएको आदेशसम्म एउटा प्लगइन बनाउँछ; प्लगइनले के-के दर्ता गर्न सक्छ भन्ने पूर्ण सन्दर्भ [PLUGINS.md](../../../PLUGINS.md) हो, र [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) र [`plugins/git`](../../../plugins/git/README.md) काम गर्ने उदाहरणहरू हुन्।

## ढाँचाबाट सुरु गर्नुहोस्

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

चेकआउटबाट, `nav` भनेको `./venv/bin/python -m navigator` हो। यसले लेख्ने प्रोजेक्ट:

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

Navigator ले प्लगइन इम्पोर्ट नगरी यसलाई पढ्छ, त्यसैले असक्षम वा नमिल्ने प्लगइन कहिल्यै चल्दैन।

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

## प्लगइन क्लास

`entry` ले [`Plugin`](../../reference/navigator/plugin.md#plugin) सबक्लासको नाम दिन्छ। तीनवटै मेथड ऐच्छिक हुन्:

- `register()` सुरुमा, कुनै पनि स्क्रिनअघि चल्छ: हुकहरूमा सब्स्क्राइब गर्नुहोस्, आदेश र विन्डोका प्रकारहरू दर्ता गर्नुहोस्।
- `start(app)` डेस्कटप पेन्ट भएपछि एक पटक चल्छ: मेनु प्रविष्टि र कुञ्जीहरू थप्नुहोस्।
- `stop(app)` बाहिर निस्कने बेला चल्छ।

`self.host` (एउटा [`Host`](../../reference/navigator/lib/plugins/README.md#host)) मार्फत गरिएका सबै कुरा प्लगइन रोकिँदा वा असफल हुँदा उल्टाइन्छन्, त्यसैले `stop` सँग विरलै काम हुन्छ।

सेटिङ, मेनु प्रविष्टि र कुञ्जीमा आदेश, र मेटाउने काम अस्वीकार गर्ने हुक भएको प्लगइन:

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

टिप्पणीहरू:

- `register_command` कुनै विजेटले ह्यान्डल नगर्ने आदेशका लागि हो; ह्यान्डलर `async def handler(app, command)` हो। कारणसहित धमिलो बनाउन `refusal=lambda app, command: "..."` दिनुहोस्।
- `register_keys` ले खाली कुञ्जीहरू मात्र भर्छ, र प्रयोगकर्ताका आफ्नै बाइन्डिङहरूले जित्छन्। जताततै काम गर्ने कुञ्जीका लागि `type(app)` मा बाइन्ड गर्नुहोस्, वा विजेट क्लास (`Manager`, `FileEditor`) मा, त्यहाँ मात्र काम गर्ने कुञ्जीका लागि।
- प्लगइनको स्वामित्वमा रहेको हरेक नाम `plugin_<id>` बाट सुरु हुन्छ: सेटिङ खण्ड, तालिका, स्टाइलसिट, विन्डोका प्रकार।
- हरेक क्याप्सनका लागि `navkit.i18n.tr` प्रयोग गर्नुहोस् र `locales/` मा क्याटलगहरू समावेश गर्नुहोस्।
- हुकहरू, तिनका पेलोड र कुनलाई भिटो गर्न सकिन्छ भन्ने कुरा [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) मा सूचीबद्ध छन्।

हरेक ह्यान्डलरले पालना गर्ने नियमहरू Navigator का आफ्नै हुन्: `async def` ह्यान्डलरहरू, लुपमा डिस्क वा नेटवर्क होइन (`asyncio.to_thread`), संवाद बाकस पर्खिएर होइन, `spawn` ले सुरु गरिन्छ।

## मार्कअप

प्लगइनमा `.nml` कम्पोनेन्टहरू हुन सक्छन् (ढाँचाको `hello_dialog/`)। प्लगइन लोड गर्दा Navigator ले कहिल्यै मार्कअप कम्पाइल गर्दैन, त्यसैले जेनेरेट गरिएका आधा भागहरू प्लगइनसँगै पठाइन्छन्:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## यसलाई लोड गर्ने

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator ले हेर्ने अरू ठाउँहरू: `navigator.ini` छेउको `plugins/` (हरेक प्लगइन प्याकेजको एउटा फोल्डर), `nav plugin install` ले `~/.local/share/navigator/plugins/` मा राखेका प्लगइनहरू, र `navigator.plugins` इन्ट्री पोइन्ट भएका इन्स्टल गरिएका प्याकेजहरू। इम्पोर्ट हुन नसक्ने वा एक्सेप्सन उठाउने प्लगइन छोडिन्छ, त्रुटि `errors.log` मा लेखिन्छ र टोस्ट देखिन्छ; यसले Navigator लाई कहिल्यै रोक्दैन।

## `nav plugin check`

हरेक रिलिजअघि यसलाई चलाउनुहोस्; CI ले पनि चलाउनुपर्छ।

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

हरेक समस्या एउटा लाइन हो: प्लगइनलाई लोड हुन वा सूचीमा आउन रोक्ने कुराका लागि *error*, बाँकीका लागि *warning*; त्रुटि भएमा एक्जिट स्ट्याटस 1 हुन्छ।

## यसलाई टेस्ट गर्ने

[`navigator.testing`](../../reference/navigator/testing.md) लाई pytest चाहिँदैन। [`Sandbox`](../../reference/navigator/testing.md#sandbox) ले हरेक XDG फोल्डर, सेटिङहरू, डाटाबेस र हुकहरूलाई फ्याँकिने अवस्थामा राख्छ, र [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) ले वास्तविक लोडरले प्लगइन लोड गरेको, नक्कली टर्मिनलमा चल्ने Navigator बनाउँछ। `run_app` ले प्लगइन सुरु गर्छ र अन्त्यमा रोक्छ।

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

उही कुरा, उदाहरण प्लगइनमा चलाइएको: सुरक्षित फाइलमा F8 अस्वीकार हुन्छ, र फाइल बाँकी रहन्छ।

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

[टेस्टिङ](16-testing.md) ले `run_app`, `Until` र अरू पर्खाइहरू समेट्छ।

## प्रकाशन

wheel बनाउनुहोस् (`python -m build`), यसलाई PyPI वा GitHub रिलिजमा प्रकाशित गर्नुहोस्, र `plugin-index/entries/<id>.toml` थप्ने पुल रिक्वेस्ट खोल्नुहोस्; त्यसपछि `nav plugin install <id>` ले यसलाई भेट्टाउँछ। चरणहरू [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) मा छन्।
