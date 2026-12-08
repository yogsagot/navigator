<!-- source: e62469c39342 -->
# การเขียนปลั๊กอิน

ปลั๊กอินคือแพ็กเกจ Python ที่มี `plugin.toml` ซึ่งถูกโหลดเมื่อ Navigator เริ่มทำงาน หน้านี้สร้างปลั๊กอินตั้งแต่ศูนย์จนเป็นคำสั่งที่ผ่านการทดสอบ [PLUGINS.md](../../../PLUGINS.md) คือเอกสารอ้างอิงฉบับเต็มของทุกสิ่งที่ปลั๊กอินลงทะเบียนได้ ส่วน [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) และ [`plugins/git`](../../../plugins/git/README.md) คือปลั๊กอินที่ใช้งานได้จริง

## เริ่มจากโครงร่าง

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

จากรีโพซิทอรีที่เช็กเอาต์มา `nav` คือ `./venv/bin/python -m navigator` โปรเจกต์ที่คำสั่งนี้เขียนออกมา:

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

Navigator อ่านไฟล์นี้โดยไม่อิมพอร์ตปลั๊กอิน ปลั๊กอินที่ปิดใช้งานหรือเข้ากันไม่ได้จึงไม่ถูกรันเลย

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

## คลาสปลั๊กอิน

`entry` ระบุคลาสย่อยของ [`Plugin`](../../reference/navigator/plugin.md#plugin) ทั้งสามเมธอดไม่บังคับ:

- `register()` รันตอนเริ่มต้น ก่อนหน้าจอใด ๆ: สมัครรับฮุก ลงทะเบียนคำสั่งและชนิดหน้าต่าง
- `start(app)` รันครั้งเดียวเมื่อวาดเดสก์ท็อปแล้ว: เพิ่มรายการเมนูและปุ่ม
- `stop(app)` รันตอนออกจากโปรแกรม

ทุกสิ่งที่ทำผ่าน `self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)) จะถูกยกเลิกเมื่อปลั๊กอินหยุดหรือล้มเหลว `stop` จึงแทบไม่มีงานต้องทำ

ปลั๊กอินที่มีการตั้งค่าหนึ่งส่วน คำสั่งบนรายการเมนูและปุ่ม และฮุกที่ปฏิเสธการลบ:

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

หมายเหตุ:

- `register_command` ใช้กับคำสั่งที่ไม่มีวิดเจ็ตใดจัดการ ตัวจัดการคือ `async def handler(app, command)` ส่ง `refusal=lambda app, command: "..."` เพื่อทำให้มันเป็นสีเทาพร้อมเหตุผล
- `register_keys` เติมเฉพาะปุ่มที่ว่าง และปุ่มลัดของผู้ใช้เองมีผลเหนือกว่า ผูกบน `type(app)` สำหรับปุ่มที่ใช้ได้ทุกที่ หรือบนคลาสวิดเจ็ต (`Manager`, `FileEditor`) สำหรับปุ่มที่ใช้ได้เฉพาะที่นั่น
- ทุกชื่อที่ปลั๊กอินเป็นเจ้าของขึ้นต้นด้วย `plugin_<id>`: ส่วนของการตั้งค่า ตาราง สไตล์ชีต ชนิดหน้าต่าง
- ใช้ `navkit.i18n.tr` กับทุกคำบรรยาย และแนบแคตตาล็อกมาใน `locales/`
- ฮุก ข้อมูล (payload) ของแต่ละฮุก และฮุกใดที่ยับยั้งได้ แสดงไว้ใน [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens)

กฎที่ตัวจัดการทุกตัวต้องรักษาคือกฎของ Navigator เอง: ตัวจัดการเป็น `async def` ไม่มีงานดิสก์หรือเครือข่ายบนลูป (`asyncio.to_thread`) และกล่องโต้ตอบเริ่มด้วย `spawn` แทนการรอ (await)

## มาร์กอัป

ปลั๊กอินอาจมีคอมโพเนนต์ `.nml` (`hello_dialog/` ของโครงร่าง) Navigator ไม่คอมไพล์มาร์กอัปเลยเมื่อโหลดปลั๊กอิน ครึ่งที่สร้างขึ้นอัตโนมัติจึงต้องแนบมากับปลั๊กอิน:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## การโหลดปลั๊กอิน

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

ที่อื่นที่ Navigator มองหา: `plugins/` ข้าง `navigator.ini` (ไดเรกทอรีละหนึ่งแพ็กเกจปลั๊กอิน) ปลั๊กอินที่ `nav plugin install` ติดตั้งไว้ใน `~/.local/share/navigator/plugins/` และแพ็กเกจที่ติดตั้งแล้วซึ่งมี entry point `navigator.plugins` ปลั๊กอินที่อิมพอร์ตไม่สำเร็จหรือยกข้อยกเว้นจะถูกข้ามไป โดยบันทึกข้อผิดพลาดใน `errors.log` และแสดงข้อความแจ้ง (toast) มันไม่เคยหยุด Navigator

## `nav plugin check`

รันก่อนออกรุ่นทุกครั้ง และ CI ก็ควรรันด้วย

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

ปัญหาแต่ละข้อคือหนึ่งบรรทัด *error* สำหรับสิ่งที่ทำให้ปลั๊กอินโหลดไม่ได้หรือไม่ถูกแสดงในรายการ และ *warning* สำหรับที่เหลือ สถานะการออกเป็น 1 เมื่อมี error

## การทดสอบปลั๊กอิน

[`navigator.testing`](../../reference/navigator/testing.md) ไม่ต้องใช้ pytest [`Sandbox`](../../reference/navigator/testing.md#sandbox) ทำให้ทุกไดเรกทอรี XDG การตั้งค่า ฐานข้อมูล และฮุก อยู่ในสถานะชั่วคราวที่ทิ้งได้ และ [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) สร้าง Navigator บนเทอร์มินัลจำลองโดยโหลดปลั๊กอินด้วยตัวโหลดจริง `run_app` เริ่มปลั๊กอินและหยุดมันตอนจบ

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

แบบเดียวกัน รันกับปลั๊กอินตัวอย่าง: F8 บนไฟล์ที่ถูกป้องกันถูกปฏิเสธ และไฟล์ยังอยู่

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

[การทดสอบ](16-testing.md) อธิบาย `run_app`, `Until` และการรอแบบอื่น ๆ

## การเผยแพร่

สร้าง wheel (`python -m build`) เผยแพร่บน PyPI หรือ GitHub release แล้วเปิด pull request เพื่อเพิ่ม `plugin-index/entries/<id>.toml` จากนั้น `nav plugin install <id>` ก็จะหาเจอ ขั้นตอนอยู่ใน [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin)
