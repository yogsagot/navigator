<!-- source: f02053352a6d -->
# टेस्टिंग

Navigator के टेस्ट असली ऐप्लिकेशन को बिना स्क्रीन के (headless) चलाते हैं: एक फ़ेक टर्मिनल वह रिकॉर्ड करता है जो पेंट होता, और इवेंट टाइप किए जाने के बजाय लूप में पोस्ट किए जाते हैं। यहाँ की हर चीज़ [`navigator.testing`](../../reference/navigator/testing.md) में है, जिसे `tests/conftest.py` फिर से एक्सपोर्ट करता है और प्लगइन सीधे इम्पोर्ट करते हैं।

## टेस्ट चलाना

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` परिणाम कुछ भी हो, 0 के साथ समाप्त होता है: सारांश पंक्ति पढ़ें।

## बिना स्क्रीन का Navigator

`Navigator` को [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) के साथ बनाएँ और उसे क्रियाओं (actions) की सूची के साथ [`run_app()`](../../reference/navigator/testing.md#run_app) को सौंपें। `run_app` लूप शुरू करता है, क्रियाओं को क्रम से लागू करता है, फिर ऐप्लिकेशन से बाहर निकलकर लौटता है।

<!-- test -->
```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, Until, run_app

files = Path("listing").resolve()
files.mkdir()
for name in ("a.txt", "b.txt", "c.txt"):
    (files / name).write_text(name)

with Sandbox(Path("home").resolve()):        # settings, database, XDG dirs: all throwaway
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    seen = {}
    run_app(app, [
        Until(lambda a: a.manager.left.items),  # the directory is read
        KeyEvent("end"),
        KeyEvent("insert"),                     # tag it
        lambda a: seen.update(cursor=a.manager.left.selected.name, marked=a.manager.left.marked),
    ])

assert seen == {"cursor": "c.txt", "marked": frozenset({"c.txt"})}
assert not app.is_running and app.terminal.frames
```

Navigator के अपने टेस्ट सूट के भीतर `tests/conftest.py` के autouse फ़िक्स्चर पहले से वही करते हैं जो `Sandbox` करता है (एक खाली `:memory:` डेटाबेस, डिफ़ॉल्ट सेटिंग्स, `tmp_path` के अंतर्गत XDG निर्देशिकाएँ, कोई हुक सब्सक्राइबर नहीं), इसलिए वहाँ टेस्ट केवल ऐप बनाता है:

```python
from conftest import LISTED, FakeTerminal, run_app
from navkit.events import KeyEvent
from navigator.__main__ import Navigator


def test_ctrl_h_hides_dot_files(tmp_path):
    (tmp_path / ".hidden").write_text("x")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24))
    seen = []
    run_app(app, [KeyEvent("h", ctrl=True), LISTED,
                  lambda a: seen.extend(entry.name for entry in a.manager.left.items)])
    assert ".hidden" not in seen
