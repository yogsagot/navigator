<!-- source: 80b88576cd08 -->
# วิดเจ็ต

[`Widget`](../../reference/navkit/widget.md#widget) คือสี่เหลี่ยมในต้นไม้ มันวาดเซลล์ของตัวเอง อาจรับแป้นพิมพ์ และได้รับเหตุการณ์เมาส์ที่เล็งมาที่มัน ทุกสิ่งบนหน้าจอ ตั้งแต่กรอบของแถวในพาเนลไปจนถึงเดสก์ท็อปทั้งหมด ล้วนเป็นวิดเจ็ต

## เรขาคณิต

`x`, `y`, `width` และ `height` เป็นค่ารีแอคทีฟและ**สัมพันธ์กับพาเรนต์** วิดเจ็ตรากอยู่ที่จุดกำเนิดของหน้าจอ

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

แอปพลิเคชันเรียก [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) บนวิดเจ็ตรากทุกครั้งที่ปรับขนาด โดยค่าเริ่มต้น วิดเจ็ตจะใช้พื้นที่ทั้งหมดและส่งต่อให้ลูกของมัน โดยข้ามด้านใดก็ตามที่มีการผูกอยู่ ดังนั้น**วิดเจ็ตที่วางจาก Python ต้องผูกด้านของมัน** แทนการกำหนดค่า มิฉะนั้นเลย์เอาต์ครั้งแรกจะทำให้มันใหญ่เท่าพาเรนต์:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect), [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) และ [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) เป็นรูปย่อของ[การผูก](04-reactive.md) รูปแบบอื่นใดก็เป็น `bind()` ที่คุณเขียนเอง:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

ในมาร์กอัป เรขาคณิตเขียนเป็นพร็อพเพอร์ตีและ `anchors:` และทั้งหมดถูกผูก

## การวาด

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) วาดวิดเจ็ตแต่ไม่วาดลูกของมัน [`Surface`](../../reference/navkit/screen.md#surface) ครอบคลุมวิดเจ็ตพอดี จึงให้วาดเริ่มจาก `0, 0` และไม่สามารถเข้าถึงสิ่งใดที่อยู่นอกวิดเจ็ตได้

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) เติมสี่เหลี่ยม
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) วาดสตริงหนึ่งสตริงและคืนจำนวนเซลล์ที่ใช้
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) วาดสตริงหนึ่งสตริงด้วยหลายสไตล์ โดยให้เป็นคู่ `(text, style)`
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) วาดกรอบ

**วาดข้อความด้วย `draw_text`/`draw_runs` ห้ามวาดทีละเซลล์** เมธอดเหล่านี้จัดวางภาษาฮีบรูและอาหรับ อักขระกว้าง และเครื่องหมายผสม และสะท้อนกลับบนหน้าจอแบบขวาไปซ้าย คำบรรยายที่มีตัวอักษรเน้นหนึ่งตัวต้องวาดด้วย `draw_runs` เพียงครั้งเดียว:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

สีมาจากสไตล์ชีต: `self.style` สำหรับตัววิดเจ็ต และ `self.part_style("row", selected=True)` สำหรับส่วน (part) ที่มีชื่อซึ่งวิดเจ็ตวาด (ดู[สไตล์ชีต](06-stylesheets.md)) [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) วาดทับลูก สำหรับการตกแต่งที่ต้องอยู่ด้านบน

## ต้นไม้

