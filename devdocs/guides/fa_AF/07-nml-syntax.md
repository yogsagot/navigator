<!-- source: a4f4642c6a46 -->
# زبان `.nml`

یک سند `.nml` یک کلاس ویجت را اعلام می‌کند: ویژگی‌هایش، فرزندانش و چگونگی جای‌گیری آن‌ها، و واکنش‌های یک‌سطری به رویدادها. ساخت (build) آن را به Python تبدیل می‌کند (ببینید [مؤلفه‌ها](08-components.md)). نحو آن مانند Kivy بر پایهٔ تورفتگی است؛ مدل آن از QML است: درختی از ویجت‌ها که مقدار ویژگی‌هایشان عبارت‌هایی است که همیشه به‌روز می‌مانند.

## یک سند کامل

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

از بالا به پایین: importهای Python، یک توضیح مستند `#:`، بلوک ریشه که کلاس و کلاس پایه‌اش را نام می‌برد، یک ویژگی اعلام‌شده، سه سطر که ویژگی‌هایی را که کلاس پایه اعلام کرده مقدار می‌دهند، و سپس سه فرزند که هر یک بلوکی جداگانه است.

## قواعد لغوی

- بلوک‌ها با تورفتگی و با فاصله ساخته می‌شوند. نویسهٔ Tab خطاست.
- سطری که به `:` ختم شود و پس از آن چیزی نباشد، یک بلوک را باز می‌کند.
- یک سطر منطقی، مانند Python، تنها تا وقتی که یک پرانتز یا کروشه باز است ادامه می‌یابد.
- `#` تنها وقتی توضیح را آغاز می‌کند که پس از آن فاصله، پایان سطر یا `:` بیاید، پس `#1e1e2e` در یک بلوک `style:` یک رنگ است.
- سطرهای `#:` درست بالای یک اعلان، سطر ویژگی یا فرزند، مستندات آن هستند. مولّد آن‌ها را در Pythonی که می‌نویسد کپی می‌کند.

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

## importها و بلوک ریشه

یک سند انواعِ خود را با سطرهای معمولی `from ... import ...` در Python نام می‌برد که بی‌تغییر در ماژول تولیدشده کپی می‌شوند. `import *` و `from __future__` رد می‌شوند.

