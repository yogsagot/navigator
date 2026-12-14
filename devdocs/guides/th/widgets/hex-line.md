<!-- source: 3ba862d1356b -->
# HexLine

ไบต์ของข้อความในอีกบรรทัดหนึ่งในรูปคู่เลขฐานสิบหก ซึ่งแก้ไขเป็นเลขฐานสิบหก: `THexLine` ของ DOS Navigator ที่กล่อง *ค้นหา* ของตัวดูวางไว้ใต้บรรทัด *ค้นหา* มันแสดงและแก้ไขข้อความของ [InputLine](input-line.md) ที่ `link` ของมันระบุ การพิมพ์ในบรรทัดใดก็ตามจะเปลี่ยนทั้งสองบรรทัด

![กล่องโต้ตอบที่มีบรรทัดข้อความ และใต้บรรทัดนั้นคือข้อความเดียวกันในรูปไบต์เลขฐานสิบหก](../../en/widgets/shots/hex-line.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## ใน Python

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` เก็บไบต์ ไบต์เหล่านี้คือข้อความในการเข้ารหัส `encoding` แต่การแก้ไขแบบเลขฐานสิบหกอาจสร้างไบต์ที่ไม่ใช่ข้อความในการเข้ารหัสนั้น (`FF` ใน UTF-8): `data` เก็บไบต์เหล่านั้นไว้ และบรรทัดข้อความแสดง `U+FFFD` แทนสิ่งที่ถอดรหัสไม่ได้ เมื่อสิ่งที่คุณต้องการคือไบต์ ให้อ่าน `data` ไม่ใช่ข้อความ

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `link` | `None` | `InputLine` ที่บรรทัดนี้แสดงข้อความของมัน ในมาร์กอัปคือ `id` จากเอกสารเดียวกัน |
| `encoding` | `"utf-8"` | การเข้ารหัสของข้อความเป็นไบต์ |
| `data` | `b""` | ไบต์ ซึ่งถูกแทนที่ทั้งก้อนในทุกการแก้ไข |
| `cursor` | `0` | ไบต์ที่เคอร์เซอร์อยู่ |
| `low` | `False` | เคอร์เซอร์อยู่บนนิบเบิลล่างของไบต์หรือไม่ |

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| `0`-`9`, `A`-`F` | กำหนดนิบเบิลบน แล้วนิบเบิลล่าง แล้วเลื่อนต่อไป ถ้าเลยจุดสิ้นสุด จะเพิ่มไบต์ `00` ก่อน |
| Left, Right | เลื่อนทีละนิบเบิล |
| Backspace | ลบไบต์ก่อนหน้า (ไบต์ใต้เคอร์เซอร์ ถ้าอยู่บนนิบเบิลล่างของมัน) |
| Delete | ลบไบต์ใต้เคอร์เซอร์ |
| Up | ตัวควบคุมก่อนหน้า เหมือน Shift+Tab |

ปุ่มที่พิมพ์เป็นอักขระได้อื่น ๆ จะถูกกลืนหายไป Tab, Enter และ Esc เป็นของกล่องโต้ตอบ เคอร์เซอร์ทั้งสองเคลื่อนตามกัน และบรรทัดนี้ยังคงเรียงจากซ้ายไปขวาบนหน้าจอที่กลับด้าน

## ดูเพิ่มเติม

- [`HexLine` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
