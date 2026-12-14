<!-- source: 1c0cf3dcafd1 -->
# Desktop

ชั้นที่หน้าต่างทั้งหลายอยู่ ตรงกับ `TDeskTop` ของ Turbo Vision แต่ไม่มีพื้นหลัง มันเก็บลำดับของหน้าต่าง (หน้าต่างบนสุดได้รับแป้นพิมพ์) ให้หมายเลข 1 ถึง 9 และรันคำสั่งของหน้าต่าง: ขยาย ถัดไป ปิด เรียงต่อกัน ซ้อนเหลื่อม และรายการหน้าต่าง เดสก์ท็อปไม่วาดสิ่งใดเอง ดังนั้นสิ่งที่อยู่ข้างหลังจึงปรากฏระหว่างหน้าต่าง ในที่นี้คือลายพื้นเดสก์ท็อปของ DOS Navigator

![หน้าต่างสองหน้าต่างซ้อนกันบนเดสก์ท็อป หน้าต่างที่สองอยู่ด้านบนและทำงานอยู่](../../en/widgets/shots/desktop.svg)

## ในมาร์กอัป

หน้าต่างที่ประกาศเป็นลูกของเดสก์ท็อปจะอยู่บนเดสก์ท็อปตั้งแต่ต้น โดยได้หมายเลขตามลำดับ และหน้าต่างสุดท้ายอยู่บนสุด สี่เหลี่ยมของหน้าต่างเป็นสถานะที่ผู้ใช้เปลี่ยนได้ จึงกำหนดด้วย `=` และไม่ผูก (bind) เด็ดขาด

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

วางเดสก์ท็อปไว้ในบริเวณที่หน้าต่างไปอยู่ได้ ซึ่งมักเต็มแถบระหว่างแถบเมนูกับแถบปุ่ม ขนาดของมันถูกผูกโดยผู้ที่วางมัน และหน้าต่างทุกหน้าต่างจะถูกดึงกลับมาบนเดสก์ท็อปเมื่อมันหดลง

## ใน Python

`open()` เพิ่มหน้าต่างไว้ด้านบน ให้หมายเลข และให้มันรับแป้นพิมพ์:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

จากนั้น ขณะที่แอปพลิเคชันทำงานอยู่:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## พร็อพเพอร์ตีและเมธอด

| ชื่อ | คืออะไร |
|---|---|
| `active_window` | หน้าต่างบนสุด ซึ่งได้รับแป้นพิมพ์ เป็น `None` บนเดสก์ท็อปที่ว่าง เป็นค่ารีแอคทีฟ |
| `open_windows` | หน้าต่างตามลำดับที่เปิดมา เป็นทูเพิลที่ถูกแทนที่ทุกครั้งที่หน้าต่างเปิดหรือปิด เป็นค่ารีแอคทีฟ: ผูกกับมันเพื่อแสดงรายการหน้าต่าง |
| `open(window)` | วางหน้าต่างไว้บนสุด ให้หมายเลข และให้มันรับแป้นพิมพ์ |
| `activate(window)` | ยกหน้าต่างขึ้นมา และคืนแป้นพิมพ์ให้ตัวควบคุมที่ได้รับแป้นพิมพ์ของมันครั้งล่าสุด |
| `close_window(window)` | เอาหน้าต่างออก หน้าต่างถัดไปจะทำงานแทน และหมายเลขจะเลื่อนชิดกัน |
| `windows()` | หน้าต่างทั้งหมด จากล่างขึ้นบน |
| `window_numbered(n)` | หน้าต่างหมายเลข *n* ถ้ามี |
| `next_window()`, `previous_window()` | ทำให้หน้าต่างถัดไปหรือก่อนหน้าทำงาน |
| `tile()`, `cascade()`, `close_all()` | หน้าต่าง > เรียงต่อกัน, ซ้อนเหลื่อม และปิดทั้งหมด ของ DOS Navigator |

## เหตุการณ์และปุ่ม

| เหตุการณ์ | เมื่อใด |
|---|---|
| `OpenedEvent` | มีหน้าต่างเปิดขึ้นขณะที่แอปพลิเคชันทำงาน |
| `EmptiedEvent` | หน้าต่างสุดท้ายถูกปิด |

| ปุ่ม | ทำอะไร |
|---|---|
| Ctrl+F5 | ปรับขนาดหรือย้ายหน้าต่างที่ทำงานอยู่ |
| Alt+Z | ขยายหน้าต่างที่ทำงานอยู่ |
| F9, Shift+F9 | หน้าต่างถัดไปหรือก่อนหน้า |
| Ctrl+F4 | ปิดหน้าต่างที่ทำงานอยู่ |
| Alt+0, Win+0 | รายการหน้าต่าง |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | หน้าต่างหมายเลขนั้น |

ปุ่มจะมาถึงเดสก์ท็อปหลังจากลูกของหน้าต่างที่ทำงานอยู่ได้รับไปก่อน ดังนั้นหน้าต่างอาจรับปุ่มใดไว้ใช้เองได้

## ดูเพิ่มเติม

- [`Desktop` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [หน้าต่างและเมนู](../10-windows-and-menus.md)
