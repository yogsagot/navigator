<!-- source: 5d5c54aadec6 -->
# วิดเจ็ตจาก Python

ทุกอย่างที่มาร์กอัปทำได้ ทำใน Python ได้เช่นกัน: มาร์กอัปเพียงสร้างโค้ด Python ขึ้นมา หน้านี้สร้าง เปลี่ยนแปลง ผูก ค้นหา ให้โฟกัส และถอดวิดเจ็ตออกด้วยโค้ด และสรุปกฎที่มักทำให้พลาด

## การสร้าง

[`Widget`](../../reference/navkit/widget.md#widget) ทุกตัวรับเรขาคณิตและ `parent` เป็นคีย์เวิร์ดอาร์กิวเมนต์ คอมโพเนนต์ยังรับพร็อพเพอร์ตีทุกตัวที่มันประกาศไว้ด้วย:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

ลูกทุกตัวที่มาร์กอัปของคอมโพเนนต์สร้างขึ้นจะมีอยู่แล้วหลังคอนสตรักเตอร์: `dialog.ok`, `dialog.cancel`, `host.entry`

## การเพิ่มและการจัดวาง

`parent.add(child)` (หรือ `parent=` ในคอนสตรักเตอร์) แนบวิดเจ็ต ถ้าเพิ่มลงในวิดเจ็ตที่อยู่บนหน้าจออยู่แล้ว มันจะถูกจัดเลย์เอาต์และเมานต์ทันที

`Widget` ธรรมดาที่เป็นพาเรนต์จะจัดลูกของมันให้เต็มขนาดของตัวเอง เว้นแต่ด้านใดด้านหนึ่งถูก**ผูก**ไว้ หากต้องการวางลูกเอง ให้ผูกมัน:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

ลูกของคอมโพเนนต์มาร์กอัป (`Dialog`, `Window`) คงค่าที่ได้รับไว้: คอมโพเนนต์ไม่จัดเลย์เอาต์ลูกของมันเลย

## วิดเจ็ตของคุณเอง ทำงานแบบไม่มีหน้าจอ

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- ตัวจัดการ `on_*` ทุกตัวเป็น `async def` ตัวที่เป็นซิงโครนัสจะถูกปฏิเสธตั้งแต่ตอนสร้างคลาส
- ตัวจัดการคืน True เมื่อมันรับเหตุการณ์นั้นไว้แล้ว
- แอตทริบิวต์รีแอคทีฟที่ถูกเขียนจากที่ใดก็ตาม จะวาดใหม่ทุกสิ่งที่อ่านมัน

## การเปลี่ยนพร็อพเพอร์ตี

กำหนดค่าให้แอตทริบิวต์รีแอคทีฟ แล้วทุกสิ่งที่อ่านมันจะตามไปเอง มีสองกรณีที่ถูกปฏิเสธหรือไม่ถูกตรวจพบ:

- **การกำหนดค่าทับการผูกที่ยังใช้งานอยู่จะยกข้อยกเว้น** ให้ `unbind()` ก่อน
- **คอลเลกชันต้องถูกแทนที่ ไม่ใช่แก้ไขในที่** จึงจะนับว่าเปลี่ยน: `w.items = [*w.items, "new"]` ห้ามใช้ `w.items.append("new")`

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` ระบุแอตทริบิวต์ด้วยการประกาศของมัน (`Widget.width`, `Label.text`) ไม่ใช่ด้วยสตริง

การผูกแบบ **yielding** คือค่าเริ่มต้นที่การกำหนดค่าธรรมดาจะแทนที่แทนการปฏิเสธ คำบรรยายที่แปลแล้วของมาร์กอัปถูกผูกด้วยวิธีนี้ นั่นคือเหตุที่ `dialog.ok.text = "~S~ave"` ใช้ได้ทับ `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

รูปลักษณ์ของวิดเจ็ตกำหนดด้วย `inline_style` หรือ `merge_style()` ส่วน `style` ของมันเป็นค่าที่คำนวณ (computed) และกำหนดค่าไม่ได้

## เอฟเฟกต์อยู่ใน `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) รันฟังก์ชันทันที และรันอีกทุกครั้งที่สิ่งที่มันอ่านเปลี่ยนไป การถอดวิดเจ็ตออกจะทำลายเอฟเฟกต์ของมัน ดังนั้นวิดเจ็ตที่อาจถูกถอดออกแล้วใส่กลับ (ทุกกล่องโต้ตอบ ทุกหน้าต่าง) จึงประกาศเอฟเฟกต์ใน [`mounted()`](../../reference/navkit/widget.md#widgetmounted) ซึ่งรันทุกครั้งที่ถูกแนบ สิ่งที่อยู่นอกกราฟรีแอคทีฟ (ตัวจับเวลา โพรเซส) ให้ปล่อยใน [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting)

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

นอกลูปที่กำลังทำงาน ให้เรียก `settle()` จาก `navigator.testing` ระหว่างการเปลี่ยนแปลงกับการอ่านผลที่เอฟเฟกต์ทำ

## การค้นหาวิดเจ็ต

ไม่มีภาษาคิวรี ต้นไม้เป็นเพียงแอตทริบิวต์ธรรมดา

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| หากต้องการเข้าถึง | ใช้ |
|---|---|
| ลูกในมาร์กอัป | `id` ของมันในฐานะแอตทริบิวต์: `dialog.ok`, `field.entry` |
| ต้นไม้ | `widget.children`, `widget.parent` |
| แอปพลิเคชัน | `widget.application` (เป็น None จนกว่าจะถูกแนบ) |
| สิ่งที่ถือคีย์บอร์ดอยู่ | `app.focused` |
| กล่องโต้ตอบหรือเมนูที่อยู่บนสุด | `app.modal` |
| หน้าต่าง | `desktop.windows()`, `desktop.active_window` |
| ตัวควบคุมของกล่องโต้ตอบ | `dialog.controls()` |

`Widget.name` คือสิ่งที่ตัวเลือก `#name` ในสไตล์ชีตจับคู่ มันไม่ใช่ id

## โฟกัส

[`focus()`](../../reference/navkit/widget.md#widgetfocus) ให้คีย์บอร์ดแก่วิดเจ็ต และตอบว่าทำได้หรือไม่: วิดเจ็ตต้องมี `can_focus` มองเห็นได้ ไม่ถูกปิดใช้งาน ถูกแนบอยู่ และอยู่ภายในกล่องโต้ตอบที่อยู่บนสุดถ้ามี `app.focus_next()` และ `app.focus_next(reverse=True)` คือ Tab และ Shift+Tab

**ย้ายโฟกัสในการเรียกเดียวกับที่เปลี่ยนสิ่งที่แสดง** ห้ามย้ายจากเอฟเฟกต์ ซึ่งรันหลังจากชุดเหตุการณ์ทั้งชุดเสร็จแล้วเท่านั้น:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

กล่องโต้ตอบหรือหน้าต่างระบุตัวควบคุมที่ได้คีย์บอร์ดเป็นตัวแรกด้วย `first_focus` ในมาร์กอัปหรือเป็นคีย์เวิร์ดอาร์กิวเมนต์

## การถอดออก

`parent.remove(child)` ถอดลูกและทุกสิ่งที่อยู่ใต้มัน รัน `unmounting()` ของพวกมัน ทำลายเอฟเฟกต์ของพวกมัน และทิ้งโฟกัสถ้าโฟกัสอยู่ภายใน วิดเจ็ตนั้นเพิ่มกลับเข้าไปใหม่ได้ภายหลัง

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## การปิดหน้าต่างและกล่องโต้ตอบ

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

ห้ามถอดกล่องโต้ตอบหรือหน้าต่างออกจากพาเรนต์ด้วยมือ: `close()` ยังตอบผู้ที่ await มันอยู่ และทำให้หน้าต่างถัดไปเป็นหน้าต่างที่ใช้งานด้วย

## การเริ่มกล่องโต้ตอบจากตัวจัดการ

ตัวจัดการที่ await กล่องโต้ตอบจะทำให้โปรแกรมค้าง: มันถือลูปเหตุการณ์ที่ต้องใช้วาดกล่องโต้ตอบและส่งปุ่มให้กล่องนั้น ให้เริ่มงานด้วย `spawn` แล้วคืนค่า:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` ต้องมีแอปพลิเคชันที่กำลังทำงาน มันจะยกข้อยกเว้นถ้าวิดเจ็ตไม่ได้ถูกแนบกับแอปพลิเคชัน
