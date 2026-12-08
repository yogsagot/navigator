<!-- source: a4f4642c6a46 -->
# `.nml` ভাষা

একটি `.nml` ডকুমেন্ট একটি উইজেট ক্লাস ঘোষণা করে: তার প্রপার্টি, তার চাইল্ড ও সেগুলো কীভাবে বসানো হবে, এবং ইভেন্টের প্রতি এক লাইনের প্রতিক্রিয়া। বিল্ড এটিকে Python-এ পরিণত করে ([কম্পোনেন্ট](08-components.md) দেখুন)। সিনট্যাক্স ইন্ডেন্টেশন-ভিত্তিক, Kivy-র মতো; মডেলটি QML-এর: উইজেটের একটি ট্রি, যার প্রপার্টির মানগুলো এমন এক্সপ্রেশন যা সবসময় হালনাগাদ থাকে।

## একটি সম্পূর্ণ ডকুমেন্ট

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

ওপর থেকে নিচে: Python ইমপোর্ট, একটি `#:` ডক কমেন্ট, ক্লাস ও তার বেসের নাম দেওয়া রুট ব্লক, একটি ঘোষিত প্রপার্টি, বেসের ঘোষণা করা প্রপার্টি সেট করা তিনটি লাইন, তারপর তিনটি চাইল্ড, প্রতিটি নিজস্ব একটি ব্লক।

## লেক্সিক্যাল নিয়ম

- ব্লক তৈরি হয় স্পেস দিয়ে ইন্ডেন্টেশনে। ট্যাব একটি এরর।
- যে লাইন `:` দিয়ে শেষ হয় এবং তারপর কিছু নেই, সেটি একটি ব্লক খোলে।
- একটি লজিক্যাল লাইন পরের লাইনে চলে শুধু ততক্ষণ, যতক্ষণ কোনো বন্ধনী খোলা থাকে, Python-এর মতো।
- `#` কমেন্ট শুরু করে শুধু তখনই, যখন তার পরে একটি স্পেস, লাইনের শেষ বা `:` আসে, তাই `style:` ব্লকে `#1e1e2e` একটি রং।
- কোনো ঘোষণা, প্রপার্টি লাইন বা চাইল্ডের ঠিক ওপরের `#:` লাইনগুলো তার ডকুমেন্টেশন। জেনারেটর এগুলো তার লেখা Python-এ কপি করে।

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

## ইমপোর্ট ও রুট ব্লক

একটি ডকুমেন্ট তার টাইপগুলোর নাম দেয় সাধারণ Python `from ... import ...` লাইন দিয়ে, যা হুবহু জেনারেট করা মডিউলে কপি হয়। `import *` ও `from __future__` বাতিল করা হয়।