[`add(child)`](../../reference/navkit/widget.md#widgetadd) ต่อท้ายและคืนค่าลูก ลูกตัวสุดท้ายอยู่บนสุด [`remove(child)`](../../reference/navkit/widget.md#widgetremove) ถอดลูกและทุกสิ่งที่อยู่ใต้มันออก `parent` และ `children` เป็นไปตามชื่อ

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

ลูกยังสามารถรับพาเรนต์ผ่านคอนสตรักเตอร์ได้ด้วย: `Label(parent=dialog)`

## วงจรชีวิต: `mounted()` และ `unmounting()`

วิดเจ็ตอยู่ในสถานะ*เมานต์*ตราบเท่าที่อยู่ในต้นไม้ของแอปพลิเคชัน ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)) [`mounted()`](../../reference/navkit/widget.md#widgetmounted) ถูกเรียกเมื่อวิดเจ็ตเข้าร่วม (พาเรนต์ก่อน) และ [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ถูกเรียกก่อนที่มันจะออกไป (ลูกก่อน) ทั้งสองเป็นเมธอดแบบซิงโครนัสธรรมดา

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

เอฟเฟกต์ก็สร้างใน `mounted()` เช่นกัน และ `remove()` จะกำจัดเอฟเฟกต์เหล่านั้น (ดู[ค่ารีแอคทีฟ](04-reactive.md))

## โฟกัส

ปุ่มไปที่ [`Application.focused`](../../reference/navkit/application.md#applicationfocused) วิดเจ็ตที่ต้องการรับปุ่มจะตั้งค่า `can_focus = True` และรับแป้นพิมพ์ด้วย [`focus()`](../../reference/navkit/widget.md#widgetfocus) ส่วน [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) เลื่อนไปตามลำดับแท็บ (วิดเจ็ตที่มองเห็นและรับโฟกัสได้ ตามลำดับในต้นไม้)

ปุ่มจะไปที่วิดเจ็ตที่มีโฟกัสก่อน แล้วไปยังบรรพบุรุษแต่ละตัว จนกว่าตัวจัดการตัวใดจะคืนค่า `True` เมื่อไม่มีสิ่งใดได้รับโฟกัส ปุ่มจะไปถึงเฉพาะวิดเจ็ตรากเท่านั้น

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

ตั้งค่า `can_focus` ใน `__init__` หรือด้วยมาร์กอัป ห้ามตั้งเป็นแอตทริบิวต์ของคลาสแบบธรรมดา เพราะจะบดบังแอตทริบิวต์รีแอคทีฟ

## ปุ่มและเมาส์

`on_key` ได้รับ [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` คือปุ่มทั้งหมด (`"ctrl+shift+f6"`), `matches()` เปรียบเทียบกับข้อกำหนดปุ่ม, `char` คือข้อความที่พิมพ์ และ `is_printable` บอกว่าควรแทรกหรือไม่

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` ได้รับ [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) ใน**พิกัดของวิดเจ็ตเอง** มันคือรายงานเมาส์ทุกรายการ รวมถึงการเคลื่อนที่และล้อเมาส์ จึงต้องตรวจสอบ `action` และ `button` การดับเบิลคลิกมาถึงเป็น `DoubleClickEvent` (`on_double_click`) หลังการกดของมัน และการวางข้อความมาเป็น `PasteEvent` (`on_paste`) ซึ่งส่งไปตามเส้นทางโฟกัสเหมือนปุ่ม

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

ปุ่มที่ผูกกับคำสั่งเป็นเครื่องมือที่ดีกว่า `on_key` ยาว ๆ ดู[เหตุการณ์ คำสั่ง และปุ่ม](05-events-commands-keys.md)

## วิดเจ็ตโมดัลและโอเวอร์เลย์

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) เพิ่มวิดเจ็ตเป็นลูกตัวสุดท้ายของวิดเจ็ตราก อยู่เหนือทุกสิ่ง วิดเจ็ตที่มี `modal = True` จะรับอินพุตทั้งหมดขณะที่เมานต์อยู่: โฟกัสอยู่ภายในมัน การคลิกภายนอกไม่ไปถึงสิ่งใด และตารางปุ่มของแอปพลิเคชันเองจะหลีกทาง การลบมันออกจะคืนโฟกัสกลับ

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

กล่องโต้ตอบ หน้าต่าง และเมนู สร้างขึ้นบนกลไกนี้ `Dialog.execute()` ของ navml โอเวอร์เลย์ตัวเองและให้คำตอบเมื่อปิด ([กล่องโต้ตอบและตัวควบคุม](09-dialogs-and-controls.md)) เรขาคณิตของกล่องโต้ตอบต้องถูกผูกด้วยเหตุผลเดียวกับป๊อปอัปในตัวอย่างนี้

## เคอร์เซอร์

เคอร์เซอร์ของเทอร์มินัลจะแสดงเฉพาะในตำแหน่งที่วิดเจ็ตบนเส้นทางโฟกัสร้องขอ [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) คืนค่า `(x, y)` ในพิกัดของวิดเจ็ตเอง หรือ `None` รูปร่างของเคอร์เซอร์คือพร็อพเพอร์ตีสไตล์ [`caret`](../../reference/navkit/widget.md#widgetcaret)

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
