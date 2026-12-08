<!-- source: f02053352a6d -->
# การทดสอบ

การทดสอบของ Navigator รันแอปพลิเคชันจริงแบบไม่มีหน้าจอ (headless): เทอร์มินัลจำลองบันทึกสิ่งที่จะถูกวาด และเหตุการณ์ถูกโพสต์เข้าลูปแทนการพิมพ์ ทุกอย่างในหน้านี้อยู่ใน [`navigator.testing`](../../reference/navigator/testing.md) ซึ่ง `tests/conftest.py` ส่งออกซ้ำ และปลั๊กอินอิมพอร์ตโดยตรง

## การรันการทดสอบ

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` ออกด้วยสถานะ 0 ไม่ว่าผลจะเป็นอย่างไร: ให้อ่านบรรทัดสรุปผล

## Navigator แบบไม่มีหน้าจอ

สร้าง `Navigator` ด้วย [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) แล้วส่งให้ [`run_app()`](../../reference/navigator/testing.md#run_app) พร้อมรายการแอ็กชัน `run_app` เริ่มลูป ใช้แอ็กชันตามลำดับ จากนั้นปิดแอปพลิเคชันแล้วคืนค่า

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

ภายในชุดทดสอบของ Navigator เอง ฟิกซ์เจอร์ autouse ใน `tests/conftest.py` ทำสิ่งที่ `Sandbox` ทำอยู่แล้ว (ฐานข้อมูล `:memory:` ว่าง การตั้งค่าเริ่มต้น ไดเรกทอรี XDG ใต้ `tmp_path` และไม่มีผู้สมัครรับฮุก) การทดสอบในนั้นจึงแค่สร้างแอป:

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

## แอ็กชัน

แต่ละแอ็กชันเป็นอย่างใดอย่างหนึ่งต่อไปนี้:

| แอ็กชัน | สิ่งที่ `run_app` ทำ |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | โพสต์มัน แล้วรอจนจัดการและวาดเสร็จ |
| callable ที่รับแอป | เรียกมันบนลูป แล้วรอแบบเดียวกัน |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | รอจน `predicate(app)` เป็นจริง หากเกินเวลาที่กำหนดการทดสอบจะล้มเหลว |

ปุ่มตั้งชื่อเหมือนในตารางปุ่ม: `KeyEvent("f8")`, `KeyEvent("h", ctrl=True)`, `KeyEvent("x", alt=True)` อักขระที่พิมพ์ต้องมีข้อความของมันด้วย: `KeyEvent("n", "n")`

เหตุการณ์ที่โพสต์จาก callable เดียวกันจะตกอยู่ในชุด (batch) เดียวกัน ซึ่งเป็นวิธีทดสอบ "หนึ่งเฟรมต่อหนึ่งชุด" ข้อยกเว้นในแอ็กชันทำให้การทดสอบล้มเหลวด้วยข้อยกเว้นนั้น `run_app` คืนค่าที่ส่งให้ `app.exit(result)`

## การรองานบนเธรด

`run_app` รอเหตุการณ์ที่โพสต์ ไม่ได้รองานที่เหตุการณ์เพียงแค่เริ่มไว้: การอ่านไฟล์ การคัดลอก กล่องโต้ตอบที่ตัวจัดการ spawn ขึ้นมา ให้รอผลลัพธ์ด้วย `Until` ห้ามรอด้วยการเดาจำนวนขั้นว่าง ๆ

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

- [`IDLE`](../../reference/navigator/testing.md#idle): ทุกงานที่ `spawn` เริ่มไว้จบแล้ว ไม่ใช้กับกล่องโต้ตอบที่เปิดค้างไว้ ซึ่งไม่มีวันจบเอง
- [`LISTED`](../../reference/navigator/testing.md#listed): รายการไฟล์ของทุกพาเนลมาถึงแล้ว ใช้หลังย้ายพาเนล เรียงลำดับใหม่ หรือเติมพาเนลด้วยผลการค้นหา
- `app.modal` คือกล่องโต้ตอบที่อยู่บนสุด หรือ None

## ขับลูปเอง

สำหรับการโต้ตอบกับแอปที่ยาวขึ้น ให้รัน `run_async()` ในโครูทีนของคุณเอง แล้วรอด้วย [`started()`](../../reference/navigator/testing.md#started), [`wait_until()`](../../reference/navigator/testing.md#wait_until) และ [`handled()`](../../reference/navigator/testing.md#handled):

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

`handled(app)` รอจนทุกเหตุการณ์ที่โพสต์ถูกจัดการและวาดเสร็จ: ใช้รอเมื่อปุ่มนั้นตั้งใจไม่ให้เปลี่ยนสิ่งใดที่มองเห็นได้

## การทดสอบวิดเจ็ตหรือโมเดลโดยตรง

เมื่อไม่มีลูปที่รันอยู่ ก็ไม่มีอะไรระบายคิวของเอฟเฟกต์รีแอคทีฟ การทดสอบที่เปลี่ยนโมเดลของวิดเจ็ตโดยตรงต้องเรียก [`settle()`](../../reference/navigator/testing.md#settle) ระหว่างการกระทำกับการตรวจสอบ (assert) เหมือนที่ลูปทำระหว่างชุด:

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

เอฟเฟกต์ของวิดเจ็ตเริ่มใน `mounted()` วิดเจ็ตจึงต้องอยู่ในทรีที่ทำงานอยู่ก่อน: ให้มันเป็นรากของ `Application` บนเทอร์มินัลจำลอง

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

การทดสอบที่ผ่าน `run_app` ไม่ต้องใช้ `settle()` เลย หากจะเรียกตัวจัดการ async ตัวเดียวโดยตรง `awaited(coro)` จะรันมันจนเสร็จ

## เฟรมหรือการเรนเดอร์

`FakeTerminal.frames` ได้หนึ่งรายการต่อการ flush หนึ่งครั้งที่เขียนอะไรออกไป `FakeTerminal.painted` คือทุกรายการต่อกัน จำนวนการเรนเดอร์ของวิดเจ็ตเองคือจำนวนรอบการวาด รอบที่ไม่เปลี่ยนเซลล์ใดเลยจะไม่เขียนอะไร สองค่านี้จึงต่างกัน: ให้ตรวจสอบค่าที่คุณหมายถึงจริง ๆ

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

`FakeTerminal` ยังบันทึกสิ่งที่แอปพลิเคชันขอจากเทอร์มินัลด้วย: `bells`, `clipboard`, `notifications`, `title`

## ฐานข้อมูลในการทดสอบ

ทุกการทดสอบได้ฐานข้อมูล `:memory:` ว่าง (ฟิกซ์เจอร์ `_fresh_database` และ `Sandbox` ก็ทำแบบเดียวกัน) โมเดลใช้เหมือนในแอปพลิเคชัน คือผ่านคลาสของมัน:

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

ไม่มีสิ่งใดที่การทดสอบเขียนไปถึง `~/.local/state/navigator/navigator.db` มีเพียง `main()` ที่เปิดไฟล์

## การไล่หาสภาวะแข่งขัน (race)

ตัวแปรสภาพแวดล้อมสองตัวทำให้จังหวะเวลาของเธรดเป็นปฏิปักษ์ การทดสอบที่พึ่งโชคจึงล้มเหลวทุกครั้ง แทนที่จะล้มเหลวครั้งเดียวในร้อยครั้ง:

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` หน่วงทุกสิ่งที่ส่งไปยังพูลเธรด (`asyncio.to_thread`, `Background`) และทุกเธรดของ navkit, navml หรือ Navigator ให้รันหลังเขียนการทดสอบที่เปิด อ่าน บันทึก หรือแสดงรายการสิ่งใดก็ตาม
- `NAVIGATOR_SLOW_SCANS=1` เพิ่มการหน่วงการสแกนไดเรกทอรีของพาเนล การทดสอบที่ล้มเหลวเฉพาะเมื่อใช้ตัวแปรนี้ต้องการ `LISTED`

## บนเทอร์มินัลจริง

สิ่งที่เทอร์มินัลจำลองแสดงไม่ได้ (โหมด raw, escape code ที่ส่งออกไปจริง, `SIGWINCH`) ทดสอบโดยรัน `python -m navigator` บน pty `tests/test_pty_end_to_end.py` ทำเช่นนั้น และจะถูกข้ามเว้นแต่สั่งให้รัน:

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

รูปแบบคือ: fork บน pty ตั้งขนาดของมัน เขียนไบต์ของปุ่ม อ่านสิ่งที่ส่งกลับมาแล้วป้อนให้ `pyte`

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

ให้โปรเซสลูกมี `--database` และ `--config` ของตัวเอง และสภาพแวดล้อมที่ `HOME` และ `XDG_*` ชี้เข้าไปในไดเรกทอรีชั่วคราว เพื่อไม่ให้มันแตะต้องสิ่งใดของคุณ
