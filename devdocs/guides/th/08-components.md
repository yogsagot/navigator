<!-- source: 2211cbe34092 -->
# คอมโพเนนต์

คอมโพเนนต์คือคลาสวิดเจ็ตหนึ่งคลาส ซึ่งเขียนด้วยมาร์กอัป ด้วย Python หรือทั้งสองอย่าง หน้านี้อธิบายว่าสองครึ่งประกอบเข้ากันอย่างไร ไฟล์อยู่ที่ใด และบิลด์อย่างไร

## ไฟล์

`navml/widgets/dialog/label/` เก็บคอมโพเนนต์ที่มีครบทั้งสองครึ่ง:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` ให้คลาสที่รวมกันแล้ว ตอนอิมพอร์ต คลาสที่สร้างขึ้นอัตโนมัติจะกลายเป็นคลาสฐานของคลาสที่เขียนด้วยมือ ดังนั้น `label.py` จึงเห็นทุกพร็อพเพอร์ตีและวิดเจ็ตลูกที่มาร์กอัปประกาศไว้

สำหรับผู้ที่อิมพอร์ตคอมโพเนนต์ ทั้งสามรูปแบบใช้แทนกันได้:

| รูปแบบ | ตัวอย่าง | ใช้เมื่อ |
|---|---|---|
| มาร์กอัปอย่างเดียว | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | มันเพียงประกาศและวางวิดเจ็ตลูก |
| Python อย่างเดียว | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | มันไม่ได้ประกาศอะไรที่มาร์กอัปจะเขียนได้ดีกว่า |
| ทั้งสองอย่าง | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | มันมีวิดเจ็ตลูก *และ* วาดเอง หรือต้องการเมธอด |

## สองครึ่ง

ครึ่งมาร์กอัป:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

ครึ่งที่เขียนด้วยมือระบุชื่อคลาสเดียวกันและคลาสฐานเดียวกันกับมาร์กอัป ไม่ใช่คลาสที่สร้างขึ้นอัตโนมัติ:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- `__init__` ที่เขียนด้วยมือต้องเรียก `super().__init__(**kwargs)` ก่อน วิดเจ็ตลูกทุกตัวที่มี `id` จะมีอยู่แล้วหลังจากนั้น
- พร็อพเพอร์ตีที่คอมโพเนนต์ประกาศไว้รับเป็นอาร์กิวเมนต์แบบคีย์เวิร์ด: `Label(text="~N~ame", link=entry)` คีย์เวิร์ดที่ไม่รู้จักจะยกข้อยกเว้น
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) ทำงานเมื่อต้นไม้ทั้งหมด รวมถึงวิดเจ็ตลูกของเอกสารที่สืบทอดมา มีอยู่ครบแล้ว โอเวอร์ไรด์เมธอดนี้สำหรับงานที่ต้องใช้วิดเจ็ตลูกทุกตัวแต่ไม่ต้องใช้แอปพลิเคชัน
- พร็อพเพอร์ตีที่นิพจน์ในมาร์กอัปอ่านต้องประกาศไว้ในมาร์กอัป (`property`) ไม่ใช่เฉพาะใน Python

## ไดเรกทอรีและ `__init__.py`

คอมโพเนนต์ทุกตัวมีไดเรกทอรีที่ตั้งชื่อตามโมดูลของมัน และไฟล์ข้างในใช้ชื่อนั้นซ้ำ `__init__.py` ของไดเรกทอรีส่งออกคลาสต่อ (re-export):

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

แพ็กเกจของคอมโพเนนต์ลงทะเบียนตัวเองครั้งเดียวใน `__init__.py` ของตัวเอง เพื่อให้หามาร์กอัปของมันเจอตอนอิมพอร์ต:

```python
import navml

navml.register(__name__)
```

คอมโพเนนต์ถูกจัดเป็นกลุ่ม (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`) `__init__.py` ของกลุ่มมีเพียง docstring และไม่มีอะไรอื่น: การอิมพอร์ตคอมโพเนนต์หนึ่งต้องไม่อิมพอร์ตคอมโพเนนต์ข้างเคียง เพราะการบิลด์เอกสารจะอิมพอร์ตคอมโพเนนต์ที่เอกสารใช้

## การบิลด์

หลังแก้ไข `.nml` ใด ๆ ให้สร้างใหม่ โดยระบุทุกแพ็กเกจที่มีมาร์กอัป:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` ไม่เขียนอะไรเลยและออกด้วยสถานะ 1 เมื่อไฟล์ที่สร้างขึ้นอัตโนมัติไม่ตรงกับมาร์กอัปของมันอีกต่อไป สตับ `.pyi` ยังคัดลอกเมธอดและการอิมพอร์ตของครึ่งที่เขียนด้วยมือด้วย ดังนั้นการแก้ไข `.py` ของคอมโพเนนต์ (หรือ mixin ตัวใดตัวหนึ่งของมัน) ก็อาจทำให้สตับล้าสมัยได้เช่นกัน: ให้บิลด์ใหม่หลังแก้ไขเช่นนั้นด้วย

- ไฟล์ที่สร้างขึ้นอัตโนมัติขึ้นต้นด้วย `# navml: generated` และจะถูกเขียนทับก็ต่อเมื่อขึ้นต้นเช่นนั้นเท่านั้น
- ห้ามแก้ไข `*_nml.py` หรือ `.pyi` ด้วยมือ การบิลด์ครั้งถัดไปจะแทนที่ไฟล์เหล่านั้น
- `python -m navml build` เปล่า ๆ บิลด์เฉพาะแพ็กเกจ `navml` ที่ติดตั้งไว้เท่านั้น

