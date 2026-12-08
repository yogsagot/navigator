<!-- source: a4f4642c6a46 -->
# `.nml` لینگویج

ایک `.nml` دستاویز ایک ویجٹ کلاس کا اعلان کرتی ہے: اس کی پراپرٹیز، اس کے چائلڈ ویجٹس اور ان کی جگہ، اور ایونٹس پر ایک لائن کے ردِعمل۔ بلڈ اسے Python میں بدل دیتا ہے (دیکھیں [کمپوننٹس](08-components.md))۔ سنٹیکس Kivy کی طرح انڈینٹیشن پر مبنی ہے؛ ماڈل QML والا ہے: ویجٹس کا ایک درخت جن کی پراپرٹیز کی قدریں ایسے ایکسپریشن ہیں جو ہمیشہ تازہ رہتے ہیں۔

## ایک مکمل دستاویز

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

اوپر سے نیچے تک: Python امپورٹس، ایک `#:` دستاویزی تبصرہ، روٹ بلاک جو کلاس اور اس کی بیس کلاس کا نام لیتا ہے، ایک اعلان شدہ پراپرٹی، تین لائنیں جو بیس کلاس کی اعلان شدہ پراپرٹیز سیٹ کرتی ہیں، اور پھر تین چائلڈ ویجٹس، ہر ایک اپنا الگ بلاک۔

## لغوی قواعد

- بلاک انڈینٹیشن سے بنتے ہیں، اسپیس کے ساتھ۔ ٹیب ایک ایرر ہے۔
- جو لائن `:` پر ختم ہو اور اس کے بعد کچھ نہ ہو، وہ ایک بلاک کھولتی ہے۔
- منطقی لائن صرف تب تک جاری رہتی ہے جب تک کوئی قوس کھلی ہو، جیسے Python میں۔
- `#` تبصرہ صرف تب شروع کرتا ہے جب اس کے بعد اسپیس، لائن کا اختتام یا `:` آئے، اس لیے `style:` بلاک میں `#1e1e2e` ایک رنگ ہے۔
- کسی ڈیکلریشن، پراپرٹی لائن یا چائلڈ کے بالکل اوپر کی `#:` لائنیں اس کی دستاویز ہیں۔ جنریٹر انہیں اپنے لکھے ہوئے Python میں نقل کر دیتا ہے۔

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

## امپورٹس اور روٹ بلاک

دستاویز اپنی ٹائپس کے نام عام Python کی `from ... import ...` لائنوں سے لیتی ہے، جو جنریٹ شدہ ماڈیول میں جوں کی توں نقل ہوتی ہیں۔ `import *` اور `from __future__` رد کر دیے جاتے ہیں۔

