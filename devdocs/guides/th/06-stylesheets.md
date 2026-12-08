<!-- source: 315cf2589486 -->
# สไตล์ชีต

สีไม่เคยถูกเขียนไว้ในโค้ด วิดเจ็ตวาดด้วย `self.style` หรือ `self.part_style(...)` และสไตล์ชีต `.nss` เป็นผู้บอกว่าค่าเหล่านั้นคืออะไร ภาษานี้มีรูปแบบแบบ CSS: ตัวเลือก (selector) วงเล็บปีกกา และการสืบทอดแบบคาสเคด (cascade) ตามความเฉพาะเจาะจง (specificity)

## สไตล์ชีตหนึ่งชุด

```nss
/* Variables first; a theme redefines them. */
$surface: blue;
$accent: light_cyan;

Panel { fg: $accent; bg: $surface }
Panel:focused { bold: true }
Panel::row:selected { fg: black; bg: cyan }
Panel:active::row:selected { bg: light_cyan }
Dialog Button.default { fg: white }
#clock { fg: yellow; bg: black }
MenuBar, KeyBar { fg: black; bg: cyan }
```

การประกาศเป็นฟิลด์ของ [`Style`](../../reference/navkit/style.md#style) ได้แก่ `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike` หรือเป็นพร็อพเพอร์ตีที่วิดเจ็ตประกาศไว้ (ดูด้านล่าง) ค่าเป็นลิเทอรัล:

| ชนิด | การเขียน |
|---|---|
| ชื่อสี | `black` ... `light_gray`, `dark_gray` ... `white` (ชื่อสี VGA สิบหกชื่อ) |
| ดัชนีพาเล็ต | `0` ถึง `255` |
| สีจริง (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| สีของเทอร์มินัลเอง | `default` (ใช้กับ `fg` และ `bg`) |
| แฟล็ก | `true`, `false` |
| ตัวแปร | `$name` |

พร็อพเพอร์ตีที่ไม่รู้จัก ค่าที่อ่านไม่ได้ หรือตัวแปรที่ยังไม่ได้กำหนด เป็นข้อผิดพลาดที่ระบุบรรทัดไว้

## ตัวเลือก

| ตัวเลือก | ตรงกับ |
|---|---|
| `Panel` | วิดเจ็ตที่คลาสของมันหรือคลาสฐานชื่อ `Panel` |
| `.default` | วิดเจ็ตที่มีคลาสนั้นอยู่ใน `classes` |
| `:focused` | วิดเจ็ตที่แอตทริบิวต์ชื่อนั้นเป็นจริง (`focused`, `focus_within`, `hovered`, `inert` หรือแอตทริบิวต์รีแอคทีฟใด ๆ ของคุณเอง) |
| `:not(.hidden)` | นิเสธของตัวเลือกประกอบ |
| `#clock` | วิดเจ็ตที่ `name` เป็น `clock` |
| `Panel::row` | *ส่วน (part)* ที่วิดเจ็ตวาด ไม่ใช่วิดเจ็ต |
| `Dialog Button`, `Dialog > Button` | ลูกหลาน, ลูกโดยตรง |

ความเฉพาะเจาะจงเป็นแบบเดียวกับ CSS: ชื่อก่อน แล้วคลาสและสถานะ แล้วจึงชนิด หากเท่ากัน กฎที่โหลดทีหลังเป็นฝ่ายชนะ ไม่มี `!important`

`#name` ตรงกับ [`Widget.name`](../../reference/navkit/widget.md#widgetname) ซึ่งเป็นค่ารีแอคทีฟ ไม่ใช่ `id` ในมาร์กอัป วิดเจ็ตที่กฎอ้างชื่อถึงต้องมี `name: "clock"` ในมาร์กอัปของมัน

## การสืบทอดแบบคาสเคด

[`style`](../../reference/navkit/widget.md#widgetstyle) ของวิดเจ็ตเป็นค่าที่คำนวณ (computed) ตามลำดับนี้:

1. สไตล์ของวิดเจ็ตแม่ (ทุกฟิลด์ของ `Style` สืบทอดลงมา)
2. กฎที่ตรงกัน
3. [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) ของวิดเจ็ตเอง

วิดเจ็ตที่สไตล์ชีตไม่ได้พูดถึงเลยจะดูเหมือนคอนเทนเนอร์ของมัน `style` กำหนดค่าให้ไม่ได้ หากต้องการเปลี่ยนสไตล์ของวิดเจ็ตตัวเดียว ให้ทำผ่านสไตล์อินไลน์ของมัน หรือติดคลาสให้มัน:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

มีเพียงแอตทริบิวต์รีแอคทีฟเท่านั้นที่ทำให้สไตล์เปลี่ยน: `:state` ที่อ่านแอตทริบิวต์ธรรมดาจะตรงกันครั้งเดียวแล้วไม่ตรงอีกเลย

## ส่วน (part)

สิ่งที่วิดเจ็ตวาดแต่ไม่ได้เป็นวิดเจ็ตของตัวเอง เช่น แถวของรายการ หรือชื่อเรื่องของกรอบ เรียกว่าส่วน (part) วิดเจ็ตประกาศส่วนของมันและส่งสถานะของส่วนนั้นตอนวาด

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.style import BLUE, CYAN, WHITE, YELLOW
from navkit.stylesheet import parse
from navkit.widget import Widget


class Names(Widget):
    parts = ("row",)
    items: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    def render(self, surface):
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        for y, name in enumerate(self.items[: self.height]):
            style = self.part_style("row", selected=y == self.cursor, classes=[name.rsplit(".", 1)[-1]])
            surface.draw_text(0, y, name.ljust(self.width), style, self.width)


sheet = parse("""
Names { fg: white; bg: blue }
Names::row.py { fg: yellow }
Names::row:selected { bg: cyan }
""")
names = Names(width=20, height=5)
Application(names, stylesheet=sheet)  # attaching it to an application gives it the sheet
names.items = ("setup.py", "README.md")

assert names.style.fg == WHITE and names.style.bg == BLUE
assert names.part_style("row", selected=True, classes=["py"]).bg == CYAN
assert names.part_style("row", classes=["py"]).fg == YELLOW
```

- `part_style(part, *, classes=(), **states)` รับคลาสและสถานะของส่วนนั้น เฉพาะสถานะที่เป็นจริงเท่านั้นที่นับ
- ส่วนสืบทอดจากสไตล์ของวิดเจ็ตเอง และสถานะหรือคลาสของวิดเจ็ตเองสามารถจำกัดส่วนให้แคบลงได้: `Panel:active::row`, `EditWindow.modified::title`
- ชื่อส่วนที่วิดเจ็ตไม่ได้ระบุไว้ใน `parts` จะยกข้อยกเว้นในการวาดครั้งแรก
- หาสไตล์ของส่วนครั้งเดียวต่อแถวหรือต่อเฟรม ไม่ใช่ต่อเซลล์

## พร็อพเพอร์ตีของสไตล์

การตั้งค่าที่ไม่ใช่สี เช่น เส้นขอบ หรือชุดอักขระ คือ [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) ที่ประกาศบนวิดเจ็ตที่อ่านค่านั้น ค่าเริ่มต้นเป็นตัวกำหนดชนิด และ `values` จำกัดคีย์เวิร์ดให้อยู่ในชุดคำที่กำหนด พร็อพเพอร์ตีเหล่านี้ไม่สืบทอด

<!-- test -->
```python
from navkit.application import Application
from navkit.stylesheet import StyleProperty, parse
from navkit.widget import Widget


class Meter(Widget):
    meter_marks = StyleProperty("blocks", values=("blocks", "hashes"))

    def render(self, surface):
        mark = "#" if self.meter_marks == "hashes" else "█"
        surface.draw_text(0, 0, mark * 5, self.style)


meter = Meter(name="cpu")
Application(meter, stylesheet=parse("#cpu { meter_marks: hashes }"))
assert meter.meter_marks == "hashes"

other = Meter()
other.merge_style("meter_marks: blocks")
assert other.meter_marks == "blocks"
```

การอ่านพร็อพเพอร์ตีของสไตล์จะได้คำตอบจากการสืบทอดแบบคาสเคด การกำหนดค่าให้จะยกข้อยกเว้น สไตล์ชีตที่อ้างถึงพร็อพเพอร์ตีซึ่งไม่มีวิดเจ็ตที่อิมพอร์ตแล้วตัวใดประกาศไว้จะถูกปฏิเสธ ดังนั้น **สไตล์ชีตต้องถูกแยกวิเคราะห์หลังจากอิมพอร์ตวิดเจ็ตที่มันกำหนดสไตล์แล้ว** `Widget.border` (`single`, `double`, ...) และ `Widget.caret` (รูปร่างของเคอร์เซอร์) ประกาศไว้บนวิดเจ็ตทุกตัว

## ในมาร์กอัป

บล็อก `style:` ของคอมโพเนนต์คือสไตล์อินไลน์ของมัน เขียนด้วยไวยากรณ์ค่าแบบเดียวกับสไตล์ชีต รวมถึงตัวแปร:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## การโหลดสไตล์ชีตและธีม

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) อ่านสไตล์ชีตหนึ่งชุด ส่วน [`read(*paths)`](../../reference/navkit/stylesheet.md#read) และ [`load(pairs)`](../../reference/navkit/stylesheet.md#load) รวมหลายชุดตามลำดับ ตัวแปรจากทุกชุดจะถูกรวมก่อน โดยชุดที่มาทีหลังเป็นฝ่ายชนะ ดังนั้นธีมจึงเป็นสไตล์ชีตที่มีแต่การกำหนดตัวแปร ซึ่งโหลดหลังกฎ

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

วิดเจ็ตอาจนำสไตล์ชีตของตัวเองมาใน [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) ซึ่งจะควบคุมวิดเจ็ตนั้นและต้นไม้ย่อยของมันแทนสไตล์ชีตของแอปพลิเคชัน

กฎของ Navigator อยู่ใน `navigator/styles/navigator.nss` (พร้อม `attributes.nss`) และแต่ละธีมใน `navigator/styles/themes/` กำหนดตัวแปร `load_scheme(theme)` ใน `navigator/lib/appearance/scheme.py` อิมพอร์ตวิดเจ็ตแล้วอ่านไฟล์เหล่านั้นตามลำดับ:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` เลือกธีมตอนเริ่มโปรแกรม และ `--list-themes` แสดงรายชื่อธีม พาเล็ตใน *ตัวเลือก > สี* ของผู้ใช้และธีมที่บันทึกไว้อยู่ข้าง `navigator.ini`
