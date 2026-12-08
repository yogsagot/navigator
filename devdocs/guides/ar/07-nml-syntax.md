<!-- source: a4f4642c6a46 -->
# لغة `.nml`

يصرّح مستند `.nml` عن صنف ويدجت واحد: خصائصه، وأبنائه وكيف يُوضعون، وردود فعل من سطر واحد على الأحداث. يحوّله البناء إلى Python (انظر [المكوّنات](08-components.md)). الصياغة قائمة على الإزاحة، مثل Kivy؛ والنموذج نموذج QML: شجرة من الويدجتات قيم خصائصها تعبيرات تبقى محدَّثة.

## مستند كامل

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

من الأعلى إلى الأسفل: استيرادات Python، وتعليق توثيق `#:`، والكتلة الجذر التي تسمّي الصنف وصنفه الأساسي، وخاصية مصرَّح عنها، وثلاثة أسطر تضبط خصائص يصرّح عنها الصنف الأساسي، ثم ثلاثة أبناء، لكل منهم كتلته.

## القواعد المعجمية

- تُصنع الكتل بالإزاحة، بالمسافات. والجدولة (tab) خطأ.
- السطر الذي ينتهي بـ `:` ولا شيء بعده يفتح كتلة.
- لا يستمر السطر المنطقي إلا ما دام قوس مفتوحًا، كما في Python.
- لا يبدأ `#` تعليقًا إلا إذا تبعته مسافة أو نهاية السطر أو `:`، لذا فـ `#1e1e2e` في كتلة `style:` لون.
- أسطر `#:` الواقعة مباشرة فوق تصريح أو سطر خاصية أو ابن هي توثيقه. ينسخها المولِّد إلى Python الذي يكتبه.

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

## الاستيرادات والكتلة الجذر

يسمّي المستند أنواعه بأسطر Python عادية `from ... import ...`، تُنسخ حرفيًا إلى الوحدة المولَّدة. ويُرفض `import *` و`from __future__`.

