<!-- source: 52603f794f43 -->
# WindowManagerDialog

*หน้าต่าง > รายการ* (Alt+0): *ตัวจัดการหน้าต่าง* ของ DOS Navigator มันแสดงรายการหน้าต่างของ [Desktop](desktop.md) โดยเริ่มจากหน้าต่างบนสุด ใน [WindowList](window-list.md) ปุ่ม OK ตอบด้วยหน้าต่างที่อยู่ใต้เคอร์เซอร์ ปุ่ม *ปิด* จะปิดหน้าต่างนั้นและกล่องยังเปิดอยู่ตราบที่ยังมีหน้าต่างเหลือ

![Windows Manager แสดงรายการสามหน้าต่าง](../../en/widgets/shots/window-manager-dialog.svg)

เดสก์ท็อปเปิดมันเองสำหรับคำสั่ง `WindowManager` (Alt+0, Win+0) และนำหน้าต่างที่เลือกขึ้นมาด้านหน้า ดังนั้นโดยปกติแอปพลิเคชันไม่ต้องการอะไรมากไปกว่าปุ่มนั้น

## ในมาร์กอัป

เอกสารสืบทอดจากมันเพื่อเปลี่ยนข้อความที่มันแสดง หรือหน้าวิธีใช้ที่ปุ่ม *วิธีใช้* ของมันร้องขอ ในครึ่งที่เขียนด้วยมือ รายการคือ `windows` และปุ่มคือ `pick`, `shut`, `abandon` และ `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## ใน Python

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

เรียกใช้มันเหมือนกล่องโต้ตอบใด ๆ จากงาน (task) ที่ตัวจัดการเริ่มไว้ ไม่ใช่ await ภายในตัวจัดการ:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## พร็อพเพอร์ตี

| ชื่อ | คืออะไร |
|---|---|
| `desktop` | เดสก์ท็อปที่แสดงรายการหน้าต่าง เป็นอาร์กิวเมนต์ของคอนสตรักเตอร์ |
| `windows` | [WindowList](window-list.md) |
| `refresh()` | แสดงรายการหน้าต่างที่มองเห็นได้ของเดสก์ท็อปอีกครั้ง โดยเริ่มจากบนสุด |
| `accept()` | หน้าต่างที่อยู่ใต้เคอร์เซอร์: คำตอบของกล่องโต้ตอบ |
| `close_selected()` | ปิดหน้าต่างที่อยู่ใต้เคอร์เซอร์ โดยถามก่อนหากจำเป็น |

มันเป็น [Dialog](dialog.md) ขนาด 70 x 14 ที่สี่เหลี่ยมทุกรูปตรงกับต้นฉบับ ปุ่ม *ปิด* จะเป็นสีเทาขณะที่หน้าต่างใต้เคอร์เซอร์ไม่ใช่ `closable` และกล่องโต้ตอบจะปิดเมื่อหน้าต่างสุดท้ายปิด

## ปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Enter, Alt+K | ตอบด้วยหน้าต่างที่อยู่ใต้เคอร์เซอร์ |
| Alt+L | ปิดหน้าต่างนั้น |
| 1 .. 9 | ตอบด้วยหน้าต่างหมายเลขนั้น |
| Esc | ยกเลิก |
| Alt+H | วิธีใช้: คำสั่ง `Help` ของแอปพลิเคชัน |

## ดูเพิ่มเติม

- [`WindowManagerDialog` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [หน้าต่างและเมนู](../10-windows-and-menus.md)
