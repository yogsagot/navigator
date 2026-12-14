<!-- source: f2df04e013b9 -->
# FileDialog

กล่องโต้ตอบทั้งกล่องสำหรับระบุชื่อไฟล์ โดยพิมพ์เองหรือเลือกจากไดเรกทอรีที่อยู่: `TFileDialog` ของ DOS Navigator ประกอบด้วยบรรทัดชื่อพร้อมประวัติ [FileList](file-list.md) หนึ่งรายการสำหรับไดเรกทอรีและอีกหนึ่งรายการสำหรับไฟล์ ช่องแสดงข้อมูล และปุ่ม OK, *ยกเลิก* และ *วิธีใช้* เรียกใช้มันแล้วมันจะตอบเป็นพาธเต็ม หรือ `None`

![กล่องโต้ตอบไฟล์แสดงไดเรกทอรีของหนังสือเล่มหนึ่ง เคอร์เซอร์อยู่ที่ "notes.md"](../../en/widgets/shots/file-dialog.svg)

## ในมาร์กอัป

`FileDialog` เป็นคอมโพเนนต์มาร์กอัปในตัวเอง ดังนั้นกล่องโต้ตอบที่มีรูปแบบเดียวกันก็คือเอกสารที่สืบทอดจากมัน ลูกของมันคง id ไว้: `target` ([Field](field.md) สำหรับชื่อ), `dirs` และ `files` (รายการ), `info` (ช่องแสดงข้อมูล) และ `pick`, `abandon` และ `helper` (ปุ่ม)

```nml
from navml.widgets.dialog.file_dialog import FileDialog

#: Save a palette: the same dialog, its button called Save.
SavePaletteDialog(FileDialog):
    title: "Save palette"
```

```python
from navml.widgets.dialog.file_dialog import FileDialog


class SavePaletteDialog(FileDialog):  # the hand-written half
    def __init__(self, **kwargs) -> None:
        super().__init__(label="~F~ile name", wildcard="*.nss", ok_text="~S~ave", **kwargs)
```

## ใน Python

<!-- shot: 64x21 -->
```python
import os
import tempfile
import time
from pathlib import Path

from navml.widgets.dialog.file_dialog import FileDialog

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> FileDialog:
    with tempfile.TemporaryDirectory() as scratch:
        book = Path(scratch)
        for name in ("drafts", "images"):
            (book / name).mkdir()
        for name, size in (("chapter-1.md", 18_204), ("chapter-2.md", 21_977),
                           ("notes.md", 3_412), ("outline.txt", 960)):
            (book / name).write_bytes(b"x" * size)
            os.utime(book / name, (WHEN, WHEN))
        for name in ("drafts", "images"):
            os.utime(book / name, (WHEN, WHEN))
        # The dialog reads the directory here, in its constructor.
        return FileDialog(title="Open file", label="~F~ile name", history_id="open_file", directory=book)
```

ตัวอย่างสร้างไดเรกทอรีของตัวเองเพื่อให้ภาพเหมือนกันทุกที่ โปรแกรมจริงระบุไดเรกทอรีที่มีอยู่จริง:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` ถูก await จากงาน (task) ไม่ใช่ภายในตัวจัดการ (handler): ตัวจัดการเริ่มมันด้วย `self.spawn(open_file(app))` ([Dialog](dialog.md) อธิบายเหตุผล)

สิ่งที่ OK ทำขึ้นอยู่กับสิ่งที่บรรทัดชื่อระบุ โดยอ่านเทียบกับไดเรกทอรีที่แสดงอยู่:

- อักขระตัวแทน (`*.txt`) แสดงรายการไดเรกทอรีผ่านอักขระตัวแทนนั้น และกล่องโต้ตอบยังเปิดอยู่
- ไดเรกทอรีจะถูกแสดงรายการ และกล่องโต้ตอบยังเปิดอยู่
- ชื่อในไดเรกทอรีที่มีอยู่จริงจะปิดกล่องโต้ตอบพร้อมพาธนั้น
- สิ่งอื่นใดจะถูกรายงานข้อผิดพลาด และต้องพิมพ์บรรทัดใหม่อีกครั้ง

รายการใดที่มีคีย์บอร์ดอยู่จะใส่รายการที่เคอร์เซอร์ชี้ลงในบรรทัดชื่อและช่องแสดงข้อมูลขณะที่เคอร์เซอร์เลื่อน พาธเต็มจะถูกบันทึกในประวัติ `history_id` ดังนั้น `▐↓▌` ของบรรทัดจึงเปิดรายการไฟล์ที่เคยเปิดมาก่อนลงมา

## คอนสตรักเตอร์

| คีย์เวิร์ด | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `title` | `"Open file"` | ชื่อเรื่องของกรอบ |
| `label` | `"~N~ame"` | ชื่อเรียกของบรรทัดชื่อ |
| `history_id` | `""` | ประวัติที่บันทึกพาธเต็ม `▐↓▌` ของบรรทัดเปิดมันลงมา |
| `directory` | ไดเรกทอรีปัจจุบัน | ไดเรกทอรีที่แสดงเป็นอันดับแรก |
| `wildcard` | `"*"` | ไฟล์ใดบ้างที่แสดง |
| `hidden` | `False` | แสดงชื่อที่ขึ้นต้นด้วยจุดหรือไม่ |
| `ok_text` | `"O~K~"` | ป้ายของปุ่ม OK (*เปิด*, *บันทึก*) |
| `unlisted` | `None` | ตำแหน่งที่กล่องโต้ตอบนี้แสดงรายการไม่ได้ (ไดรฟ์ของโปรแกรมอื่น): รายการจะว่างเปล่า และบรรทัดจะถูกตอบตามที่พิมพ์ |

หลังการสร้าง `directory` และ `wildcard` คือสิ่งที่แสดงอยู่ และ `file_name()` คือบรรทัดในรูปพาธเต็ม

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Enter หรือดับเบิลคลิกในรายการ | OK |
| Tab, Shift+Tab | ตัวควบคุมถัดไปหรือก่อนหน้า รายการ *ไฟล์* ที่ว่างจะถูกข้าม |
| Left, Right | ตัวควบคุมก่อนหน้าหรือถัดไป ยกเว้นขณะที่บรรทัดชื่อมีคีย์บอร์ด |
| Down ในบรรทัดชื่อ | เปิดประวัติของมันลงมา |
| การพิมพ์ในรายการ | ค้นหาในรายการ ([FileList](file-list.md)) |
| F1, *วิธีใช้* | คำสั่ง `Help` ให้แอปพลิเคชันจัดการ |

## ดูเพิ่มเติม

- [`FileDialog` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