رأس الكتلة الجذر يسمّي الصنف. `Name(Base):` يشتق من صنف مستورد؛ و`Name:` المجرد يشتق من [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- لا تأخذ الكتلة الجذر `id`: إنها `root` في كل تعبير.
- اكتب `Banner:` مجردًا، ولا تكتب `Banner(Widget):` أبدًا؛ فالصنف الأساسي المسمّى يجب أن يكون مستوردًا.
- يجب أن يكون نوع الابن قابلًا للإنشاء دون وسائط: كتلة الابن تُترجم إلى `Type(parent=self)`.

## الأبناء والمعرّفات

الرأس الذي يبدأ بحرف كبير داخل كتلة هو ويدجت ابن. يجعله `id` سمةً (attribute) للجذر، يمكن الوصول إليها من كل تعبير في المستند ومن النصف المكتوب بـ Python.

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

- المعرّف فريد في المستند ويجب ألا يحجب خاصية للجذر (`name` هو `Widget.name`، لذا يُرفض).
- في Python يكون الابن `prompt.query`.

## أسطر الخصائص

يضبط `name: expression` خاصية. التعبير الذي يقرأ أي شيء تفاعلي يصبح **ربطًا**: يُعاد تقييمه كلما تغيّر ما قرأه.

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

تُحَل الأسماء في التعبير بهذا الترتيب:

| الاسم | معناه |
|---|---|
| `self` | الويدجت الذي عليه السطر |
| `parent` | أب ذلك الويدجت |
| `root` | المكوّن الذي يصرّح عنه المستند |
| خاصية للويدجت نفسه (`width`، `text`) | تلك الخاصية |
| `id` | ذلك الابن من أبناء الجذر |
| أي شيء آخر | اسم عام: دالة مدمجة أو استيراد |

الاسم المجرد يعني أولًا خاصية الويدجت نفسه: تحت `Label`، يكون `text` عنوان التسمية حتى لو وُجد `id: text`. اكتب `root.text` للوصول إلى الابن.

السطر الذي لا يقرأ شيئًا تفاعليًا إسناد عادي (`width: 11`). والسطر الذي يقرأ وحدة أو كائنًا مستوردًا (`SETTINGS.interface.clock`) يُربط، لأن ذلك قد يتغير.

## الضبط مرة واحدة: `name = expression`

`=` بدل `:` يقيّم التعبير مرة واحدة، أثناء بناء الويدجت، ويسند النتيجة. استخدمه لخاصية يغيّرها الويدجت نفسه لاحقًا (مسار اللوحة، مستطيل النافذة)، وهو ما يمنعه الربط.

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

إسناد قيمة فوق ربط حي يرفع استثناء، لذا فأي شيء يتنقّل بخاصية يجب ألا يربطها.

## التصريحات

خمسة أسطر توجيهية تصرّح عن أشياء على صنف الجذر. كلها أسطر في الكتلة الجذر.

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

- قيم `property` تعبيرات؛ ويُستنتج النوع من القيمة الافتراضية.
- قيم `style_property` قيم ورقة أنماط، لا Python: `auto | none`، `0`، `true`.
- أهداف `alias` من الشكل `id.attribute`، بعمق مستوى واحد. الربط المُسنَد عبر اسم بديل يُقيَّم بالنسبة إلى الويدجت صاحب الاسم البديل.
- يجب أن يسمّي `class` سمة يملكها الصنف الأساسي أصلًا، ولا يجوز أن تستخدم قيمته إلا الاستيرادات.
- يعطي `event Submitted` الصنف مدخلًا في `emits` واسم معالج، `on_submitted`. الحدث الذي يطلقه النصف المكتوب بـ Python يُصرَّح عنه في Python بدلًا من ذلك، لا في الاثنين أبدًا.

## المعالجات

`on_<event>: statement` على ويدجت هو معالج من سطر واحد. وسيطه الوحيد `event`؛ وهو يستهلك الحدث دائمًا. يُسمح بـ `await`.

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

- لا يجوز للسطر أن يعالج إلا حدثًا يطلقه صنف الويدجت (`Button` يطلق `ClickEvent`، لذا `on_click`).
- كل ما هو أطول من تعليمة واحدة تابعٌ في النصف المكتوب بـ Python، يستدعيه السطر.
- لبدء حوار من معالج، سلّمه إلى `spawn`: `on_click: root.spawn(root.edit_link())`. لا تنتظر (await) حوارًا داخل معالج أبدًا.

كل ابن له `id` يحصل أيضًا على تابع `on_<id>_<event>` لكل حدث يطلقه صنفه. التابع المولَّد لا يفعل شيئًا؛ أعد تعريفه في النصف المكتوب بـ Python:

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

سطر `on_click:` صريح على ذلك الابن يحل محل مسار `on_browse_click`.

## صيغة الابن المضمَّنة

يمكن أن يحمل رأس الابن خصائصه وسائطَ مسمّاة (keyword arguments). كل منها يصبح سطر الخاصية الذي يمثّله، فتكون النتيجة نفسها كما في صيغة الكتلة. ويمكن أن يليه جسم مع ذلك.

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

غير مسموح به على الرأس: `id=`، و`on_*=`، والكتل (`style`، `keys`، `anchors`، `when`). ليست للكتلة الجذر صيغة مضمَّنة.

## `style:`

كتلة `style:` على أي ويدجت مجموعة تصريحات ورقة أنماط لذلك الويدجت وحده. تُفحص وقت البناء؛ وتُحَل `$variables` حين يعمل البرنامج. انظر [أوراق الأنماط](06-stylesheets.md).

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

على الجذر فقط: جدول مفاتيح المكوّن، من مواصفة المفتاح إلى الأمر.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` تسلسل (chord): مفتاحان على التوالي. انظر [الأحداث والأوامر والمفاتيح](05-events-commands-keys.md).

## `commands:`

على الجذر فقط: الأوامر التي يعالجها هذا المكوّن، تعليمة واحدة لكل منها. أسطر `enabled:` و`checked:` تحت الأمر تقول متى يمكن تشغيله وهل تضع القائمة عليه علامة اختيار.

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

كل سطر يُترجم إلى التابع الذي يُسلَّم إليه الأمر (`on_zoom_window`، `on_clear`). المعالج الذي يحتاج إلى أكثر من تعليمة واحدة، أو يجب أن يرفض الأمر، يبقى في Python.

## `anchors:`

أين يقع الويدجت، معبَّرًا عنه بالحواف. يحوّلها البناء إلى روابط `x`/`y`/`width`/`height`.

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

| المفتاح | معناه |
|---|---|
| `left`، `top` | إزاحة من حافة البداية للأب |
| `right`، `bottom` | إزاحة من حافة النهاية للأب؛ وحده، يحتفظ الويدجت بحجمه |
| `after: id + gap`، `below: id + gap` | بهذا القدر بعد حافة النهاية لشقيق |
| `before: id + gap`، `above: id + gap` | بهذا القدر قبل حافة البداية لشقيق |
| بداية ونهاية على محور واحد | تمدد بينهما |
| `fill: N` | الإزاحات الأربع كلها |
| `center: horizontal`، `vertical`، `both` | في وسط الأب |

لا يمكن أن يُكتب الجانب المثبَّت أيضًا سطرَ خاصية. أبناء التخطيط يضعهم التخطيط ولا يأخذون مثبِّتات (anchors).

## كتل `when`

يحمل `when CONDITION:` أسطر خصائص (وكتلة `anchors:` واحدة على الأكثر) تحل محل أسطر الويدجت نفسه ما دام الشرط متحققًا. وكل سطر تحل محله يجب أن يُكتب خارجها أيضًا.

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

عند وجود عدة كتل `when`: تغلب أولُ كتلة يتحقق شرطها.

## الأسماء المحجوزة

- `self` و`root` و`parent` و`event` لها معنى في كل تعبير؛ لا يجوز لمعرّف أو خاصية أو استيراد أن يأخذها.
- `when` كلمة مفتاحية؛ لا يجوز تسمية خاصية أو معرّف بها.
- كل ما يكتبه المولِّد لنفسه يبدأ بـ `_`، لذا فأي اسم آخر متاح.

## العناوين تُترجم

السلسلة الحرفية المعطاة لـ `text` أو `title` أو `label_text` أو `items` أو `prompt` تُترجم تلقائيًا وتتبع تغيير اللغة. أما سلاسل الخصائص الأخرى (`key:`، `history_id:`) فهي أسماء وتبقى كما كُتبت. انظر [الترجمة والنص من اليمين إلى اليسار](13-i18n.md).
