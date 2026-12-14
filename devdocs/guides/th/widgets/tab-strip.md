<!-- source: 2c764be8188a -->
# TabStrip

แถวของแท็บ หนึ่งแท็บต่อหนึ่งเอกสาร แต่ละแท็บมีเครื่องหมายปิดของตัวเอง: สิ่งที่หน้าต่างตัวแก้ไขแสดงเหนือข้อความของมัน ต่างจาก [TabView](tab-view.md) ตรงที่มันไม่ได้เป็นเจ้าของหน้าใด ๆ มันเก็บป้ายและบอกสิ่งที่เมาส์ขอเป็นเหตุการณ์ หน้าต่างที่มันอยู่เป็นผู้สลับ ปิด และจัดลำดับเอกสารใหม่

![หน้าต่างที่มีแถวแท็บสามแท็บ แท็บที่สองถูกทำเครื่องหมายว่ายังไม่บันทึก](../../en/widgets/shots/tab-strip.svg)

## ในมาร์กอัป

`items` เป็นทูเพิลของ `TabItem` ซึ่งกำหนดจาก Python ส่วนมาร์กอัปวางแถบและจัดการเหตุการณ์ของมัน

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## ใน Python

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `items` | `()` | แท็บจากซ้ายไปขวา ในรูป `TabItem` แทนที่ทูเพิลเพื่อเปลี่ยนมัน |
| `current` | `-1` | ดัชนีของแท็บปัจจุบัน `-1` หมายถึงไม่มี |
| `first` | `0` | แท็บแรกที่มองเห็น สำหรับแถวที่ยาวเกินความกว้างของมัน |

`TabItem` คือ `caption`, `marked` (ยังไม่บันทึก: มี `☼` อยู่หน้าชื่อ) และ `tooltip`

ส่วน (part): `::tab` (`:selected` บนแท็บปัจจุบัน), `::close`, `::mark`, `::arrow`

| เมธอด | ทำอะไร |
|---|---|
| `reveal(index)` | เลื่อนให้แท็บ *index* อยู่ในมุมมอง |
| `scroll(delta)` | เลื่อนแถวไป *delta* แท็บ |
| `tab_at(x)` | แท็บที่อยู่ใต้คอลัมน์ *x* |

## เหตุการณ์

| เหตุการณ์ | เมื่อใด | ตัวจัดการ |
|---|---|---|
| `TabSelected(index)` | มีการกดแท็บ | `on_tab_selected` |
| `TabClosing(index)` | มีการคลิก `×` ของมัน | `on_tab_closing` |
| `TabMoved(old, new)` | แท็บที่กดค้างถูกลากผ่านครึ่งหนึ่งของแท็บข้างเคียง | `on_tab_moved` |

การคลิกขวาเปิดเมนูที่มี *ปิด*, *ปิดทั้งหมด* และ *ปิดทั้งหมดยกเว้นแท็บนี้* ซึ่งขอคำสั่ง `CloseTab`, `CloseAllTabs` และ `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) จากแถบออกไปด้านนอก: หน้าต่างเป็นผู้จัดการคำสั่งเหล่านั้น ล้อเมาส์และลูกศรเลื่อนแถวที่ยาวเกินความกว้าง

## ดูเพิ่มเติม

- [`TabStrip` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [เหตุการณ์ คำสั่ง และปุ่ม](../05-events-commands-keys.md)