سرِ بلوک ریشه کلاس را نام می‌برد. `Name(Base):` از یک کلاس واردشده مشتق می‌شود؛ `Name:` بدون کلاس پایه از [`Widget`](../../reference/navkit/widget.md#widget) مشتق می‌شود.

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- بلوک ریشه `id` نمی‌گیرد: در هر عبارتی `root` است.
- `Banner:` را بدون کلاس پایه بنویسید، هرگز `Banner(Widget):`؛ کلاس پایه‌ای که نام برده می‌شود باید وارد شده باشد.
- نوع یک فرزند باید بدون آرگومان ساختنی باشد: یک بلوک فرزند به `Type(parent=self)` کامپایل می‌شود.

## فرزندان و شناسه‌ها

سری که با حرف بزرگ آغاز شود، درون یک بلوک، یک ویجت فرزند است. یک `id` آن را به صفتی از ریشه تبدیل می‌کند که از هر عبارتی در سند و از نیمهٔ Python در دسترس است.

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

- یک شناسه در سند یکتاست و نباید ویژگی‌ای از ریشه را بپوشاند (`name` همان `Widget.name` است، پس رد می‌شود).
- در Python، فرزند `prompt.query` است.

## سطرهای ویژگی

`name: expression` یک ویژگی را مقدار می‌دهد. عبارتی که چیزی واکنشی را بخواند به یک **پیوند** تبدیل می‌شود: هر بار که آنچه خوانده تغییر کند، دوباره ارزیابی می‌شود.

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

نام‌ها در یک عبارت به این ترتیب حل می‌شوند:

| نام | معنا |
|---|---|
| `self` | ویجتی که سطر روی آن است |
| `parent` | والدِ آن ویجت |
| `root` | مؤلفه‌ای که سند اعلام می‌کند |
| ویژگی‌ای از خودِ ویجت (`width`، `text`) | همان ویژگی |
| یک `id` | همان فرزندِ ریشه |
| هر چیز دیگر | یک نام سراسری: یک builtin یا یک import |

یک نام تنها پیش از هر چیز به ویژگی خودِ ویجت اشاره دارد: زیر یک `Label`، `text` عنوانِ همان برچسب است، حتی اگر یک `id: text` وجود داشته باشد. برای رسیدن به آن فرزند `root.text` بنویسید.

سطری که هیچ چیز واکنشی نمی‌خواند یک مقداردهی ساده است (`width: 11`). سطری که یک ماژول یا شیء واردشده را می‌خواند (`SETTINGS.interface.clock`) پیوند می‌شود، چون آن می‌تواند تغییر کند.

## یک بار مقداردهی: `name = expression`

`=` به جای `:` عبارت را یک بار، هنگام ساخته شدن ویجت، ارزیابی و نتیجه را مقداردهی می‌کند. از آن برای ویژگی‌ای استفاده کنید که خودِ ویجت بعدها تغییرش می‌دهد (مسیر یک پنل، مستطیل یک پنجره)، چیزی که یک پیوند اجازه‌اش را نمی‌دهد.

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

مقداردهی روی یک پیوندِ زنده استثنا پرتاب می‌کند، پس هر چیزی که ویژگی‌ای را جابه‌جا می‌کند نباید آن را پیوند دهد.

## اعلان‌ها

پنج سطر دستوری چیزهایی را روی کلاس ریشه اعلام می‌کنند. همه سطرهای بلوک ریشه‌اند.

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

- مقدارهای `property` عبارت‌اند؛ نوع از مقدار پیش‌فرض استنتاج می‌شود.
- مقدارهای `style_property` مقدارهای برگهٔ سبک‌اند، نه Python: `auto | none`، `0`، `true`.
- هدف‌های `alias` به شکل `id.attribute` و تنها یک سطح عمیق‌اند. پیوندی که از راه یک نام مستعار مقداردهی شود، در برابر ویجتی که نام مستعار را دارد ارزیابی می‌شود.
- `class` باید صفتی را نام ببرد که کلاس پایه از پیش دارد، و مقدارش تنها می‌تواند از importها استفاده کند.
- `event Submitted` به کلاس یک مدخل `emits` و یک نام گرداننده، `on_submitted`، می‌دهد. رویدادی که نیمهٔ Python می‌فرستد به جای آن در Python اعلام می‌شود، هرگز در هر دو.

## گرداننده‌ها

`on_<event>: statement` روی یک ویجت یک گردانندهٔ یک‌سطری است. تنها آرگومان آن `event` است؛ همیشه رویداد را مصرف می‌کند. `await` مجاز است.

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

- یک سطر تنها می‌تواند رویدادی را رسیدگی کند که کلاس ویجت آن را می‌فرستد (`Button` رویداد `ClickEvent` را می‌فرستد، پس `on_click`).
- هر چیزی بلندتر از یک دستور، متدی در نیمهٔ Python است که سطر آن را فرا می‌خواند.
- برای آغاز یک کادر گفتگو از یک گرداننده، آن را به `spawn` بسپارید: `on_click: root.spawn(root.edit_link())`. هرگز درون یک گرداننده منتظر (await) یک کادر گفتگو نمانید.

هر فرزندی که `id` دارد، برای هر رویدادی که کلاسش می‌فرستد یک متد `on_<id>_<event>` نیز می‌گیرد. متدِ تولیدشده هیچ کاری نمی‌کند؛ آن را در نیمهٔ Python بازنویسی کنید:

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

یک سطر صریح `on_click:` روی آن فرزند جای مسیر `on_browse_click` را می‌گیرد.

## شکل درون‌خطی فرزند

سرِ یک فرزند می‌تواند ویژگی‌هایش را به‌صورت آرگومان‌های کلیدی (keyword) با خود داشته باشد. هر یک به همان سطر ویژگی‌ای تبدیل می‌شود که نماینده‌اش است، پس نتیجه با شکل بلوکی یکی است. پس از آن همچنان می‌تواند بدنه‌ای بیاید.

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

روی سر مجاز نیستند: `id=`، `on_*=` و بلوک‌ها (`style`، `keys`، `anchors`، `when`). بلوک ریشه شکل درون‌خطی ندارد.

## `style:`

یک بلوک `style:` روی هر ویجتی مجموعه‌ای از اعلان‌های برگهٔ سبک تنها برای همان ویجت است. هنگام ساخت بررسی می‌شود؛ `$variables` هنگام اجرای برنامه حل می‌شوند. ببینید [برگه‌های سبک](06-stylesheets.md).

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

تنها روی ریشه: جدول کلیدهای مؤلفه، از مشخصهٔ کلید به فرمان.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` یک ترکیب چندمرحله‌ای (chord) است: دو کلید پشت سر هم. ببینید [رویدادها، فرمان‌ها و کلیدها](05-events-commands-keys.md).

## `commands:`

تنها روی ریشه: فرمان‌هایی که این مؤلفه رسیدگی می‌کند، هر کدام یک دستور. سطرهای `enabled:` و `checked:` زیر یک فرمان می‌گویند چه زمانی می‌تواند اجرا شود و آیا منو آن را تیک می‌زند.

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

هر سطر به متدی کامپایل می‌شود که فرمان به آن تحویل داده می‌شود (`on_zoom_window`، `on_clear`). گرداننده‌ای که به بیش از یک دستور نیاز دارد، یا باید فرمان را نپذیرد، در Python می‌ماند.

## `anchors:`

جای یک ویجت، بیان‌شده با لبه‌ها. ساخت آن‌ها را به پیوندهای `x`/`y`/`width`/`height` تبدیل می‌کند.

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

| کلید | معنا |
|---|---|
| `left`، `top` | فاصله از لبهٔ آغازِ والد |
| `right`، `bottom` | فاصله از لبهٔ پایانِ والد؛ به‌تنهایی، ویجت اندازه‌اش را نگه می‌دارد |
| `after: id + gap`، `below: id + gap` | به همین اندازه پس از لبهٔ پایانِ یک هم‌نیا |
| `before: id + gap`، `above: id + gap` | به همین اندازه پیش از لبهٔ آغازِ یک هم‌نیا |
| یک آغاز و یک پایان روی یک محور | کشیده شدن میان آن دو |
| `fill: N` | هر چهار فاصله |
| `center: horizontal`، `vertical`، `both` | در میانهٔ والد |

ضلعی که لنگر دارد نمی‌تواند به‌صورت سطر ویژگی نیز نوشته شود. فرزندانِ یک چیدمان را خودِ چیدمان جای می‌دهد و لنگر نمی‌گیرند.

## بلوک‌های `when`

`when CONDITION:` سطرهای ویژگی (و حداکثر یک بلوک `anchors:`) را در خود دارد که تا وقتی شرط برقرار است جای سطرهای خودِ ویجت را می‌گیرند. هر سطری که جایگزین می‌کند باید بیرون از آن نیز نوشته شده باشد.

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

چند بلوک `when`: نخستین بلوکی که شرطش برقرار است برنده است.

## نام‌های رزروشده

- `self`، `root`، `parent` و `event` در هر عبارتی معنای خاصی دارند؛ هیچ شناسه، ویژگی یا importی نمی‌تواند این نام‌ها را بگیرد.
- `when` یک کلمهٔ کلیدی است؛ هیچ ویژگی یا شناسه‌ای نمی‌تواند این نام را داشته باشد.
- هر چیزی که مولّد برای خودش می‌نویسد با `_` آغاز می‌شود، پس هر نام دیگری آزاد است.

## عنوان‌ها ترجمه می‌شوند

رشتهٔ لیترالی که به `text`، `title`، `label_text`، `items` یا `prompt` داده شود، به‌طور خودکار ترجمه می‌شود و تغییر زبان را دنبال می‌کند. رشته‌های ویژگی‌های دیگر (`key:`، `history_id:`) نام‌اند و همان‌گونه که نوشته شده‌اند می‌مانند. ببینید [ترجمه و متن راست به چپ](13-i18n.md).
