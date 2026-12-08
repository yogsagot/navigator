<!-- source: e62469c39342 -->
# प्लगइन लिखना

प्लगइन एक Python पैकेज है जिसमें `plugin.toml` होता है, और जो Navigator के शुरू होने पर लोड होता है। यह पृष्ठ शून्य से एक टेस्ट किए गए कमांड तक एक प्लगइन बनाता है; [PLUGINS.md](../../../PLUGINS.md) इसका पूरा संदर्भ है कि प्लगइन क्या-क्या रजिस्टर कर सकता है, और [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) तथा [`plugins/git`](../../../plugins/git/README.md) काम करते हुए उदाहरण हैं।

## ढाँचे (skeleton) से शुरू करें

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

रिपॉज़िटरी की चेकआउट प्रति में `nav` का अर्थ `./venv/bin/python -m navigator` है। यह जो प्रोजेक्ट लिखता है:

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

Navigator इसे प्लगइन को इम्पोर्ट किए बिना पढ़ता है, इसलिए निष्क्रिय या असंगत प्लगइन कभी नहीं चलता।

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

`entry` एक [`Plugin`](../../reference/navigator/plugin.md#plugin) सबक्लास का नाम देता है। तीनों मेथड वैकल्पिक हैं:

- `register()` शुरुआत में, किसी भी स्क्रीन से पहले चलता है: हुक की सदस्यता लें, कमांड और विंडो प्रकार रजिस्टर करें।
- `start(app)` डेस्कटॉप पेंट हो जाने के बाद एक बार चलता है: मेनू आइटम और कुंजियाँ जोड़ें।
- `stop(app)` बाहर निकलते समय चलता है।

`self.host` (एक [`Host`](../../reference/navigator/lib/plugins/README.md#host)) के ज़रिए किया गया सब कुछ प्लगइन के रुकने या विफल होने पर पलट दिया जाता है, इसलिए `stop` के पास शायद ही कभी कोई काम होता है।

एक प्लगइन जिसमें एक सेटिंग है, मेनू आइटम और कुंजी पर एक कमांड है, और एक हुक है जो मिटाने से मना करता है:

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

टिप्पणियाँ:

- `register_command` उस कमांड के लिए है जिसे कोई विजेट हैंडल नहीं करता; हैंडलर `async def handler(app, command)` है। कारण सहित उसे धूसर करने के लिए `refusal=lambda app, command: "..."` दें।
- `register_keys` केवल खाली कुंजियाँ भरता है, और उपयोगकर्ता की अपनी बाइंडिंग मान्य रहती हैं। हर जगह काम करने वाली कुंजी के लिए `type(app)` पर बाइंड करें, या किसी विजेट क्लास (`Manager`, `FileEditor`) पर, उस कुंजी के लिए जो वहीं काम करे।
- प्लगइन के स्वामित्व वाला हर नाम `plugin_<id>` से शुरू होता है: सेटिंग्स सेक्शन, टेबल, स्टाइलशीट, विंडो प्रकार।
- हर कैप्शन के लिए `navkit.i18n.tr` उपयोग करें और `locales/` में कैटलॉग साथ भेजें।
- हुक, उनके payload और उनमें से कौन वीटो किए जा सकते हैं, ये [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) में सूचीबद्ध हैं।

हर हैंडलर जिन नियमों का पालन करता है, वे Navigator के अपने हैं: `async def` हैंडलर, लूप पर कोई डिस्क या नेटवर्क नहीं (`asyncio.to_thread`), संवाद बॉक्स `spawn` से शुरू किया जाता है, उसकी await नहीं की जाती।

## मार्कअप

प्लगइन में `.nml` कंपोनेंट हो सकते हैं (ढाँचे का `hello_dialog/`)। प्लगइन लोड करते समय Navigator कभी मार्कअप कंपाइल नहीं करता, इसलिए जनरेट किए गए आधे भाग उसके साथ भेजे जाते हैं:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## इसे लोड करना

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

अन्य स्थान जहाँ Navigator देखता है: `navigator.ini` के बगल में `plugins/` (हर प्लगइन पैकेज के लिए एक निर्देशिका), वे प्लगइन जिन्हें `nav plugin install` ने `~/.local/share/navigator/plugins/` में रखा, और `navigator.plugins` एंट्री पॉइंट वाले इंस्टॉल किए गए पैकेज। जो प्लगइन इम्पोर्ट होने में विफल हो या एक्सेप्शन उठाए, उसे छोड़ दिया जाता है, त्रुटि `errors.log` में और एक टोस्ट के साथ; वह Navigator को कभी नहीं रोकता।

## `nav plugin check`

इसे हर रिलीज़ से पहले चलाएँ; CI को भी चलाना चाहिए।

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

हर समस्या एक पंक्ति है: *error* उसके लिए जो प्लगइन को लोड होने या सूची में आने से रोकता है, *warning* बाकी के लिए; किसी error पर एक्ज़िट स्टेटस 1 होता है।

## इसका टेस्ट करना

[`navigator.testing`](../../reference/navigator/testing.md) को pytest की ज़रूरत नहीं है। [`Sandbox`](../../reference/navigator/testing.md#sandbox) हर XDG निर्देशिका, सेटिंग्स, डेटाबेस और हुक को फेंकी जा सकने वाली स्थिति में रखता है, और [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) फ़ेक टर्मिनल पर एक Navigator बनाता है जिसमें प्लगइन असली लोडर से लोड होता है। `run_app` प्लगइन को शुरू करता है और अंत में रोकता है।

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

वही, उदाहरण प्लगइन पर चलाया गया: सुरक्षित फ़ाइल पर F8 अस्वीकार होता है, और फ़ाइल बनी रहती है।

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

[टेस्टिंग](16-testing.md) `run_app`, `Until` और अन्य प्रतीक्षाओं को कवर करता है।

## प्रकाशित करना

व्हील बनाएँ (`python -m build`), उसे PyPI या GitHub रिलीज़ पर प्रकाशित करें, और `plugin-index/entries/<id>.toml` जोड़ने वाला पुल रिक्वेस्ट खोलें; तब `nav plugin install <id>` उसे ढूँढ लेता है। चरण [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) में हैं।
