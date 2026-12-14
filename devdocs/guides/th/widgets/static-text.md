<!-- source: ca0c83f4b971 -->
# StaticText

บล็อกข้อความที่ตัดบรรทัดได้และไม่รับแป้นพิมพ์เลย ตรงกับ `TStaticText` ของ Turbo Vision ถ้อยคำของกล่องโต้ตอบเองใส่ไว้ในนี้ ส่วนป้ายที่เป็นของตัวควบคุมและย้ายโฟกัสไปยังตัวควบคุมนั้นให้ใช้ [Label](label.md) แทน

![ข้อความคงที่ในกล่องโต้ตอบ: ย่อหน้าที่ตัดบรรทัดและบรรทัดที่จัดกึ่งกลาง](../../en/widgets/shots/static-text.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` สูงหนึ่งแถวเว้นแต่จะระบุเป็นอย่างอื่น: ให้ `height` แก่มันสำหรับข้อความที่ตัดบรรทัด

## ใน Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

เปลี่ยนสิ่งที่มันแสดงด้วยการกำหนดค่า `text` แล้วมันจะวาดใหม่

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `text` | `""` | ข้อความ อาจมีการขึ้นบรรทัดใหม่และส่วน `~A~` หนึ่งส่วน ซึ่งวาดด้วยสีของปุ่มลัด |
| `align` | `"left"` | `left`, `center` หรือ `right` สำหรับแต่ละบรรทัดแยกกัน |
| `wrap` | `False` | ตัดบรรทัดที่ยาวกว่าวิดเจ็ตไปยังบรรทัดถัดไป ถ้าปิด บรรทัดจะถูกตัดทิ้ง |
| `links` | `False` | เขียนที่อยู่ `http://` หรือ `https://` ในข้อความเป็นไฮเปอร์ลิงก์ที่เทอร์มินัลเปิดได้ |

## ดูเพิ่มเติม

- [`StaticText` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