রুট ব্লকের মাথা ক্লাসের নাম দেয়। `Name(Base):` একটি ইমপোর্ট করা ক্লাস থেকে ডিরাইভ করে; শুধু `Name:` ডিরাইভ করে [`Widget`](../../reference/navkit/widget.md#widget) থেকে।

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- রুট ব্লক কোনো `id` নেয় না: প্রতিটি এক্সপ্রেশনে এটি `root`।
- শুধু `Banner:` লিখুন, কখনো `Banner(Widget):` নয়; নাম দেওয়া বেস অবশ্যই ইমপোর্ট করা থাকতে হবে।
- চাইল্ডের টাইপ কোনো আর্গুমেন্ট ছাড়াই তৈরি করা যেতে হবে: একটি চাইল্ড ব্লক কম্পাইল হয়ে `Type(parent=self)` হয়।

## চাইল্ড ও id

একটি ব্লকের ভেতরে বড় হাতের অক্ষরে শুরু হওয়া মাথা একটি চাইল্ড উইজেট। একটি `id` সেটিকে রুটের একটি অ্যাট্রিবিউট বানায়, যা ডকুমেন্টের প্রতিটি এক্সপ্রেশন থেকে এবং Python অংশ থেকে পাওয়া যায়।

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

- একটি id ডকুমেন্টে অনন্য, এবং এটি রুটের কোনো প্রপার্টিকে আড়াল করতে পারবে না (`name` হলো `Widget.name`, তাই এটি বাতিল হয়)।
- Python-এ চাইল্ডটি হলো `prompt.query`।

## প্রপার্টি লাইন

`name: expression` একটি প্রপার্টি সেট করে। যে এক্সপ্রেশন রিঅ্যাক্টিভ কিছু পড়ে, তা একটি **বাইন্ডিং** হয়ে যায়: যা পড়েছে তা বদলালেই এটি আবার মূল্যায়ন হয়।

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

এক্সপ্রেশনের নামগুলো এই ক্রমে রিজলভ হয়:

| নাম | অর্থ |
|---|---|
| `self` | যে উইজেটে লাইনটি আছে |
| `parent` | সেই উইজেটের প্যারেন্ট |
| `root` | ডকুমেন্ট যে কম্পোনেন্ট ঘোষণা করে |
| উইজেটের নিজের একটি প্রপার্টি (`width`, `text`) | সেই প্রপার্টি |
| একটি `id` | রুটের সেই চাইল্ড |
| অন্য যেকোনো কিছু | একটি গ্লোবাল: একটি বিল্টইন বা একটি ইমপোর্ট |

শুধু একটি নাম প্রথমে উইজেটের নিজের প্রপার্টি বোঝায়: একটি `Label`-এর নিচে `text` হলো লেবেলের ক্যাপশন, এমনকি `id: text` থাকলেও। চাইল্ডটিতে পৌঁছাতে `root.text` লিখুন।

যে লাইন রিঅ্যাক্টিভ কিছুই পড়ে না, তা সাধারণ অ্যাসাইনমেন্ট (`width: 11`)। যে লাইন একটি ইমপোর্ট করা মডিউল বা অবজেক্ট পড়ে (`SETTINGS.interface.clock`), তা বাইন্ড করা হয়, কারণ সেটি বদলাতে পারে।

## একবার সেট: `name = expression`

`:`-এর বদলে `=` এক্সপ্রেশনটি একবার মূল্যায়ন করে, উইজেট তৈরির সময়, এবং ফলটি অ্যাসাইন করে। এটি এমন প্রপার্টির জন্য ব্যবহার করুন যা উইজেট নিজে পরে বদলায় (প্যানেলের পাথ, উইন্ডোর আয়তক্ষেত্র), যা একটি বাইন্ডিং নিষেধ করত।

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

চালু বাইন্ডিংয়ের ওপর মান অ্যাসাইন করলে এরর ওঠে, তাই যা কিছু একটি প্রপার্টি ধরে চলাফেরা করে, তা সেটিকে বাইন্ড করতে পারবে না।

## ঘোষণা

পাঁচটি ডিরেক্টিভ লাইন রুটের ক্লাসে জিনিস ঘোষণা করে। সবগুলোই রুট ব্লকের লাইন।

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

- `property`-র মানগুলো এক্সপ্রেশন; টাইপ ডিফল্ট মান থেকে অনুমান করা হয়।
- `style_property`-র মানগুলো স্টাইলশিটের মান, Python নয়: `auto | none`, `0`, `true`।
- `alias`-এর লক্ষ্য হলো `id.attribute`, এক স্তর গভীর। একটি অ্যালিয়াসের মাধ্যমে অ্যাসাইন করা বাইন্ডিং অ্যালিয়াস করা উইজেটের প্রেক্ষিতে মূল্যায়ন হয়।
- `class`-কে এমন একটি অ্যাট্রিবিউটের নাম দিতে হবে যা বেসে আগে থেকেই আছে, এবং এর মান শুধু ইমপোর্টগুলো ব্যবহার করতে পারে।
- `event Submitted` ক্লাসটিকে একটি `emits` এন্ট্রি ও একটি হ্যান্ডলার নাম, `on_submitted`, দেয়। যে ইভেন্ট Python অংশ পাঠায়, তা Python-এই ঘোষণা করা হয়, কখনো দুই জায়গায় নয়।

## হ্যান্ডলার

একটি উইজেটে `on_<event>: statement` হলো এক লাইনের হ্যান্ডলার। এর একমাত্র আর্গুমেন্ট `event`; এটি সবসময় ইভেন্টটি গ্রহণ করে নেয়। `await` চলে।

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

- একটি লাইন শুধু সেই ইভেন্ট সামলাতে পারে যা উইজেটের ক্লাস পাঠায় (`Button` পাঠায় `ClickEvent`, তাই `on_click`)।
- এক স্টেটমেন্টের চেয়ে লম্বা যেকোনো কিছু Python অংশের একটি মেথড, যাকে লাইনটি ডাকে।
- হ্যান্ডলার থেকে একটি ডায়ালগ বক্স শুরু করতে সেটি `spawn`-কে দিন: `on_click: root.spawn(root.edit_link())`। হ্যান্ডলারের ভেতরে কখনো ডায়ালগের জন্য await করবেন না।

`id` থাকা প্রতিটি চাইল্ড তার ক্লাসের পাঠানো প্রতিটি ইভেন্টের জন্য একটি `on_<id>_<event>` মেথডও পায়। জেনারেট করা মেথডটি কিছুই করে না; Python অংশে এটি ওভাররাইড করুন:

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

সেই চাইল্ডে একটি স্পষ্ট `on_click:` লাইন `on_browse_click` পথটিকে প্রতিস্থাপন করে।

## চাইল্ডের ইনলাইন রূপ

একটি চাইল্ডের মাথা তার প্রপার্টিগুলো কীওয়ার্ড আর্গুমেন্ট হিসেবে বহন করতে পারে। প্রতিটি সেই প্রপার্টি লাইনে পরিণত হয় যার প্রতিনিধিত্ব করে, তাই ফল ব্লক রূপের মতোই। এরপরও একটি বডি আসতে পারে।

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

মাথায় যা চলে না: `id=`, `on_*=`, এবং ব্লকগুলো (`style`, `keys`, `anchors`, `when`)। রুট ব্লকের কোনো ইনলাইন রূপ নেই।

## `style:`

যেকোনো উইজেটে একটি `style:` ব্লক হলো শুধু সেই উইজেটের জন্য স্টাইলশিট ডিক্লারেশনের একটি সেট। বিল্ডের সময় এটি যাচাই হয়; `$variables` রিজলভ হয় প্রোগ্রাম চলার সময়। [স্টাইলশিট](06-stylesheets.md) দেখুন।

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

শুধু রুটে: কম্পোনেন্টের কী টেবিল, কী স্পেক থেকে কমান্ড।

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` একটি কর্ড: পরপর দুটি কী। [ইভেন্ট, কমান্ড ও কী](05-events-commands-keys.md) দেখুন।

## `commands:`

শুধু রুটে: এই কম্পোনেন্ট যে কমান্ডগুলো সামলায়, প্রতিটির জন্য একটি স্টেটমেন্ট। একটি কমান্ডের নিচে `enabled:` ও `checked:` লাইন বলে দেয় কখন এটি চলতে পারে এবং মেনু এতে টিক দেয় কি না।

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

প্রতিটি লাইন কম্পাইল হয়ে সেই মেথড হয় যেখানে কমান্ডটি পৌঁছায় (`on_zoom_window`, `on_clear`)। যে হ্যান্ডলারের একাধিক স্টেটমেন্ট লাগে, বা যাকে কমান্ড ফিরিয়ে দিতে হয়, সেটি Python-এই থাকে।

## `anchors:`

একটি উইজেট কোথায় বসে, তা প্রান্ত দিয়ে বলা। বিল্ড এগুলোকে `x`/`y`/`width`/`height` বাইন্ডিংয়ে পরিণত করে।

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

| কী | অর্থ |
|---|---|
| `left`, `top` | প্যারেন্টের শুরুর প্রান্ত থেকে ভেতরের দূরত্ব |
| `right`, `bottom` | প্যারেন্টের শেষ প্রান্ত থেকে ভেতরের দূরত্ব; একা থাকলে উইজেট তার আকার বজায় রাখে |
| `after: id + gap`, `below: id + gap` | একটি সিবলিংয়ের শেষ প্রান্ত ছাড়িয়ে ততটা দূরে |
| `before: id + gap`, `above: id + gap` | একটি সিবলিংয়ের শুরুর প্রান্তের ততটা আগে |
| একই অক্ষে একটি শুরু ও একটি শেষ | দুটির মধ্যে প্রসারিত |
| `fill: N` | চারটি দূরত্বই |
| `center: horizontal`, `vertical`, `both` | প্যারেন্টের মাঝখানে |

অ্যাঙ্কর করা দিক প্রপার্টি লাইন হিসেবেও লেখা যায় না। একটি লেআউটের চাইল্ডদের লেআউটই বসায়, এবং তারা কোনো অ্যাঙ্কর নেয় না।

## `when` ব্লক

`when CONDITION:` এমন প্রপার্টি লাইন ধারণ করে (এবং সর্বোচ্চ একটি `anchors:` ব্লক), যা শর্ত সত্য থাকা পর্যন্ত উইজেটের নিজের লাইনগুলো প্রতিস্থাপন করে। এটি যে প্রতিটি লাইন প্রতিস্থাপন করে, তা এর বাইরেও লেখা থাকতে হবে।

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

একাধিক `when` ব্লক থাকলে: প্রথম যেটির শর্ত সত্য, সেটি জেতে।

## সংরক্ষিত নাম

- `self`, `root`, `parent` ও `event` প্রতিটি এক্সপ্রেশনে কিছু বোঝায়; কোনো id, প্রপার্টি বা ইমপোর্ট এই নামগুলো নিতে পারে না।
- `when` একটি কীওয়ার্ড; কোনো প্রপার্টি বা id-র নাম এটি হতে পারে না।
- জেনারেটর নিজের জন্য যা লেখে তার সবই `_` দিয়ে শুরু হয়, তাই অন্য যেকোনো নাম মুক্ত।

## ক্যাপশন অনুবাদ হয়

`text`, `title`, `label_text`, `items` বা `prompt`-কে দেওয়া একটি স্ট্রিং লিটারাল স্বয়ংক্রিয়ভাবে অনুবাদ হয় এবং ভাষা বদলালে তা অনুসরণ করে। অন্য প্রপার্টির স্ট্রিং (`key:`, `history_id:`) নাম, এবং যেমন লেখা তেমনই থাকে। [অনুবাদ ও ডান থেকে বাঁয়ে লেখা](13-i18n.md) দেখুন।
