<!-- source: 6222934c4d1d -->
# ค่ารีแอคทีฟ

แอตทริบิวต์รีแอคทีฟดูเหมือนแอตทริบิวต์ธรรมดา แต่จดจำว่าใครอ่านมัน เมื่อเปลี่ยนค่า ทุกสิ่งที่ได้มาจากมันจะล้าสมัย และวิดเจ็ตที่วาดมันจะวาดใหม่ ทั้งหมดนี้อยู่ใน [`navkit.reactive`](../../reference/navkit/reactive.md)

| การประกาศ | คืออะไร |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | ต้นทาง: ค่าที่คุณกำหนด |
| [`computed`](../../reference/navkit/reactive.md#computed) | ค่าที่ได้มาจากค่าอื่น คำนวณใหม่เมื่อถูกอ่านหลังจากค่าเหล่านั้นเปลี่ยน |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | แอตทริบิวต์รีแอคทีฟของ*อินสแตนซ์เดียว*ที่ติดตามนิพจน์ |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | ผลข้างเคียงที่รันใหม่หลังจากอินพุตของมันเปลี่ยน |

## `reactive` และ `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

ออบเจ็กต์ใดก็ตามที่มี `__dict__` สามารถมีแอตทริบิวต์เหล่านี้ได้ บน [`Widget`](../../reference/navkit/widget.md#widget) การเปลี่ยนแอตทริบิวต์รีแอคทีฟใด ๆ จะขอให้วาดใหม่ ให้ค่าเริ่มต้นที่เปลี่ยนแปลงได้ (mutable) ด้วย `factory=`: `entries: list = reactive(factory=list)`

**การเขียนค่าจะถูกตรวจสอบกับ annotation** `count: int = reactive(0)` จะปฏิเสธ `str` ด้วย [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (ซึ่งเป็น `TypeError`) ให้ระบุ annotation เป็น `Any` หรือไม่ระบุเลย เพื่อข้ามการตรวจสอบ

## คอลเลกชันต้องถูกแทนที่

การเปลี่ยนแปลงจะถูกสังเกตเห็นเมื่อแอตทริบิวต์ได้รับค่าที่*ต่างออกไป* การแก้ไขลิสต์ในที่แล้วกำหนดกลับเข้าไปไม่ได้เปลี่ยนแปลงอะไร

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## ค่าที่คำนวณต้องไม่เขียนค่า

ค่าที่คำนวณ (computed) เป็นฟังก์ชันบริสุทธิ์: อาจถูกรันใหม่ได้ทุกเมื่อ แม้แต่กลางการวาด การกำหนดค่าแอตทริบิวต์รีแอคทีฟจากภายในจะยก [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) ให้ใช้เอฟเฟกต์สำหรับงานนั้น

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## การผูก

`obj.attr = bind(lambda obj: ...)` ทำให้แอตทริบิวต์ของอินสแตนซ์หนึ่งติดตามนิพจน์ นิพจน์ได้รับออบเจ็กต์ที่เป็นเจ้าของแอตทริบิวต์ มันทำงานแบบ lazy และรันใหม่เฉพาะเมื่อสิ่งที่มันอ่านเปลี่ยนไป นี่คือสิ่งที่นิพจน์ของพร็อพเพอร์ตีในมาร์กอัปถูกคอมไพล์ออกมาเป็น

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **การกำหนดค่าทับการผูกที่ยังทำงานอยู่จะยกข้อยกเว้น** ให้ `unbind()` ก่อน หรือกำหนด `bind()` อีกตัวเพื่อแทนที่
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound) และ [`peek()`](../../reference/navkit/reactive.md#peek) ระบุแอตทริบิวต์ด้วยแอตทริบิวต์ของคลาส (`Widget.width`) ไม่ใช่ด้วยสตริง
- `bind()` บนแอตทริบิวต์ที่ไม่ใช่รีแอคทีฟจะถูกเก็บไว้เฉย ๆ โดยไม่มีสิ่งใดติดตาม repr ของมัน `<unassigned binding ...>` เผยให้เห็นเรื่องนี้
- พร็อพเพอร์ตีของวิดเจ็ตที่วิดเจ็ตเองเป็นผู้เปลี่ยนตามการนำทาง เช่น `path` ของพาเนล ไม่สามารถผูกได้ เพราะมันถูกกำหนดค่าเมื่อผู้ใช้เคลื่อนที่ ให้กำหนดค่าเริ่มต้นแทน

## เอฟเฟกต์

เอฟเฟกต์รันหนึ่งครั้งทันที (ซึ่งเป็นวิธีที่มันเรียนรู้ว่าอ่านอะไรบ้าง) แล้วรันอีกครั้งหลังจากค่าใดค่าหนึ่งในนั้นเปลี่ยน มันทำงาน**หลังจากชุดของเหตุการณ์ ก่อนการวาด** ไม่เคยทำงานกลางตัวจัดการ มันอาจกำหนดค่า อ่านดิสก์ผ่านเธรด หรือทำอย่างอื่นก็ได้

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**เอฟเฟกต์ควรอยู่ใน `mounted()`** สำหรับวิดเจ็ตใดก็ตามที่อาจถูกลบออกแล้วใส่กลับ: [`remove()`](../../reference/navkit/widget.md#widgetremove) กำจัดเอฟเฟกต์ของทั้งต้นไม้ย่อย และวิดเจ็ตที่ถูกใส่กลับจะถูกเมานต์อีกครั้ง `effect()` คืนค่าแฮนเดิลที่มี `dispose()` สำหรับหยุดมันก่อนกำหนด

ใช้ [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) เพื่ออ่านค่าภายในเอฟเฟกต์โดยไม่ขึ้นต่อค่านั้น โดยทั่วไปคือแอตทริบิวต์ที่เอฟเฟกต์กำลังจะกำหนดค่า

## การทดสอบโดยไม่มีแอปพลิเคชัน

เมื่อไม่มีลูปทำงาน จะไม่มีสิ่งใดรันเอฟเฟกต์ที่อยู่ในคิว การทดสอบที่เปลี่ยนโมเดลโดยตรงจะเรียก [`settle()`](../../reference/navigator/testing.md#settle) ก่อนตรวจสอบผล

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
