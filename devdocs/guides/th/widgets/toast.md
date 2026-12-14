<!-- source: 4c2eabd8dc21 -->
# Toast

ข้อความผ่านตา: กล่องเล็ก ๆ มีกรอบที่บอกว่ามีบางอย่างเกิดขึ้น เช่น การคัดลอกเบื้องหลังเสร็จแล้ว และหายไปเองหลังจากไม่กี่วินาทีหรือเมื่อคลิก มันไม่รับแป้นพิมพ์เลยและไม่รอคำตอบใด สำหรับสิ่งนั้นให้ใช้ [Dialog](dialog.md)

![ข้อความแจ้ง (toast) ชื่อ Copy บอกว่า 12 files copied อยู่ที่มุมขวาล่างของหน้าจอ](../../en/widgets/shots/toast.svg)

## ในมาร์กอัป

ข้อความแจ้งถูกสร้างขึ้นเมื่อมีบางอย่างเกิดขึ้น จึงแสดงจากตัวจัดการ (handler) แทนที่จะประกาศไว้ แต่หน้าต่างก็ยังให้ข้อความแจ้งมีที่ของมันเองได้:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` คงข้อความแจ้งที่ประกาศไว้ไว้ตลอด ข้อความแจ้งที่หายไปเองจะถูกถอดออกจากทรี และมาร์กอัปจะไม่มีอะไรเหลือให้แสดงในครั้งต่อไป

## ใน Python

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

เพิ่มมันเข้าไปในวิดเจ็ตที่มันแสดงทับ ซึ่งมักเป็นรูท: `app.root.add(toast)` ความสูงและความกว้างของมันถูกผูก ไม่ใช่กำหนดค่า มิฉะนั้นเลย์เอาต์ของรูทจะทำให้มันใหญ่เท่าหน้าจอ ผูก `x` และ `y` ด้วยเพื่อให้มันอยู่ที่มุมเดิมเมื่อปรับขนาด มันนับ `seconds` ตั้งแต่ตอนที่ถูกเมานต์ และถอดตัวเองออกเมื่อครบเวลาหรือเมื่อถูกคลิก ให้ callable แก่ `gone` เพื่อรับรู้เมื่อมันหายไป เช่น เพื่อจัดกองข้อความแจ้งให้ชิดกัน:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` เอามันออกทันที

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `text` | `""` | สิ่งที่มันบอก ในบรรทัดเดียว |
| `title` | `""` | อยู่บนขอบด้านบน แบบเดียวกับชื่อของหน้าต่าง |
| `seconds` | `5.0` (`TOAST_SECONDS`) | อยู่บนจอนานเท่าใด `0.0` หรือน้อยกว่าคือจนกว่าจะถูกคลิก เป็น float: `seconds=0` จะถูกปฏิเสธ |
| `natural_width` | คำนวณ | ความกว้างที่มันต้องการ: ข้อความพร้อมช่องว่างและกรอบทั้งสองข้าง หรือพื้นที่ของชื่อ |
| `gone` | `None` | ถูกเรียกพร้อมกับข้อความแจ้งเมื่อมันหายไปแล้ว |

ความสูงของมันคือ 3 แถว การคลิกซ้ายบนมันจะปิดมัน สีของมันมาจากกฎ `Toast` ในสไตล์ชีต ซึ่งในธีมของ Navigator ใช้สีของคำแนะนำเครื่องมือ

## ดูเพิ่มเติม

- [`Toast` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md) กล่องอีกแบบที่มาและไปเอง
- [Dialog](dialog.md) สำหรับข้อความที่รอคำตอบ