روٹ بلاک کا سر کلاس کا نام لیتا ہے۔ `Name(Base):` کسی امپورٹ شدہ کلاس سے اخذ ہوتا ہے؛ اکیلا `Name:` [`Widget`](../../reference/navkit/widget.md#widget) سے اخذ ہوتا ہے۔

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- روٹ بلاک کوئی `id` نہیں لیتا: ہر ایکسپریشن میں وہ `root` ہے۔
- اکیلا `Banner:` لکھیں، کبھی `Banner(Widget):` نہیں؛ جس بیس کلاس کا نام لیا جائے اسے امپورٹ ہونا چاہیے۔
- چائلڈ کی ٹائپ بغیر کسی آرگیومنٹ کے بن سکنی چاہیے: چائلڈ بلاک `Type(parent=self)` میں کمپائل ہوتا ہے۔

## چائلڈ ویجٹس اور ids

کسی بلاک کے اندر بڑے حرف سے شروع ہونے والا سر ایک چائلڈ ویجٹ ہے۔ `id` اسے روٹ کا ایٹریبیوٹ بنا دیتی ہے، جو دستاویز کے ہر ایکسپریشن اور Python والے نصف سے قابلِ رسائی ہوتا ہے۔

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

- id دستاویز میں منفرد ہوتی ہے اور روٹ کی کسی پراپرٹی کو چھپا نہیں سکتی (`name` دراصل `Widget.name` ہے، اس لیے وہ رد ہو جاتی ہے)۔
- Python میں یہ چائلڈ `prompt.query` ہے۔

## پراپرٹی لائنیں

`name: expression` کوئی پراپرٹی سیٹ کرتا ہے۔ جو ایکسپریشن کوئی بھی ری ایکٹو چیز پڑھے وہ **بائنڈنگ** بن جاتا ہے: جب بھی اس کی پڑھی ہوئی چیز بدلے، وہ دوبارہ evaluate ہوتا ہے۔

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

ایکسپریشن میں نام اس ترتیب سے حل ہوتے ہیں:

| نام | مطلب |
|---|---|
| `self` | وہ ویجٹ جس پر یہ لائن ہے |
| `parent` | اس ویجٹ کا پیرنٹ |
| `root` | وہ کمپوننٹ جس کا اعلان دستاویز کرتی ہے |
| خود ویجٹ کی کوئی پراپرٹی (`width`، `text`) | وہ پراپرٹی |
| کوئی `id` | روٹ کا وہ چائلڈ |
| باقی سب کچھ | گلوبل: کوئی builtin یا امپورٹ |

اکیلا نام پہلے ویجٹ کی اپنی پراپرٹی کا مطلب رکھتا ہے: `Label` کے نیچے `text` لیبل کا کیپشن ہے، چاہے کوئی `id: text` موجود ہو۔ چائلڈ تک پہنچنے کے لیے `root.text` لکھیں۔

جو لائن کوئی ری ایکٹو چیز نہ پڑھے وہ سادہ اسائنمنٹ ہے (`width: 11`)۔ جو لائن کوئی امپورٹ شدہ ماڈیول یا آبجیکٹ پڑھے (`SETTINGS.interface.clock`) وہ بائنڈ ہوتی ہے، کیونکہ وہ بدل سکتا ہے۔

## ایک بار سیٹ کرنا: `name = expression`

`:` کے بجائے `=` ایکسپریشن کو صرف ایک بار، ویجٹ بنتے وقت، evaluate کرتا ہے اور نتیجہ اسائن کر دیتا ہے۔ اسے ایسی پراپرٹی کے لیے استعمال کریں جسے ویجٹ خود بعد میں بدلتا ہے (پینل کا راستہ، ونڈو کا مستطیل)، جس کی بائنڈنگ اجازت نہیں دیتی۔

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

زندہ بائنڈنگ پر اسائن کرنا ایکسیپشن پھینکتا ہے، اس لیے جو چیز کسی پراپرٹی کو نیویگیٹ کرتی ہے اسے بائنڈ نہیں ہونا چاہیے۔

## ڈیکلریشنز

پانچ ہدایتی لائنیں روٹ کی کلاس پر چیزوں کا اعلان کرتی ہیں۔ یہ سب روٹ بلاک کی لائنیں ہیں۔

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

- `property` کی قدریں ایکسپریشن ہیں؛ ٹائپ ڈیفالٹ سے اخذ ہوتی ہے۔
- `style_property` کی قدریں اسٹائل شیٹ کی قدریں ہیں، Python نہیں: `auto | none`، `0`، `true`۔
- `alias` کے ہدف `id.attribute` ہوتے ہیں، صرف ایک سطح گہرے۔ عرف (alias) کے ذریعے اسائن کی گئی بائنڈنگ عرف رکھنے والے ویجٹ کے لحاظ سے evaluate ہوتی ہے۔
- `class` کو کسی ایسے ایٹریبیوٹ کا نام لینا چاہیے جو بیس کلاس میں پہلے سے ہو، اور اس کی قدر صرف امپورٹس استعمال کر سکتی ہے۔
- `event Submitted` کلاس کو ایک `emits` اندراج اور ہینڈلر کا نام `on_submitted` دیتا ہے۔ جو ایونٹ Python والا نصف بھیجتا ہے اس کا اعلان Python ہی میں ہوتا ہے، دونوں جگہ کبھی نہیں۔

## ہینڈلر

کسی ویجٹ پر `on_<event>: statement` ایک لائن کا ہینڈلر ہے۔ اس کا واحد آرگیومنٹ `event` ہے؛ یہ ایونٹ کو ہمیشہ استعمال کر لیتا ہے۔ `await` کی اجازت ہے۔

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

- لائن صرف وہی ایونٹ سنبھال سکتی ہے جو ویجٹ کی کلاس بھیجتی ہے (`Button` بھیجتا ہے `ClickEvent`، اس لیے `on_click`)۔
- ایک اسٹیٹمنٹ سے لمبی کوئی بھی چیز Python والے نصف میں ایک میتھڈ ہوتی ہے، جسے یہ لائن کال کرتی ہے۔
- ہینڈلر سے ڈائیلاگ باکس شروع کرنے کے لیے اسے `spawn` کے حوالے کریں: `on_click: root.spawn(root.edit_link())`۔ ہینڈلر کے اندر کبھی ڈائیلاگ باکس کا await نہ کریں۔

`id` والے ہر چائلڈ کو اس کی کلاس کے بھیجے جانے والے ہر ایونٹ کے لیے ایک `on_<id>_<event>` میتھڈ بھی ملتا ہے۔ جنریٹ شدہ میتھڈ کچھ نہیں کرتا؛ اسے Python والے نصف میں اوور رائیڈ کریں:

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

اس چائلڈ پر صریح `on_click:` لائن `on_browse_click` والے راستے کی جگہ لے لیتی ہے۔

## چائلڈ کی ان لائن شکل

چائلڈ کا سر اپنی پراپرٹیز کو کی ورڈ آرگیومنٹس کی صورت میں ساتھ لے سکتا ہے۔ ہر ایک اسی پراپرٹی لائن میں بدل جاتا ہے جس کی وہ نمائندگی کرتا ہے، اس لیے نتیجہ بلاک والی شکل جیسا ہی ہوتا ہے۔ اس کے بعد بھی باڈی آ سکتی ہے۔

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

سر پر اجازت نہیں: `id=`، `on_*=`، اور بلاک (`style`، `keys`، `anchors`، `when`)۔ روٹ بلاک کی کوئی ان لائن شکل نہیں۔

## `style:`

کسی بھی ویجٹ پر `style:` بلاک صرف اسی ویجٹ کے لیے اسٹائل شیٹ ڈیکلریشنز کا مجموعہ ہے۔ اس کی جانچ بلڈ کے وقت ہوتی ہے؛ `$variables` پروگرام چلنے پر حل ہوتے ہیں۔ دیکھیں [اسٹائل شیٹس](06-stylesheets.md)۔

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

صرف روٹ پر: کمپوننٹ کا کلیدی جدول، کلیدی تفصیل سے کمانڈ تک۔

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` ایک کورڈ (chord) ہے: باری باری دو کلیدیں۔ دیکھیں [ایونٹس، کمانڈز اور کلیدیں](05-events-commands-keys.md)۔

## `commands:`

صرف روٹ پر: وہ کمانڈز جنہیں یہ کمپوننٹ سنبھالتا ہے، ہر ایک کے لیے ایک اسٹیٹمنٹ۔ کسی کمانڈ کے نیچے `enabled:` اور `checked:` لائنیں بتاتی ہیں کہ وہ کب چل سکتی ہے اور آیا مینو اس پر ٹک لگاتا ہے۔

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

ہر لائن اس میتھڈ میں کمپائل ہوتی ہے جس تک کمانڈ پہنچائی جاتی ہے (`on_zoom_window`، `on_clear`)۔ جس ہینڈلر کو ایک سے زیادہ اسٹیٹمنٹ درکار ہوں، یا جسے کمانڈ سے انکار کرنا ہو، وہ Python ہی میں رہتا ہے۔

## `anchors:`

ویجٹ کہاں ہے، کناروں کی صورت میں بیان کیا گیا۔ بلڈ انہیں `x`/`y`/`width`/`height` بائنڈنگز میں بدل دیتا ہے۔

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

| کلید | مطلب |
|---|---|
| `left`، `top` | پیرنٹ کے ابتدائی کنارے سے فاصلہ |
| `right`، `bottom` | پیرنٹ کے آخری کنارے سے فاصلہ؛ اکیلے ہوں تو ویجٹ اپنا سائز برقرار رکھتا ہے |
| `after: id + gap`، `below: id + gap` | کسی سبلنگ کے آخری کنارے سے اتنا آگے |
| `before: id + gap`، `above: id + gap` | کسی سبلنگ کے ابتدائی کنارے سے اتنا پہلے |
| ایک محور پر ایک ابتدا اور ایک اختتام | دونوں کے درمیان پھیل جاتا ہے |
| `fill: N` | چاروں فاصلے |
| `center: horizontal`، `vertical`، `both` | پیرنٹ کے وسط میں |

جو طرف اینکر ہو اسے پراپرٹی لائن کے طور پر بھی نہیں لکھا جا سکتا۔ لے آؤٹ کے چائلڈ ویجٹس کو لے آؤٹ رکھتا ہے اور وہ اینکر نہیں لیتے۔

## `when` بلاک

`when CONDITION:` ایسی پراپرٹی لائنیں (اور زیادہ سے زیادہ ایک `anchors:` بلاک) رکھتا ہے جو شرط پوری ہونے تک ویجٹ کی اپنی لائنوں کی جگہ لیتی ہیں۔ جس لائن کی جگہ یہ لیتا ہے اسے اس کے باہر بھی لکھا ہونا چاہیے۔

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

کئی `when` بلاک ہوں تو وہ پہلا جیتتا ہے جس کی شرط پوری ہو۔

## مخصوص نام

- `self`، `root`، `parent` اور `event` ہر ایکسپریشن میں کوئی معنی رکھتے ہیں؛ کوئی id، پراپرٹی یا امپورٹ یہ نام نہیں لے سکتا۔
- `when` ایک کی ورڈ ہے؛ کسی پراپرٹی یا id کا یہ نام نہیں ہو سکتا۔
- جنریٹر اپنے لیے جو کچھ لکھتا ہے وہ `_` سے شروع ہوتا ہے، اس لیے باقی ہر نام آزاد ہے۔

## کیپشنز کا ترجمہ ہوتا ہے

`text`، `title`، `label_text`، `items` یا `prompt` کو دی گئی سٹرنگ لٹرل کا خود بخود ترجمہ ہوتا ہے اور وہ زبان کی تبدیلی کے ساتھ بدلتی ہے۔ دوسری پراپرٹیز کی سٹرنگز (`key:`، `history_id:`) نام ہیں اور جیسے لکھی گئی ہیں ویسی رہتی ہیں۔ دیکھیں [ترجمہ اور دائیں سے بائیں متن](13-i18n.md)۔
