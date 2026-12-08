<!-- source: f02053352a6d -->
# টেস্টিং

Navigator-এর টেস্টগুলো আসল অ্যাপ্লিকেশনটি হেডলেস (স্ক্রিন ছাড়া) চালায়: একটি নকল টার্মিনাল যা আঁকা হতো তা রেকর্ড করে, এবং ইভেন্টগুলো টাইপ করার বদলে লুপে পোস্ট করা হয়। এখানকার সব কিছু আছে [`navigator.testing`](../../reference/navigator/testing.md)-এ, যা `tests/conftest.py` আবার এক্সপোর্ট করে এবং প্লাগইনগুলো সরাসরি ইমপোর্ট করে।

## টেস্ট চালানো

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

ফলাফল যা-ই হোক, `pytest | tail` 0 দিয়ে বেরিয়ে যায়: সারাংশের লাইনটি পড়ুন।

## একটি হেডলেস Navigator

একটি [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) দিয়ে `Navigator` তৈরি করুন এবং অ্যাকশনের একটি তালিকা সহ সেটি [`run_app()`](../../reference/navigator/testing.md#run_app)-এর হাতে দিন। `run_app` লুপ চালু করে, অ্যাকশনগুলো ক্রমানুসারে প্রয়োগ করে, তারপর অ্যাপ্লিকেশন থেকে বেরিয়ে ফিরে আসে।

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

Navigator-এর নিজের টেস্ট স্যুটের ভেতরে `tests/conftest.py`-এর autouse ফিক্সচারগুলো আগেই `Sandbox`-এর কাজ করে দেয় (একটি খালি `:memory:` ডেটাবেস, ডিফল্ট সেটিংস, `tmp_path`-এর অধীনে XDG ডিরেক্টরি, কোনো হুক সাবস্ক্রাইবার নেই), তাই সেখানে একটি টেস্ট কেবল অ্যাপটি তৈরি করে:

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

## অ্যাকশন

প্রতিটি অ্যাকশন এগুলোর একটি:

| অ্যাকশন | `run_app` কী করে |
|---|---|
| একটি `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | এটি পোস্ট করে, তারপর এটি হ্যান্ডল হয়ে আঁকা না হওয়া পর্যন্ত অপেক্ষা করে |
| অ্যাপ নেয় এমন একটি callable | লুপে এটি ডাকে, তারপর একইভাবে অপেক্ষা করে |
| একটি [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)` সত্য না হওয়া পর্যন্ত অপেক্ষা করে; সময় পেরিয়ে গেলে টেস্টটি ব্যর্থ করে |

কী-গুলোর নাম কী টেবিলের মতোই: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)`। টাইপ করা অক্ষরের তার লেখা দরকার: `KeyEvent("n", "n")`।

একটি callable থেকে পোস্ট করা ইভেন্টগুলো একটি ব্যাচে পড়ে, এভাবেই "এক ব্যাচে একটি ফ্রেম" টেস্ট করা হয়। কোনো অ্যাকশনে exception হলে সেই exception দিয়ে টেস্টটি ব্যর্থ হয়। `app.exit(result)`-কে যা দেওয়া হয়েছিল `run_app` তা ফেরত দেয়।

## থ্রেডে চলা কাজের জন্য অপেক্ষা

`run_app` পোস্ট করা ইভেন্টের জন্য অপেক্ষা করে, কোনো ইভেন্ট কেবল শুরু করেছে এমন কাজের জন্য নয়: একটি ফাইল পড়া, একটি কপি, একটি হ্যান্ডলারের spawn করা ডায়ালগ বক্স। ফলাফলের জন্য `Until` দিয়ে অপেক্ষা করুন, কখনো আন্দাজে ধরা কয়েকটি খালি ধাপ দিয়ে নয়।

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

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn` যে টাস্কগুলো শুরু করেছে সব শেষ হয়েছে। খোলা রেখে দেওয়া ডায়ালগ বক্সের জন্য নয়, যা নিজে থেকে কখনো শেষ হয় না।
- [`LISTED`](../../reference/navigator/testing.md#listed): প্রতিটি প্যানেলের তালিকা এসে পৌঁছেছে। একটি প্যানেল সরানোর, আবার সাজানোর বা একটি খোঁজ দিয়ে ভরানোর পর এটি ব্যবহার করুন।
- `app.modal` হলো সবার উপরের ডায়ালগ বক্স, অথবা None।

## নিজেই লুপ চালানো

অ্যাপের সাথে দীর্ঘ কথোপকথনের জন্য নিজের কোরুটিনে `run_async()` চালান এবং [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) ও [`handled()`](../../reference/navigator/testing.md#handled) দিয়ে অপেক্ষা করুন:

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

`handled(app)` পোস্ট করা প্রতিটি ইভেন্ট হ্যান্ডল হয়ে আঁকা না হওয়া পর্যন্ত অপেক্ষা করে: কোনো কী যখন দেখা যায় এমন কিছুই বদলানোর কথা নয়, তখন এর জন্যই অপেক্ষা করতে হয়।

## সরাসরি একটি উইজেট বা মডেল টেস্ট করা

চলমান লুপ না থাকলে রিঅ্যাক্টিভ ইফেক্টের সারি কেউ খালি করে না। যে টেস্ট সরাসরি একটি উইজেটের মডেল বদলায়, সেটি কাজ করা ও assert করার মাঝে [`settle()`](../../reference/navigator/testing.md#settle) ডাকে, যেমন লুপ ব্যাচগুলোর মাঝে করত:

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

একটি উইজেটের ইফেক্টগুলো `mounted()`-এ শুরু হয়, তাই আগে এটিকে একটি সজীব ট্রিতে থাকতে হবে: নকল টার্মিনালে এটিকে একটি `Application`-এর রুট বানান।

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

`run_app` দিয়ে চলা টেস্টের কখনো `settle()` লাগে না। একটি async হ্যান্ডলার সরাসরি ডাকতে, `awaited(coro)` সেটি শেষ পর্যন্ত চালায়।

## ফ্রেম না রেন্ডার

`FakeTerminal.frames` কিছু লিখেছে এমন প্রতিটি flush-এর জন্য একটি এন্ট্রি পায়; `FakeTerminal.painted` হলো সবগুলো জোড়া লাগানো। একটি উইজেটের নিজের রেন্ডার গণনা হলো আঁকার পাসের সংখ্যা। যে পাস কোনো ঘর বদলায় না সেটি কিছুই লেখে না, তাই দুটি আলাদা হয়: আপনি যেটি বোঝাতে চান সেটির উপর assert করুন।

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

অ্যাপ্লিকেশন টার্মিনালের কাছে যা চায় `FakeTerminal` তা-ও রেকর্ড করে: `bells`, `clipboard`, `notifications`, `title`।

## টেস্টে ডেটাবেস

প্রতিটি টেস্ট একটি খালি `:memory:` ডেটাবেস পায় (`_fresh_database` ফিক্সচার; `Sandbox`-ও একই করে)। মডেলগুলো অ্যাপ্লিকেশনের মতোই ব্যবহার করা হয়, তাদের ক্লাসের মাধ্যমে:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

টেস্ট যা লেখে তার কিছুই `~/.local/state/navigator/navigator.db`-তে পৌঁছায় না; কেবল `main()` একটি ফাইল খোলে।

## রেস কন্ডিশন বের করা

দুটি এনভায়রনমেন্ট ভেরিয়েবল থ্রেডের সময়কে প্রতিকূল করে তোলে, তাই ভাগ্যের উপর নির্ভর করা টেস্ট একশো বারে একবারের বদলে প্রতিবার ব্যর্থ হয়:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` থ্রেড পুলে পাঠানো সব কিছু (`asyncio.to_thread`, `Background`) এবং navkit, navml বা Navigator-এর প্রতিটি থ্রেড দেরি করায়। কিছু খোলে, পড়ে, সংরক্ষণ করে বা তালিকা করে এমন টেস্ট লেখার পর এটি চালান।
- `NAVIGATOR_SLOW_SCANS=1` প্যানেলগুলোর ডিরেক্টরি স্ক্যানও যোগ করে। যে টেস্ট কেবল এটি দিয়ে ব্যর্থ হয়, তার একটি `LISTED` দরকার।

## আসল টার্মিনালে

নকল টার্মিনাল যা দেখাতে পারে না (raw mode, আসলে পাঠানো escape code, `SIGWINCH`) তা টেস্ট করা হয় একটি pty-তে `python -m navigator` চালিয়ে। `tests/test_pty_end_to_end.py` এটি করে এবং চাওয়া না হলে বাদ পড়ে:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

ধরনটি: একটি pty-তে fork করুন, তার আকার ঠিক করুন, কী-এর বাইট লিখুন, যা ফেরত আসে তা পড়ুন এবং `pyte`-কে দিন।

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

চাইল্ড প্রসেসকে তার নিজের `--database` ও `--config` দিন, এবং এমন একটি এনভায়রনমেন্ট যার `HOME` ও `XDG_*` একটি অস্থায়ী ডিরেক্টরির ভেতরে নির্দেশ করে, যাতে এটি আপনার কিছুই না ছোঁয়।