```

## क्रियाएँ

हर क्रिया इनमें से एक है:

| क्रिया | `run_app` क्या करता है |
|---|---|
| एक `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | उसे पोस्ट करता है, फिर तब तक प्रतीक्षा करता है जब तक वह हैंडल और पेंट न हो जाए |
| ऐप लेने वाला callable | उसे लूप पर कॉल करता है, फिर उसी तरह प्रतीक्षा करता है |
| एक [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | तब तक प्रतीक्षा करता है जब तक `predicate(app)` सही न हो; टाइमआउट के बाद टेस्ट विफल करता है |

कुंजियों के नाम कुंजी तालिकाओं जैसे होते हैं: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`। टाइप किए गए अक्षर को उसका पाठ चाहिए: `KeyEvent("n", "n")`।

एक callable से पोस्ट किए गए इवेंट एक ही बैच में आते हैं, और "हर बैच पर एक फ़्रेम" इसी तरह टेस्ट होता है। किसी क्रिया में एक्सेप्शन टेस्ट को उसी एक्सेप्शन के साथ विफल करता है। `run_app` वह लौटाता है जो `app.exit(result)` को दिया गया था।

## थ्रेड पर काम की प्रतीक्षा

`run_app` पोस्ट किए गए इवेंटों की प्रतीक्षा करता है, उस काम की नहीं जिसे कोई इवेंट केवल शुरू करता है: फ़ाइल पढ़ना, कॉपी, किसी हैंडलर द्वारा स्पॉन किया गया संवाद बॉक्स। परिणाम की प्रतीक्षा `Until` से करें, अनुमान से चुनी गई खाली स्टेप्स की संख्या से कभी नहीं।

```python
from navigator.testing import IDLE, LISTED, Until

run_app(app, [
    KeyEvent("f7"),
    Until(lambda a: a.modal is not None),          # a box a handler spawned is up
    PasteEvent("reports"),
    KeyEvent("enter"),
    Until(lambda a: (place / "reports").is_dir()), # the result itself
    IDLE,                                          # every spawned task finished (a save, a copy)
    lambda a: a.manager.left.reload(),
    LISTED,                                        # no panel has a directory read in flight
    lambda a: seen.extend(e.name for e in a.manager.left.items),
])
```

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn` द्वारा शुरू किया गया हर टास्क समाप्त हो चुका है। खुले छोड़े गए संवाद बॉक्स के लिए नहीं, जो अपने-आप कभी समाप्त नहीं होता।
- [`LISTED`](../../reference/navigator/testing.md#listed): हर पैनल की सूची आ चुकी है। पैनल को कहीं ले जाने, उसे फिर से सॉर्ट करने या खोज से भरने के बाद इसे उपयोग करें।
- `app.modal` सबसे ऊपर का संवाद बॉक्स है, या None।

## लूप स्वयं चलाना

ऐप के साथ लंबी बातचीत के लिए `run_async()` को अपने कोरूटीन में चलाएँ और [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) और [`handled()`](../../reference/navigator/testing.md#handled) से प्रतीक्षा करें:

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.events import KeyEvent, PasteEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, started, wait_until

files = Path("made").resolve()
files.mkdir()


async def main() -> None:
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    task = asyncio.create_task(app.run_async())
    await started(app, app.manager.left)           # running, painted, the panel listed
    try:
        app.post_event(KeyEvent("f7"))             # Make directory
        await wait_until(lambda: app.modal is not None)
        app.post_event(PasteEvent("reports"))
        app.post_event(KeyEvent("enter"))
        await wait_until(lambda: "reports" in [entry.name for entry in app.manager.left.items])
    finally:
        app.exit()
        await task


with Sandbox(Path("home").resolve()):
    asyncio.run(main())

assert (files / "reports").is_dir()
```

`handled(app)` तब तक प्रतीक्षा करता है जब तक हर पोस्ट किया गया इवेंट हैंडल और पेंट न हो जाए: जब किसी कुंजी से ऐसा कुछ नहीं बदलना चाहिए जो दिखे, तब इसी की प्रतीक्षा करें।

## विजेट या मॉडल का सीधे टेस्ट करना

चलते लूप के बिना रिएक्टिव इफ़ेक्ट की कतार को कोई खाली नहीं करता। जो टेस्ट विजेट के मॉडल को सीधे बदलता है, वह कार्य करने और assert करने के बीच [`settle()`](../../reference/navigator/testing.md#settle) कॉल करता है, जैसे लूप बैचों के बीच करता:

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Counter:
    value = reactive(0)


counter = Counter()
seen = []
effect(counter, lambda c: seen.append(c.value))   # runs once now

counter.value = 1
assert seen == [0]                                 # queued, not run yet
settle()
assert seen == [0, 1]
```

विजेट के इफ़ेक्ट `mounted()` में शुरू होते हैं, इसलिए उसे पहले किसी जीवित ट्री में होना चाहिए: उसे फ़ेक टर्मिनल पर एक `Application` का रूट बनाएँ।

<!-- test -->
```python
from pathlib import Path

from navkit.application import Application
from navigator.lib.appearance.scheme import default_scheme
from navigator.testing import FakeTerminal, Sandbox, settle
from navigator.widgets.manager.panel.panel import Panel

files = Path("panel").resolve()
(files / "sub").mkdir(parents=True)
(files / "a.txt").write_text("a")

with Sandbox(Path("home").resolve()):
    panel = Panel(files, width=40, height=12)
    panel.stylesheet = default_scheme()
    Application(panel, terminal=FakeTerminal(40, 12))   # mounted: its effects run
    settle()
    assert [entry.name for entry in panel.items] == ["..", "sub", "a.txt"]

    panel.cursor = 99
    settle()                                            # the panel clamps it in an effect
    assert panel.selected.name == "a.txt"
```

`run_app` से गुज़रने वाले टेस्टों को कभी `settle()` की ज़रूरत नहीं होती। किसी एक async हैंडलर को सीधे कॉल करने के लिए `awaited(coro)` उसे पूरा होने तक चलाता है।

## फ़्रेम या रेंडर

`FakeTerminal.frames` को हर उस फ़्लश पर एक प्रविष्टि मिलती है जिसने कुछ लिखा; `FakeTerminal.painted` उन सबको जोड़कर है। विजेट की अपनी रेंडर गिनती पेंट पासों की संख्या है। जो पास कोई सेल नहीं बदलता वह कुछ नहीं लिखता, इसलिए दोनों अलग होते हैं: उसी पर assert करें जो आपका आशय है।

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Pad(Widget):
    renders = 0

    async def on_key(self, event) -> bool:
        self.invalidate()                 # asks for a repaint that paints the same cells
        return True

    def render(self, surface) -> None:
        self.renders += 1
        surface.fill(0, 0, self.width, self.height, "#", self.style)


def burst(app) -> None:
    for key in "abc":                     # three events, one batch
        app.post_event(KeyEvent(key, key))


terminal = FakeTerminal(20, 5)
pad = Pad()
run_app(Application(pad, terminal=terminal), [KeyEvent("x", "x"), burst])

assert pad.renders == 3                   # the first paint, after "x", after the batch
assert len(terminal.frames) == 1          # only the first changed anything
assert "#" in terminal.painted
```

`FakeTerminal` यह भी रिकॉर्ड करता है कि ऐप्लिकेशन टर्मिनल से क्या माँगता है: `bells`, `clipboard`, `notifications`, `title`।

## टेस्ट में डेटाबेस

हर टेस्ट को एक खाली `:memory:` डेटाबेस मिलता है (`_fresh_database` फ़िक्स्चर; `Sandbox` भी यही करता है)। मॉडल ऐप्लिकेशन की तरह ही, अपनी क्लास के ज़रिए उपयोग होते हैं:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

टेस्ट जो कुछ लिखता है, वह `~/.local/state/navigator/navigator.db` तक नहीं पहुँचता; केवल `main()` कोई फ़ाइल खोलता है।

## रेस कंडीशन पकड़ना

दो एनवायरनमेंट वेरिएबल थ्रेड की टाइमिंग को प्रतिकूल बना देते हैं, ताकि किस्मत पर निर्भर टेस्ट सौ में एक बार के बजाय हर बार विफल हो:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` थ्रेड पूल में भेजी गई हर चीज़ (`asyncio.to_thread`, `Background`) और navkit, navml या Navigator के हर थ्रेड को विलंबित करता है। ऐसा टेस्ट लिखने के बाद इसे चलाएँ जो कुछ भी खोलता, पढ़ता, सहेजता या सूचीबद्ध करता है।
- `NAVIGATOR_SLOW_SCANS=1` पैनलों के निर्देशिका स्कैन भी जोड़ता है। जो टेस्ट केवल इसी के साथ विफल होता है, उसे एक `LISTED` चाहिए।

## असली टर्मिनल पर

फ़ेक टर्मिनल जो नहीं दिखा सकता (raw मोड, वास्तव में भेजे गए एस्केप कोड, `SIGWINCH`), उसका टेस्ट `python -m navigator` को pty पर चलाकर होता है। `tests/test_pty_end_to_end.py` यही करता है और तब तक छोड़ दिया जाता है जब तक माँगा न जाए:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

तरीका: pty पर fork करें, उसका आकार सेट करें, कुंजी बाइट लिखें, जो लौटे उसे पढ़कर `pyte` को दें।

```python
import fcntl
import os
import pty
import struct
import sys
import termios

pid, fd = pty.fork()
if pid == 0:                                       # the child: the pty is its tty
    os.execvp(sys.executable, [sys.executable, "-m", "navigator", "--database", "/tmp/t.db",
                               "--config", "/tmp/t.ini", "--on-error", "crash"])
fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", 30, 100, 0, 0))  # rows, columns
os.write(fd, b"\x1bx")                             # Alt+X
output = os.read(fd, 65536)                        # what it painted
```

चाइल्ड प्रोसेस को उसका अपना `--database` और `--config` दें, और ऐसा एनवायरनमेंट जिसके `HOME` और `XDG_*` किसी अस्थायी निर्देशिका की ओर इशारा करें, ताकि वह आपकी किसी चीज़ को न छुए।
