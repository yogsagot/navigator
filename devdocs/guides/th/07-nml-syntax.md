<!-- source: a4f4642c6a46 -->
# ภาษา `.nml`

เอกสาร `.nml` ประกาศคลาสวิดเจ็ตหนึ่งคลาส ได้แก่ พร็อพเพอร์ตีของมัน วิดเจ็ตลูกและตำแหน่งที่วาง และการตอบสนองต่อเหตุการณ์แบบบรรทัดเดียว การบิลด์จะแปลงเอกสารเป็น Python (ดู [คอมโพเนนต์](08-components.md)) ไวยากรณ์อาศัยการเยื้องแบบเดียวกับของ Kivy ส่วนโมเดลเป็นแบบ QML: ต้นไม้ของวิดเจ็ตที่ค่าพร็อพเพอร์ตีเป็นนิพจน์ซึ่งอัปเดตอยู่เสมอ

## เอกสารฉบับเต็ม

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

จากบนลงล่าง: การอิมพอร์ตของ Python ความคิดเห็นเอกสาร `#:` บล็อก root ที่ระบุชื่อคลาสและคลาสฐาน พร็อพเพอร์ตีที่ประกาศหนึ่งตัว สามบรรทัดที่ตั้งค่าพร็อพเพอร์ตีซึ่งคลาสฐานประกาศไว้ แล้วตามด้วยวิดเจ็ตลูกสามตัว แต่ละตัวเป็นบล็อกของตัวเอง

## กฎด้านคำศัพท์

- บล็อกเกิดจากการเยื้องด้วยช่องว่าง แท็บเป็นข้อผิดพลาด
- บรรทัดที่ลงท้ายด้วย `:` และไม่มีอะไรตามหลังจะเปิดบล็อก
- บรรทัดเชิงตรรกะจะต่อเนื่องเฉพาะขณะที่ยังมีวงเล็บเปิดค้างอยู่ เช่นเดียวกับ Python
- `#` เริ่มความคิดเห็นก็ต่อเมื่อตามด้วยช่องว่าง ท้ายบรรทัด หรือ `:` เท่านั้น ดังนั้น `#1e1e2e` ในบล็อก `style:` จึงเป็นสี
- บรรทัด `#:` ที่อยู่เหนือการประกาศ บรรทัดพร็อพเพอร์ตี หรือวิดเจ็ตลูกโดยตรง คือเอกสารประกอบของสิ่งนั้น ตัวสร้างโค้ดจะคัดลอกบรรทัดเหล่านี้ไปไว้ใน Python ที่มันเขียน

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## การอิมพอร์ตและบล็อก root

เอกสารระบุชนิดที่ใช้ด้วยบรรทัด `from ... import ...` แบบ Python ปกติ ซึ่งถูกคัดลอกไปยังโมดูลที่สร้างขึ้นอัตโนมัติตามตัวอักษร `import *` และ `from __future__` จะถูกปฏิเสธ

