<!-- source: 312ba75240ee -->
# Cluster

สิ่งที่คอลัมน์ของ[ช่องทำเครื่องหมาย](check-boxes.md)และคอลัมน์ของ[ปุ่มตัวเลือก](radio-buttons.md)มีร่วมกัน คือ `TCluster` ของ Turbo Vision: [Control](control.md) ที่วาดรายการของตัวเองเอง แต่ละรายการเป็นป้าย (caption) ที่มีเครื่องหมายอยู่ด้านหน้า เลื่อนไปมาระหว่างรายการด้วยปุ่มลูกศร และตอบสนองตัวอักษรของทุกรายการ สร้างคลาสย่อยของมันสำหรับตัวเลือกที่มีกฎของตัวเอง สิ่งที่เครื่องหมายของรายการแสดงและสิ่งที่ Space ทำกับรายการคือความแตกต่างทั้งหมดของคลาสย่อย

![กล่องโต้ตอบที่เลือกท็อปปิงได้สองอย่างจากห้าอย่าง เมื่อเลือกครบสองแล้ว ที่เหลือจะเป็นสีเทา](../../en/widgets/shots/cluster.svg)

## ในมาร์กอัป

คลาสย่อยที่เขียนด้วย Python วางในมาร์กอัปได้เหมือนคลัสเตอร์ของไลบรารี และ `items` ของมันถูกแปลแบบเดียวกับของคลัสเตอร์เหล่านั้น:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

เมื่อคลาสของคุณอยู่ในโมดูลของตัวเองแล้ว ให้อิมพอร์ตคลาสนั้นแทน (`from myapp.picks import Picks`)

## ใน Python

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

คลาสฐานทำส่วนที่เหลือ: ปุ่มลูกศรข้ามรายการที่เป็นสีเทา การคลิกหรือตัวอักษรเลือกรายการนั้นไม่ได้ และเครื่องหมายมาจากหน้าตาของแอปพลิเคชัน (`[X]`, `(•)` หรือกล่อง) คลัสเตอร์ที่เตี้ยกว่าจำนวนรายการจะต่อรายการไปยังคอลัมน์ที่สอง

ตัวเลือก (selector) แบบชนิดจับคู่ตามชื่อคลาสตลอดทั้งลำดับชั้น ดังนั้น `Cluster::item:disabled` จึงทำให้รายการที่เลือกไม่ได้เป็นสีเทาอยู่แล้ว ส่วนสีของมันเป็นสิ่งที่คลาสกำหนดเอง ในที่นี้ใช้สีคลัสเตอร์ของกล่องโต้ตอบ:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

ถ้าสร้างคลาสย่อยจาก `CheckBoxes` แทน คุณจะได้หน้าตาของมันมาด้วย

## สิ่งที่คลาสย่อยเขียนทับ (override)

| เมธอด | คำตอบของคลาสฐาน | สิ่งที่ตัดสิน |
|---|---|---|
| `chosen(index)` | `False` | รายการนั้นเปิดอยู่หรือไม่ |
| `toggle(index)` | ไม่ทำอะไร | สิ่งที่ Space การคลิก หรือตัวอักษรของรายการทำ |
| `mark_index(index)` | `1` ถ้าถูกเลือก มิฉะนั้น `0` | แสดงเครื่องหมายใดในห้าแบบ: `[ ]`, `[X]`, `[?]`, `( )`, `(•)` |
| `mark_states(index)` | `{"checked": chosen}` | สถานะที่ใช้จัดสไตล์ส่วน `::mark` |
| `item_enabled(index)` | บิตของมันใน `enable_mask` | เลือกรายการนั้นได้หรือไม่ |

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `items` | `[]` | ป้ายของรายการ แต่ละป้ายมี `~letter~` ได้ตามต้องการ |
| `value` | `0` | สิ่งที่ถูกเลือก ความหมายของมันขึ้นกับคลาสย่อย (บิตต่อรายการ หรือดัชนี) |
| `sel` | `0` | รายการที่คีย์บอร์ดอยู่ การย้ายไปไม่ใช่การเลือก |
| `enable_mask` | `-1` | บิตต่อรายการ: บิตที่ถูกล้างทำให้รายการเป็นสีเทา |
| `tooltips` | `[]` | หนึ่งข้อความต่อรายการ ตรงกับ `items` ส่วน `""` จะใช้ `tooltip` ของคลัสเตอร์แทน |
| `look` (สไตล์) | `auto` | เครื่องหมาย: `auto` ตามแอปพลิเคชัน หรือชุดที่ระบุชื่อ |

ส่วน (part): `::item`, `::mark` และ `::shortcut` พร้อม `:selected` (รายการที่คีย์บอร์ดอยู่ขณะมีโฟกัส) และ `:disabled` ปุ่ม: Up/Down เลื่อน, Left/Right เลื่อนไปหนึ่งคอลัมน์, Home/End, Space สลับสถานะ

## ดูเพิ่มเติม

- [`Cluster` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) และ [RadioButtons](radio-buttons.md) สองคลัสเตอร์ของไลบรารี
- [Control](control.md) คลาสฐานของมัน
