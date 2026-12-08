<!-- source: f02053352a6d -->
# टेस्टिङ

Navigator का टेस्टहरूले वास्तविक एप्लिकेसनलाई स्क्रिनबिना (headless) चलाउँछन्: नक्कली टर्मिनलले के पेन्ट हुन्थ्यो भन्ने रेकर्ड गर्छ, र इभेन्टहरू टाइप गरिनुको सट्टा लुपमा पोस्ट गरिन्छन्। यहाँका सबै कुरा [`navigator.testing`](../../reference/navigator/testing.md) मा छन्, जसलाई `tests/conftest.py` ले फेरि एक्सपोर्ट गर्छ र प्लगइनहरूले सिधै इम्पोर्ट गर्छन्।

## टेस्टहरू चलाउने

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` नतिजा जे भए पनि 0 मा एक्जिट हुन्छ: सारांश लाइन पढ्नुहोस्।

## स्क्रिनबिनाको Navigator

[`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) सँग `Navigator` बनाउनुहोस् र कार्यहरूको सूचीसहित यसलाई [`run_app()`](../../reference/navigator/testing.md#run_app) लाई दिनुहोस्। `run_app` ले लुप सुरु गर्छ, कार्यहरू क्रमैसँग लागू गर्छ, त्यसपछि एप्लिकेसनबाट निस्कन्छ र फर्किन्छ।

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

Navigator को आफ्नै टेस्ट सुइटभित्र `tests/conftest.py` का autouse फिक्स्चरहरूले `Sandbox` ले गर्ने काम पहिल्यै गर्छन् (खाली `:memory:` डाटाबेस, पूर्वनिर्धारित सेटिङहरू, `tmp_path` अन्तर्गत XDG फोल्डरहरू, कुनै हुक सब्स्क्राइबर छैन), त्यसैले त्यहाँको टेस्टले एप मात्र बनाउँछ:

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

## कार्यहरू

हरेक कार्य यीमध्ये एउटा हो:

| कार्य | `run_app` ले के गर्छ |
|---|---|
| एउटा `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | यसलाई पोस्ट गर्छ, त्यसपछि यो ह्यान्डल र पेन्ट नभएसम्म पर्खन्छ |
| एप लिने कलेबल | यसलाई लुपमा कल गर्छ, त्यसपछि उसैगरी पर्खन्छ |
| एउटा [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)` सत्य नभएसम्म पर्खन्छ; टाइमआउटपछि टेस्ट असफल बनाउँछ |

कुञ्जीहरूको नाम कुञ्जी तालिकामा जस्तै दिइन्छ: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`। टाइप गरिएको वर्णलाई यसको पाठ चाहिन्छ: `KeyEvent("n", "n")`।

एउटै कलेबलबाट पोस्ट गरिएका इभेन्टहरू एउटै ब्याचमा पर्छन्, जसले गर्दा "एउटा ब्याचमा एउटा फ्रेम" टेस्ट गरिन्छ। कार्यमा आएको एक्सेप्सनले त्यही एक्सेप्सनसहित टेस्ट असफल बनाउँछ। `run_app` ले `app.exit(result)` लाई जे दिइएको थियो त्यही फर्काउँछ।

## थ्रेडमा भइरहेको कामको पर्खाइ

`run_app` ले पोस्ट गरिएका इभेन्टहरू पर्खन्छ, इभेन्टले सुरु मात्र गरेको काम होइन: फाइल पढाइ, प्रतिलिपि, ह्यान्डलरले सुरु गरेको संवाद बाकस। नतिजालाई `Until` ले पर्खनुहोस्, कहिल्यै अनुमानित सङ्ख्याका खाली चरणहरूले होइन।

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn` ले सुरु गरेका सबै टास्क सकिएका छन्। खुला छोडिएको संवाद बाकसका लागि होइन, जुन आफैँ कहिल्यै सकिँदैन।
- [`LISTED`](../../reference/navigator/testing.md#listed): हरेक प्यानलको सूची आइपुगेको छ। प्यानल सारेपछि, यसलाई फेरि क्रमबद्ध गरेपछि वा खोजीले भरेपछि यसलाई प्रयोग गर्नुहोस्।
- `app.modal` माथिको संवाद बाकस हो, वा None।

## लुपलाई आफैँ चलाउने

एपसँग लामो कुराकानीका लागि, `run_async()` लाई आफ्नै कोरुटिनमा चलाउनुहोस् र [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) र [`handled()`](../../reference/navigator/testing.md#handled) ले पर्खनुहोस्:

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

`handled(app)` ले पोस्ट गरिएका सबै इभेन्ट ह्यान्डल र पेन्ट नभएसम्म पर्खन्छ: कुञ्जीले देखिने केही पनि नबदल्नुपर्ने अवस्थामा यही पर्खनुपर्छ।

## विजेट वा मोडेललाई सिधै टेस्ट गर्ने

चलिरहेको लुपबिना रियाक्टिभ इफेक्टहरूको लाइन कसैले खाली गर्दैन। विजेटको मोडेल सिधै बदल्ने टेस्टले काम गर्ने र assert गर्ने बीचमा [`settle()`](../../reference/navigator/testing.md#settle) कल गर्छ, जसरी लुपले ब्याचहरूबीच गर्थ्यो:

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

विजेटका इफेक्टहरू `mounted()` मा सुरु हुन्छन्, त्यसैले यो पहिले जीवित ट्रीमा हुनुपर्छ: यसलाई नक्कली टर्मिनलमा `Application` को मूल बनाउनुहोस्।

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

`run_app` मार्फत जाने टेस्टहरूलाई कहिल्यै `settle()` चाहिँदैन। एउटा async ह्यान्डलरलाई सिधै कल गर्न, `awaited(coro)` ले यसलाई सकिने गरी चलाउँछ।

## फ्रेम वा रेन्डर

`FakeTerminal.frames` ले केही लेखेको हरेक फ्लशका लागि एउटा प्रविष्टि पाउँछ; `FakeTerminal.painted` ती सबै जोडिएको रूप हो। विजेटको आफ्नै रेन्डर गन्ती पेन्ट पासहरूको सङ्ख्या हो। कुनै सेल नबदल्ने पासले केही लेख्दैन, त्यसैले दुई फरक हुन्छन्: तपाईंले जुन भन्न खोज्नुभएको हो त्यसैमा assert गर्नुहोस्।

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

`FakeTerminal` ले एप्लिकेसनले टर्मिनलसँग माग्ने कुराहरू पनि रेकर्ड गर्छ: `bells`, `clipboard`, `notifications`, `title`।

## टेस्टमा डाटाबेस

हरेक टेस्टले खाली `:memory:` डाटाबेस पाउँछ (`_fresh_database` फिक्स्चर; `Sandbox` ले पनि त्यही गर्छ)। मोडेलहरू एप्लिकेसनमा जस्तै, तिनको क्लास मार्फत प्रयोग गरिन्छन्:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

टेस्टले लेखेको केही पनि `~/.local/state/navigator/navigator.db` मा पुग्दैन; `main()` ले मात्र फाइल खोल्छ।

## रेस कन्डिसन पत्ता लगाउने

दुई इन्भाइरनमेन्ट भेरिएबलले थ्रेडको समयलाई प्रतिकूल बनाउँछन्, ताकि भाग्यमा भर पर्ने टेस्ट सय पटकमा एक पटक होइन, हरेक पटक असफल होस्:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` ले थ्रेड पूलमा पठाइने सबै कुरा (`asyncio.to_thread`, `Background`) र navkit, navml वा Navigator का हरेक थ्रेडलाई ढिलो बनाउँछ। केही खोल्ने, पढ्ने, बचत गर्ने वा सूचीबद्ध गर्ने टेस्ट लेखेपछि यसलाई चलाउनुहोस्।
- `NAVIGATOR_SLOW_SCANS=1` ले प्यानलहरूको फोल्डर स्क्यान पनि थप्छ। यससँग मात्र असफल हुने टेस्टलाई `LISTED` चाहिन्छ।

## वास्तविक टर्मिनलमा

नक्कली टर्मिनलले देखाउन नसक्ने कुरा (raw मोड, वास्तवमा पठाइएका एस्केप कोडहरू, `SIGWINCH`) pty मा `python -m navigator` चलाएर टेस्ट गरिन्छ। `tests/test_pty_end_to_end.py` ले यो गर्छ र नमागेसम्म छोडिन्छ:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

ढाँचा: pty मा fork गर्नुहोस्, यसको आकार सेट गर्नुहोस्, कुञ्जीका बाइटहरू लेख्नुहोस्, फर्केर आउने कुरा पढेर `pyte` लाई दिनुहोस्।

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

चाइल्डलाई यसको आफ्नै `--database` र `--config`, र `HOME` र `XDG_*` अस्थायी फोल्डरभित्र देखाउने इन्भाइरनमेन्ट दिनुहोस्, ताकि यसले तपाईंको केही पनि नछोओस्।
