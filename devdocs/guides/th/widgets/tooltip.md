<!-- source: 9c2100ae9b4a -->
# Tooltip

กล่องที่ใช้แสดง `tooltip` ของวิดเจ็ต: navkit แสดงมันข้างตัวชี้เมาส์เมื่อเมาส์พักอยู่บนวิดเจ็ตที่มีคำแนะนำเครื่องมือ และเอาออกเมื่อมีอินพุตครั้งถัดไป Shift+F11 แสดงคำแนะนำเครื่องมือของตำแหน่งที่แป้นพิมพ์อยู่ สำหรับเทอร์มินัลที่ไม่รายงานตัวชี้ที่พักอยู่ และสำหรับผู้ที่ไม่ใช้เมาส์ คุณให้ข้อความ แอปพลิเคชันสร้างกล่องให้

![กล่องโต้ตอบที่ช่องทำเครื่องหมายช่องที่สองมีโฟกัส และแสดงคำแนะนำเครื่องมือของมันอยู่ด้านล่าง](../../en/widgets/shots/tooltip.svg)

## ในมาร์กอัป

`tooltip` เป็นพร็อพเพอร์ตีของวิดเจ็ตทุกตัว จึงเป็นเพียงหนึ่งบรรทัดในทุกที่ที่ประกาศวิดเจ็ต:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Cluster รับคำแนะนำเครื่องมือหนึ่งข้อต่อหนึ่งรายการ (`tooltips`) รายการที่ไม่มีจะแสดง `tooltip` ของ Cluster เอง วิดเจ็ตที่ไม่มีคำแนะนำเครื่องมือจะแสดงสิ่งที่บรรพบุรุษที่ใกล้ที่สุดซึ่งมีคำแนะนำเครื่องมือบอกไว้

## ใน Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

ภาพนี้คือการกด Shift+F11 บนช่องทำเครื่องหมายช่องที่สอง: `app.show_focus_tooltip()` ทำแบบเดียวกันจากโค้ด วิดเจ็ตที่วาดหลายสิ่งจะตอบตามตำแหน่ง โดยเขียนทับ (override) `tooltip_at(x, y)` และบอกว่าแป้นพิมพ์อยู่ที่ใดในสิ่งเหล่านั้นด้วย `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## ปุ่มในคำแนะนำเครื่องมือ

สตริงธรรมดาแสดงตามที่เป็น รวมทั้งเครื่องหมายตัวหนอนทั้งหมด ดังนั้นพาธจึงไม่ต้อง escape เลย หากต้องการแยกปุ่มออกมาด้วยสี `key` ของคำแนะนำเครื่องมือ ให้สร้างข้อความด้วย `with_keys` ซึ่งทำให้มันเป็น `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## พร็อพเพอร์ตี

| บนวิดเจ็ตใดก็ได้ | คืออะไร |
|---|---|
| `tooltip` | สิ่งที่แสดงเมื่อเมาส์พักอยู่บนมัน `""` คือไม่มี |
| `tooltip_passes` | เมื่อไม่มีของตัวเอง จะให้บรรพบุรุษตอบแทนหรือไม่ เป็น `False` บนแถบเลื่อนของรายการ |
| `tooltip_at(x, y)` | คำแนะนำเครื่องมือที่จุดหนึ่งในพิกัดของมันเอง: คือ `tooltip` เว้นแต่จะถูกเขียนทับ |
| `tooltip_anchor()` | ตำแหน่งที่แป้นพิมพ์อยู่ในมัน สำหรับ Shift+F11: เครื่องหมายแทรก ถ้าไม่มีก็มุม |

| บนแอปพลิเคชัน | คืออะไร |
|---|---|
| `tooltip_delay` | จำนวนมิลลิวินาทีที่ตัวชี้ต้องพักก่อนกล่องจะแสดง |
| `show_focus_tooltip()` | แสดงคำแนะนำเครื่องมือของตำแหน่งแป้นพิมพ์ทันที เป็น `False` เมื่อไม่มี |

วิดเจ็ต `Tooltip` เองมี `text` (หนึ่งบรรทัดต่อหนึ่ง `\n`) และ `anchor` ซึ่งเป็นช่องของตัวชี้ มันวางตัวเองไว้ต่ำลงหนึ่งช่องและไปทางขวาของจุดยึด หรือไปทางซ้ายหรือด้านบนเมื่อจะเลยขอบ และตัดบรรทัดที่กว้างกว่าหน้าจอ ส่วน `::key` ของมันกำหนดสีของปุ่มที่ระบุชื่อไว้ใน `Markup`

## ดูเพิ่มเติม

- [`Tooltip` ในเอกสารอ้างอิงไลบรารี](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md) กล่องที่หายไปเอง
- [Widget](widget.md) ที่ซึ่ง `tooltip` ถูกประกาศ