ส่วนหัวของบล็อก root ระบุชื่อคลาส `Name(Base):` สืบทอดจากคลาสที่อิมพอร์ตมา ส่วน `Name:` เปล่า ๆ สืบทอดจาก [`Widget`](../../reference/navkit/widget.md#widget)

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- บล็อก root ไม่รับ `id`: มันคือ `root` ในทุกนิพจน์
- เขียน `Banner:` เปล่า ๆ ไม่ใช่ `Banner(Widget):` คลาสฐานที่ระบุชื่อต้องถูกอิมพอร์ต
- ชนิดของวิดเจ็ตลูกต้องสร้างได้โดยไม่มีอาร์กิวเมนต์ เพราะบล็อกลูกคอมไพล์เป็น `Type(parent=self)`

## วิดเจ็ตลูกและ id

ส่วนหัวที่ขึ้นต้นด้วยตัวพิมพ์ใหญ่ภายในบล็อกคือวิดเจ็ตลูก `id` ทำให้วิดเจ็ตลูกนั้นเป็นแอตทริบิวต์ของ root เข้าถึงได้จากทุกนิพจน์ในเอกสารและจากครึ่ง Python

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- id ต้องไม่ซ้ำกันภายในเอกสาร และต้องไม่บังพร็อพเพอร์ตีของ root (`name` คือ `Widget.name` จึงถูกปฏิเสธ)
- ใน Python วิดเจ็ตลูกนี้คือ `prompt.query`

## บรรทัดพร็อพเพอร์ตี

`name: expression` ตั้งค่าพร็อพเพอร์ตี นิพจน์ที่อ่านสิ่งใดก็ตามที่เป็นรีแอคทีฟจะกลายเป็น **การผูก (binding)**: นิพจน์นั้นถูกประเมินใหม่ทุกครั้งที่สิ่งที่มันอ่านเปลี่ยนไป

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

ชื่อในนิพจน์ถูกค้นหาตามลำดับนี้:

| ชื่อ | หมายถึง |
|---|---|
| `self` | วิดเจ็ตที่บรรทัดนั้นอยู่ |
| `parent` | วิดเจ็ตแม่ของวิดเจ็ตนั้น |
| `root` | คอมโพเนนต์ที่เอกสารประกาศ |
| พร็อพเพอร์ตีของวิดเจ็ตเอง (`width`, `text`) | พร็อพเพอร์ตีนั้น |
| `id` | วิดเจ็ตลูกตัวนั้นของ root |
| อย่างอื่นทั้งหมด | ชื่อระดับโกลบอล: builtin หรือสิ่งที่อิมพอร์ตมา |

ชื่อเปล่า ๆ หมายถึงพร็อพเพอร์ตีของวิดเจ็ตเองก่อน: ภายใต้ `Label` คำว่า `text` คือข้อความของป้ายชื่อนั้น แม้จะมี `id: text` อยู่ก็ตาม ให้เขียน `root.text` เพื่อเข้าถึงวิดเจ็ตลูก

บรรทัดที่ไม่ได้อ่านสิ่งใดที่เป็นรีแอคทีฟเป็นการกำหนดค่าธรรมดา (`width: 11`) บรรทัดที่อ่านโมดูลหรืออ็อบเจกต์ที่อิมพอร์ตมา (`SETTINGS.interface.clock`) จะถูกผูก เพราะสิ่งนั้นเปลี่ยนได้

## ตั้งค่าครั้งเดียว: `name = expression`

`=` แทน `:` จะประเมินนิพจน์ครั้งเดียวขณะสร้างวิดเจ็ต แล้วกำหนดผลลัพธ์ให้ ใช้กับพร็อพเพอร์ตีที่วิดเจ็ตเปลี่ยนเองในภายหลัง (เส้นทางของพาเนล สี่เหลี่ยมของหน้าต่าง) ซึ่งการผูกจะห้ามไว้

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

การกำหนดค่าทับการผูกที่ยังทำงานอยู่จะยกข้อยกเว้น ดังนั้นพร็อพเพอร์ตีที่วิดเจ็ตเปลี่ยนเองขณะนำทางต้องไม่ถูกผูก

## การประกาศ

มีบรรทัดคำสั่งพิเศษห้าแบบที่ประกาศสิ่งต่าง ๆ บนคลาสของ root ทั้งหมดเป็นบรรทัดในบล็อก root

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- ค่าของ `property` เป็นนิพจน์ ชนิดอนุมานจากค่าเริ่มต้น
- ค่าของ `style_property` เป็นค่าแบบสไตล์ชีต ไม่ใช่ Python: `auto | none`, `0`, `true`
- เป้าหมายของ `alias` คือ `id.attribute` ลึกเพียงชั้นเดียว การผูกที่กำหนดผ่านชื่อแฝงจะถูกประเมินเทียบกับวิดเจ็ตที่ประกาศชื่อแฝงนั้น
- `class` ต้องระบุแอตทริบิวต์ที่คลาสฐานมีอยู่แล้ว และค่าของมันใช้ได้เฉพาะสิ่งที่อิมพอร์ตมา
- `event Submitted` ให้คลาสมีรายการใน `emits` และชื่อตัวจัดการ `on_submitted` เหตุการณ์ที่ครึ่ง Python เป็นผู้ส่งให้ประกาศใน Python แทน ห้ามประกาศทั้งสองที่

## ตัวจัดการ

`on_<event>: statement` บนวิดเจ็ตคือตัวจัดการแบบบรรทัดเดียว อาร์กิวเมนต์เดียวของมันคือ `event` และมันรับเหตุการณ์ไว้เสมอ ใช้ `await` ได้

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- บรรทัดหนึ่งจัดการได้เฉพาะเหตุการณ์ที่คลาสของวิดเจ็ตส่ง (`Button` ส่ง `ClickEvent` จึงใช้ `on_click`)
- อะไรที่ยาวกว่าหนึ่งคำสั่ง (statement) ให้เป็นเมธอดในครึ่ง Python ซึ่งบรรทัดนั้นเรียกใช้
- หากต้องการเปิดกล่องโต้ตอบจากตัวจัดการ ให้ส่งไปให้ `spawn`: `on_click: root.spawn(root.edit_link())` ห้าม await กล่องโต้ตอบภายในตัวจัดการ

วิดเจ็ตลูกทุกตัวที่มี `id` จะได้เมธอด `on_<id>_<event>` สำหรับแต่ละเหตุการณ์ที่คลาสของมันส่ง เมธอดที่สร้างขึ้นอัตโนมัติไม่ทำอะไร ให้โอเวอร์ไรด์ในครึ่ง Python:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

บรรทัด `on_click:` ที่เขียนไว้อย่างชัดเจนบนวิดเจ็ตลูกนั้นจะแทนที่เส้นทาง `on_browse_click`

## รูปแบบวิดเจ็ตลูกแบบอินไลน์

ส่วนหัวของวิดเจ็ตลูกอาจมีพร็อพเพอร์ตีเป็นอาร์กิวเมนต์แบบคีย์เวิร์ด แต่ละตัวจะกลายเป็นบรรทัดพร็อพเพอร์ตีที่มันแทน ผลลัพธ์จึงเหมือนกับรูปแบบบล็อก และยังมีเนื้อบล็อกตามมาได้

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

สิ่งที่ใช้บนส่วนหัวไม่ได้: `id=`, `on_*=` และบล็อกต่าง ๆ (`style`, `keys`, `anchors`, `when`) บล็อก root ไม่มีรูปแบบอินไลน์

## `style:`

บล็อก `style:` บนวิดเจ็ตใดก็ได้คือชุดการประกาศแบบสไตล์ชีตสำหรับวิดเจ็ตนั้นเพียงตัวเดียว มันถูกตรวจสอบตอนบิลด์ ส่วน `$variables` ถูกแปลงค่าตอนโปรแกรมทำงาน ดู [สไตล์ชีต](06-stylesheets.md)

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

ใช้ได้บน root เท่านั้น: ตารางปุ่มของคอมโพเนนต์ จับคู่สเปกของปุ่มกับคำสั่ง

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` เป็นคอร์ด (chord): สองปุ่มกดต่อกัน ดู [เหตุการณ์ คำสั่ง และปุ่ม](05-events-commands-keys.md)

## `commands:`

ใช้ได้บน root เท่านั้น: คำสั่งที่คอมโพเนนต์นี้จัดการ คำสั่งละหนึ่ง statement บรรทัด `enabled:` และ `checked:` ใต้คำสั่งบอกว่าเมื่อใดคำสั่งทำงานได้ และเมนูจะแสดงเครื่องหมายถูกหรือไม่

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

แต่ละบรรทัดคอมไพล์เป็นเมธอดที่คำสั่งถูกส่งไปถึง (`on_zoom_window`, `on_clear`) ตัวจัดการที่ต้องใช้มากกว่าหนึ่ง statement หรือต้องปฏิเสธคำสั่ง ให้คงไว้ใน Python

## `anchors:`

ตำแหน่งที่วิดเจ็ตอยู่ บอกในรูปของขอบ การบิลด์จะแปลงเป็นการผูก `x`/`y`/`width`/`height`

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| คีย์ | หมายถึง |
|---|---|
| `left`, `top` | ระยะเยื้องจากขอบเริ่มต้นของวิดเจ็ตแม่ |
| `right`, `bottom` | ระยะเยื้องจากขอบปลายของวิดเจ็ตแม่ หากใช้เดี่ยว ๆ วิดเจ็ตจะคงขนาดเดิม |
| `after: id + gap`, `below: id + gap` | ห่างเลยขอบปลายของวิดเจ็ตพี่น้องไปเท่านั้น |
| `before: id + gap`, `above: id + gap` | ห่างก่อนถึงขอบเริ่มต้นของวิดเจ็ตพี่น้องเท่านั้น |
| ขอบเริ่มต้นและขอบปลายบนแกนเดียวกัน | ยืดระหว่างสองขอบนั้น |
| `fill: N` | ระยะเยื้องทั้งสี่ด้าน |
| `center: horizontal`, `vertical`, `both` | อยู่กึ่งกลางของวิดเจ็ตแม่ |

ด้านที่ยึดด้วย anchor แล้วเขียนเป็นบรรทัดพร็อพเพอร์ตีซ้ำอีกไม่ได้ วิดเจ็ตลูกของเลย์เอาต์ถูกวางโดยเลย์เอาต์และไม่รับ anchor

## บล็อก `when`

`when CONDITION:` บรรจุบรรทัดพร็อพเพอร์ตี (และบล็อก `anchors:` ได้ไม่เกินหนึ่งบล็อก) ซึ่งแทนที่บรรทัดของวิดเจ็ตเองขณะที่เงื่อนไขเป็นจริง ทุกบรรทัดที่มันแทนที่ต้องเขียนไว้นอกบล็อกด้วย

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

หากมีหลายบล็อก `when` บล็อกแรกที่เงื่อนไขเป็นจริงเป็นฝ่ายชนะ

## ชื่อสงวน

- `self`, `root`, `parent` และ `event` มีความหมายในทุกนิพจน์ id พร็อพเพอร์ตี หรือการอิมพอร์ตใดจะใช้ชื่อเหล่านี้ไม่ได้
- `when` เป็นคีย์เวิร์ด พร็อพเพอร์ตีหรือ id ใดจะใช้ชื่อนี้ไม่ได้
- ทุกอย่างที่ตัวสร้างโค้ดเขียนไว้ใช้เองขึ้นต้นด้วย `_` ชื่ออื่นทั้งหมดจึงใช้ได้อิสระ

## ข้อความบนหน้าจอถูกแปล

สตริงลิเทอรัลที่กำหนดให้ `text`, `title`, `label_text`, `items` หรือ `prompt` จะถูกแปลโดยอัตโนมัติและเปลี่ยนตามเมื่อเปลี่ยนภาษา สตริงของพร็อพเพอร์ตีอื่น (`key:`, `history_id:`) เป็นชื่อและคงไว้ตามที่เขียน ดู [การแปลและข้อความขวาไปซ้าย](13-i18n.md)
