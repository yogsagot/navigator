<!-- source: 0c7682ce2495 -->
# OptionStrip

แถวของตัวเลือกของหน้าต่าง แต่ละตัวเป็นป้ายสั้น ๆ ในวงเล็บเหลี่ยม สว่างขึ้นขณะที่เปิดอยู่และสลับได้ด้วยการคลิก เหมือนที่ตัวแก้ไขและตัวดูมีอยู่บนกรอบด้านล่าง: `═[↩]═[¶]═` แต่ละรายการเป็นคำสั่ง: การที่มันสว่างหรือไม่คือคำตอบ `checks` ของคำสั่ง การที่มันเป็นสีเทาหรือไม่คือ `enables` ของมัน แถบและเมนูจึงไม่มีวันขัดแย้งกัน

![หน้าต่างที่มีแถบตัวเลือกบนกรอบด้านล่าง Wrap สว่างและ Hidden ไม่สว่าง](../../en/widgets/shots/option-strip.svg)

## ในมาร์กอัป

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

รายการเป็น `OptionItem` ซึ่งป้ายของมันเป็น callable จึงกำหนดจากครึ่งที่เขียนด้วยมือ หลังคอนสตรักเตอร์: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`

## ใน Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

แถบวาดเฉพาะรายการของมัน ไม่วาดอะไรระหว่างรายการ ดังนั้นเมื่ออยู่บนกรอบ เส้นของกรอบเองจะมองเห็นผ่านออกมา มันใช้สีของสิ่งที่มันอยู่ในนั้น สไตล์ชีตของไลบรารีไม่มีกฎที่แยกรายการที่สว่างออกจากรายการอื่น จึงต้องกำหนดกฎให้มันในที่ที่มันอยู่:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (ปุ่มของหน้าต่าง) และการคลิกที่ `[Wrap]` เรียกใช้คำสั่งเดียวกัน และแถบสว่างตามคำตอบเดียวกัน ไม่ต้องมีอะไรบอกมัน

## พร็อพเพอร์ตี

| พร็อพเพอร์ตี | ค่าเริ่มต้น | คืออะไร |
|---|---|---|
| `items` | `()` | `OptionItem` จากซ้ายไปขวา ต้องแทนที่ทั้งหมด ไม่เปลี่ยนในที่เดิม |
| `target` | `None` | ตัวเลือกเหล่านี้เป็นของใคร: วิดเจ็ตที่คำสั่งจากการคลิกเริ่มต้น และเป็นผู้ตอบ `checks` และ `enables` |
| `room` | `0` | จำนวนคอลัมน์ที่มีอยู่ รายการที่จะเกินจะถูกตัดออก โดยตัดตัวสุดท้ายก่อน |
| `used_width` | คำนวณ | พื้นที่ที่รายการที่แสดงอยู่ใช้ สำหรับผูกกับ `width` |

`OptionItem(command, label, lit=None, tooltip=None)`:

| ฟิลด์ | คืออะไร |
|---|---|
| `command` | คำสั่งที่การคลิกเรียกใช้ เป็นคลาสหรืออินสแตนซ์ก็ได้ |
| `label` | callable ที่ให้ข้อความระหว่างวงเล็บเหลี่ยม `""` จะตัดรายการออกไปก่อนชั่วคราว |
| `lit` | callable ที่เขียนทับ `checks` ของคำสั่ง: สว่างตามค่าแทนที่จะเป็นสวิตช์ |
| `tooltip` | callable ที่บอกว่ารายการนั้นคืออะไร ปุ่มที่ผูกกับคำสั่งของมันจะถูกเพิ่มต่อท้าย |

`option_label(word, (unicode, nerd), glyphs)` เลือกสัญลักษณ์ที่ระดับกลีฟของเทอร์มินัลวาดได้ หากไม่ได้ก็ใช้คำ ส่วน `::item` รับสถานะ `:checked` (เปิดอยู่) และ `:disabled` (คำสั่งของมันเรียกใช้ไม่ได้)

## ดูเพิ่มเติม

- [`OptionStrip` ในเอกสารอ้างอิงไลบรารี](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md) ซึ่งเป็นที่ที่กรอบของมันมักมีแถบนี้อยู่
- [เหตุการณ์ คำสั่ง และปุ่ม](../05-events-commands-keys.md) สำหรับ `checks` และ `enables`
