<!-- source: 4d80a046ef86 -->
# WindowList

รายการที่แต่ละแถวคือหน้าต่าง: `TWindowList` ของ DOS Navigator ซึ่งเป็นรายการภายใน[ตัวจัดการหน้าต่าง](window-manager-dialog.md) แต่ละแถวคือหมายเลขของหน้าต่างและ `list_name()` ของมัน เคอร์เซอร์อยู่บนหน้าต่างที่จะดำเนินการ จึงไม่ต้องรักษารายการคู่ขนานให้ตรงกัน

![รายการหน้าต่างสามหน้าต่างในกล่องโต้ตอบ แต่ละหน้าต่างมีหมายเลขของตัวเอง](../../en/widgets/shots/window-list.svg)

## ในมาร์กอัป

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

รายการถูกเติมจาก Python: `dialog.windows.show(desktop.windows())`

## ใน Python

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` แสดงรายการหน้าต่างเหล่านั้น โดยถาม `list_name()` จากหน้าต่างใหม่แต่ละหน้าต่างครั้งเดียว หน้าต่างที่ชื่อว่างจะถูกละไว้ `selected` คือหน้าต่างที่อยู่ใต้เคอร์เซอร์

## พร็อพเพอร์ตี

`WindowList` เป็น [ListViewer](list-viewer.md) โดย `items` ของมันคือหน้าต่าง

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `items` | `[]` | หน้าต่างที่แสดงในรายการ กำหนดผ่าน `show()` |
| `cursor` | `0` | แถวที่เคอร์เซอร์อยู่ |
| `selected` | | หน้าต่างที่อยู่ใต้เคอร์เซอร์ หรือ None |

## เหตุการณ์และปุ่ม

| ปุ่ม | ทำอะไร |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | เลื่อนเคอร์เซอร์ |
| Enter, ดับเบิลคลิก | ส่ง (emit) `ChosenEvent` โดย `node` ของมันคือหน้าต่าง |
| 1 .. 9 | เลือกหน้าต่างหมายเลขนั้นทันที |

## ดูเพิ่มเติม

- [`WindowList` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [หน้าต่างและเมนู](../10-windows-and-menus.md)