การบิลด์แบบเดียวกันนี้มีเป็นฟังก์ชันด้วย คือ [`navml.build.build()`](../../reference/navml/build.md#build) โค้ดต่อไปนี้บิลด์คอมโพเนนต์ในแพ็กเกจชั่วคราวแล้วใช้งาน:

<!-- test -->
```python
import importlib
import sys
import textwrap
from pathlib import Path

from navml.build import build

package = Path("greeting")
component = package / "greeter"
component.mkdir(parents=True)
(package / "__init__.py").write_text("import navml\nnavml.register(__name__)\n")
(component / "__init__.py").write_text("from greeting.greeter.greeter import Greeter\n")
(component / "greeter.nml").write_text(textwrap.dedent("""\
    from navml.widgets.dialog.static_text import StaticText

    Greeter:
        property who: "world"

        StaticText:
            id: line
            width: parent.width
            text: "Hello, " + root.who
"""))
(component / "greeter.py").write_text(textwrap.dedent("""\
    from navkit.widget import Widget


    class Greeter(Widget):
        def shout(self) -> str:
            return self.line.text.upper()
"""))

report = build([package])
assert sorted(p.name for p in report.written) == ["greeter.pyi", "greeter_nml.py"]

sys.path.insert(0, ".")
try:
    from greeting.greeter import Greeter

    greeter = Greeter(who="Ada", width=20)
    assert greeter.line.text == "Hello, Ada"
    greeter.who = "Grace"
    assert greeter.shout() == "HELLO, GRACE"
finally:
    sys.path.remove(".")
    for name in [m for m in sys.modules if m.startswith("greeting")]:
        del sys.modules[name]
    importlib.invalidate_caches()
```

## การสืบทอดจากคอมโพเนนต์

เอกสารสืบทอดจากคอมโพเนนต์อื่นได้เหมือนคลาสทั่วไป วิดเจ็ตลูกของมันเองถูกสร้างหลังวิดเจ็ตลูกของคลาสฐาน และบรรทัดพร็อพเพอร์ตีของมันตั้งค่าสิ่งที่คลาสฐานประกาศไว้:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: F7: make a directory.
MkdirDialog(Dialog):
    modal_width: 52
    modal_height: 8
    title: "Make directory"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory name"
        label_width: 21
        history_id: "mkdir"
```

```python
# mkdir_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class MkdirDialog(Dialog):
    def accept(self) -> Any:
        return self.entry.value.strip() or None
```

`modal_width: 52` กำหนดค่าพร็อพเพอร์ตีที่คลาสฐานใช้ผูกรูปทรงเรขาคณิตของมัน หากเขียน `width: 52` แทน จะเป็นการกำหนดค่าทับการผูกของคลาสฐานและยกข้อยกเว้น

## คอมโพเนนต์ที่มีแต่ Python

คอมโพเนนต์ที่ไม่มีมาร์กอัปคือคลาสธรรมดาในไดเรกทอรีของคอมโพเนนต์ พร้อม `__init__.py` แบบเดียวกัน มันรับอาร์กิวเมนต์แบบคีย์เวิร์ดเหมือน `Widget` ทุกตัว:

```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Meter(Widget):
    """A bar as wide as *value* out of *total*."""

    value: int = reactive(0)
    total: int = reactive(100)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.height = 1

    def render(self, surface: Surface) -> None:
        filled = self.width * self.value // max(1, self.total)
        surface.draw_text(0, 0, "#" * filled, self.style, self.width)
```

## การแยกคลาสใหญ่เป็น mixin

ครึ่งที่เขียนด้วยมือซึ่งใหญ่เกินกว่าจะอยู่ในไฟล์เดียวจะถูกแยกตามฟีเจอร์เป็นโมดูล [`Mixin`](../../reference/navkit/widget.md#mixin) ในไดเรกทอรีของคอมโพเนนต์ แต่ละโมดูลมีแต่เมธอด ส่วนสถานะ `keys` และ `checks` คงอยู่ในคลาส

```text
manager/manager/
    manager.nml
    manager.py         class Manager(Copying, Views, Window)
    copying.py         class Copying(_Base)
    views.py           class Views(_Base)
```

```python
# copying.py
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from navigator.widgets.manager.manager import Manager as _Base
else:
    from navkit.widget import Mixin as _Base


class Copying(_Base):
    async def on_copy(self, event) -> bool:
        self.spawn(self.copy_files())
        return True

    async def copy_files(self) -> None:
        ...
```

```python
# manager.py
from navml.widgets.window import Window

from navigator.widgets.manager.manager.copying import Copying
from navigator.widgets.manager.manager.views import Views


class Manager(Copying, Views, Window):
    ...
```

- mixin มาก่อนในรายการคลาสฐาน และคลาสฐานของมาร์กอัปอยู่ท้ายสุด
- mixin ประกาศ `keys`, `checks`, `enables` หรือ `reactive`/`computed` ใด ๆ ไม่ได้ ซึ่งจะถูกปฏิเสธตอนอิมพอร์ต
- เมธอด `on_*` ทุกตัวเป็น `async def` ทั้งใน mixin และที่อื่น
- ฟังก์ชันช่วยที่ mixin หลายตัวใช้ร่วมกันให้อยู่ในโมดูลข้างเคียง (`helpers.py`) ไม่ใช่ใน `.py` ของคลาส ซึ่งจะทำให้เกิดการอิมพอร์ตวนรอบ
- คลาสที่มีแต่ Python ซึ่งถูกแยกเป็น mixin (ไม่มี `.nml`) จะได้ `<stem>_surface.pyi` ที่สร้างขึ้นอัตโนมัติ ซึ่ง mixin ของมันอิมพอร์ตเป็น `_Base` ภายใต้ `TYPE_CHECKING` โดย `navml build` เป็นผู้เขียนไฟล์นี้
