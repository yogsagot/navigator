<!-- source: 2693d2f09389 -->
# Timer

วิดเจ็ตที่มองไม่เห็น ซึ่งยก `TimerEvent` ขึ้นทุก ๆ `interval` มิลลิวินาที ให้สิ่งที่มันอยู่ข้างในจัดการเป็น `on_timer` มันไม่วาดสิ่งใดและไม่ใช้พื้นที่: ใส่มันลงในต้นไม้ แล้วมันจะนับจังหวะตราบเท่าที่ถูกเมานต์อยู่

![กล่องโต้ตอบที่บอกว่าจะปิดใน 10 วินาที โดยข้อความถูกปรับให้ทันสมัยด้วยตัวจับเวลา](../../en/widgets/shots/timer.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

ตัวจับเวลาเปลี่ยนพร็อพเพอร์ตี และข้อความที่ผูกกับพร็อพเพอร์ตีนั้นจะเปลี่ยนตาม บรรทัด `on_timer:` ในมาร์กอัปคือคำสั่ง (statement) ที่ทำงานในทุกจังหวะ ถ้าต้องการระบุเมธอดแทน ให้กำหนด `id` ให้ตัวจับเวลา แล้วเขียน `on_<id>_timer` ในครึ่งที่เขียนด้วยมือ

## ใน Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` เดินทางออกไปจากตัวจับเวลาเหมือนเหตุการณ์อื่นที่ถูกส่ง (emit) ดังนั้นวิดเจ็ตที่ใกล้ที่สุดที่มี `on_timer` จะได้รับมัน คืนค่า `True` เพื่อบอกว่าจัดการแล้ว จังหวะหนึ่งถูกส่งผ่านคิวเหตุการณ์ ดังนั้นตัวจัดการจึงทำงานในชุด (batch) เหมือนของปุ่มกด และสิ่งที่มันเปลี่ยนจะถูกวาดในเฟรมถัดไป

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `interval` | `1000` | มิลลิวินาทีระหว่างเหตุการณ์ `0` หรือน้อยกว่าจะหยุดมัน การเปลี่ยนค่าจะเริ่มนับใหม่ |

| เหตุการณ์ | ตัวจัดการ | สิ่งที่ส่งมา |
|---|---|---|
| `TimerEvent` | `on_timer` | ไม่มี |

มันนับเฉพาะขณะถูกเมานต์: ตั้งแต่เมื่อมันเข้าร่วมต้นไม้ที่ทำงานอยู่ หรือตั้งแต่เมื่อแอปพลิเคชันเริ่ม สำหรับต้นไม้ที่ถูกเมานต์ไว้ก่อนแล้ว จนกระทั่งมันถูกนำออก การใส่มันกลับเข้าไปจะเริ่มนับใหม่ นาฬิกาของมันคือ `call_every` ของแอปพลิเคชัน ใช้สิ่งนั้นโดยตรงสำหรับการทำซ้ำที่ไม่ต้องใช้วิดเจ็ต

## ดูเพิ่มเติม

- [`Timer` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md) ซึ่งหมุนด้วยนาฬิกาเดียวกัน
- [เหตุการณ์ คำสั่ง และปุ่ม](../05-events-commands-keys.md) สำหรับวิธีที่เหตุการณ์ที่ถูกส่งเดินทาง
