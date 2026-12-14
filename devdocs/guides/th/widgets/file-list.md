<!-- source: cef12f25ee01 -->
# FileList

รายการหนึ่งของกล่องโต้ตอบไฟล์ ซึ่งเป็นรายการไฟล์หรือรายการไดเรกทอรีของมัน: `TFileList` และ `TDirectoryList` ของ DOS Navigator มันเป็น [ListViewer](list-viewer.md) ของเรคคอร์ด `FileItem` ชื่อของไดเรกทอรีลงท้ายด้วย `/` และการพิมพ์จะค้นหาในรายการ ข้าง ๆ มันมี `FileInfoPane` ซึ่งเป็นสองบรรทัดใต้รายการของกล่องโต้ตอบไฟล์ที่บอกว่ารายการอยู่ที่ใดและเคอร์เซอร์อยู่บนอะไร

![ไดเรกทอรีและไฟล์ในสองรายการ โดยบานข้อมูลด้านล่างอธิบาย "notes.md"](../../en/widgets/shots/file-list.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileList
from navml.widgets.dialog.label import Label

#: Pick a file from one directory.
PickDialog(Dialog):
    modal_width: 50
    modal_height: 16
    title: "Pick a file"

    Label:
        x: 2
        y: 2
        width: dirs.width
        text: "~D~irectories"
        link: dirs

    FileList:
        id: dirs
        framed: False
        x: 3
        y: 3
        width: 14
        height: 6

    Label:
        x: 19
        y: 2
        width: files.width
        text: "~F~iles"
        link: files

    FileList:
        id: files
        framed: False
        x: 20
        y: 3
        height: 6
        anchors:
            right: 3

    FileInfoPane:
        id: info
        y: 9
        height: 2
        anchors:
            left: 1
            right: 1
```

รายการถูกเติมจาก Python ด้วย `show(items)` ซึ่งแสดงรายการตั้งแต่ด้านบนและเริ่มการค้นหาใหม่ Enter หรือการดับเบิลคลิกจะส่ง (emit) `ChosenEvent` พร้อมรายการนั้น ซึ่งไปถึงครึ่งที่เป็น Python ในชื่อ `on_files_chosen` และ `on_dirs_chosen` บานข้อมูลจะแสดงตามสิ่งที่โปรแกรมใส่ไว้ใน `item` ของมัน [FileDialog](file-dialog.md) คือทั้งหมดนี้ที่ต่อเชื่อมกันไว้แล้ว

## ใน Python

<!-- shot: 54x18 -->
```python
import time

from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileItem, FileList
from navml.widgets.dialog.label import Label

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> Dialog:
    dialog = Dialog(title="Pick a file", modal_width=50, modal_height=16)
    dirs = FileList(parent=dialog, x=3, y=3, width=14, height=6, framed=False)
    files = FileList(parent=dialog, x=20, y=3, width=27, height=6, framed=False)
    Label(parent=dialog, x=2, y=2, width=14, text="~D~irectories", link=dirs)
    Label(parent=dialog, x=19, y=2, width=27, text="~F~iles", link=files)
    info = FileInfoPane(parent=dialog, x=1, y=9, width=48, height=2)

    dirs.show([FileItem("..", True, 0, WHEN), FileItem("drafts", True, 0, WHEN), FileItem("images", True, 0, WHEN)])
    files.show([
        FileItem("chapter-1.md", False, 18_204, WHEN),
        FileItem("chapter-2.md", False, 21_977, WHEN),
        FileItem("notes.md", False, 3_412, WHEN),
        FileItem("outline.txt", False, 960, WHEN),
    ])
    files.cursor = 2
    info.path = "/home/ann/book/*"
    info.item = files.selected
    return dialog
```

โดยปกติโปรแกรมจะอ่านไดเรกทอรีจริงด้วย `scan(directory, wildcard, hidden)` ซึ่งให้คำตอบทั้งสองส่วน: ไฟล์ที่ตรงกับอักขระตัวแทน เรียงตามชื่อ และไดเรกทอรีโดยมี `..` อยู่ก่อน มันรอดิสก์ จึงต้องอ่านบนเธรด เช่นเดียวกับที่ `FileDialog` ทำผ่าน [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `items` | `[]` | `FileItem` ที่แสดงอยู่ เติมด้วย `show()` |
| `search` | `""` | สิ่งที่พิมพ์ไว้เพื่อค้นหาในรายการ |
| `framed`, `cursor`, `page_keys` | | เหมือนของ [ListViewer](list-viewer.md) |

`FileItem(name, is_dir, size=0, mtime=0.0)` คือสิ่งที่รายการเก็บและบานข้อมูลแสดง

`FileInfoPane`:

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `path` | `""` | บรรทัดแรก: ไดเรกทอรีและอักขระตัวแทนที่แสดงอยู่ |
| `item` | `None` | รายการที่อธิบายในบรรทัดที่สอง: ชื่อ ขนาดหรือ *ไดเรกทอรี* และวันที่ |
| `name_width` | `12` | ความกว้างของคอลัมน์ชื่อ: ชื่อที่ยาวที่สุดในรายการ อย่างน้อยสิบสอง |

วิธีที่บานข้อมูลเขียนวันที่คือ `FileInfoPane.stamp` ซึ่งเป็นฟังก์ชันของวินาที (`DD-MM-YY HH:MM` เว้นแต่แอปพลิเคชันจะแทนที่มันบนคลาส)

## เหตุการณ์และปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| การพิมพ์ | ย้ายไปยังรายการแรกที่ขึ้นต้นเช่นนั้น ไม่สนตัวพิมพ์เล็กหรือใหญ่ ตัวอักษรที่ไม่มีรายการใดขึ้นต้นด้วยจะถูกเพิกเฉย |
| Backspace | ถอนตัวอักษรสุดท้ายที่ค้นหาออก |
| Up, Down, PgUp, PgDn, Home, End | เลื่อนไปมาเหมือนในรายการ และเริ่มการค้นหาใหม่ |
| Enter, ดับเบิลคลิก | ส่ง `ChosenEvent(item)` (`on_chosen` หรือ `on_<id>_chosen` บนพาเรนต์) |

## ดูเพิ่มเติม

- [`FileList` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [กล่องโต้ตอบและตัวควบคุม](../09-dialogs-and-controls.md)
