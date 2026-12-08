<!-- source: 6b5688c2e2ed -->
# مربعات الحوار وعناصر التحكم

مربع الحوار هو [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): مربع مؤطَّر في وسط الشاشة، مشروط (modal)، فيه صف من الأزرار ويعيد إجابة. تبني هذه الصفحة مربعا منها، وتشغّله، وتقرأ ما يجيب به.

## مربع حوار في الترميز

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- يحدد `modal_width`/`modal_height` حجم المربع؛ والصنف الأساسي يضعه في الوسط.
- إذا لم يكن هناك سطر `buttons:` عرض مربع الحوار الزرين موافق وإلغاء في الأسفل.
- ينتقل Tab بين عناصر التحكم بترتيب الشجرة، وأزرار مربع الحوار نفسه أخيرا. ويصل Alt مع حرف إلى عنصر التحكم الذي يعلّم عنوانه ذلك الحرف بـ `~`.

## عناصر التحكم

| عنصر التحكم | ما يحمله |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`، يُلَفّ مع `wrap: True`؛ لا يأخذ التركيز أبدا |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | عنوان يضع حرفُه `~X~` التركيزَ على `link` الخاص به |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | سطر واحد من النص، `value`؛ ومع `password: True` يعرض `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label` و`InputLine` وزر سجل اختياري في صف واحد؛ `value`، `label_text`، `label_width`، `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`؛ و`value` مجموعة بتات، البت *i* للعنصر *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`؛ و`value` هو فهرس العنصر المختار |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`، `default`، `command`؛ يُطلق `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` و`cursor` |

عناصر التحكم ذات الصف الواحد (`Label` و`InputLine` و`Field` و`StaticText`) ارتفاعها صف واحد افتراضيا؛ فلا تكتب `height: 1` تحتها.

### السجل

يضيف `history_id` على `Field` زرا `▐↓▌` يُسقط قائمة بالأسطر التي كُتبت من قبل في الحقول ذات المعرّف نفسه. يسجّل موافق السطر، ولا يسجّله إلغاء. المعرّفات سلاسل نصية عادية مشتركة بين مربعات الحوار:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

لقائمة ثابتة بدلا من السجل: اضبط `choices` للحقل من Python (`self.target.choices = ["/", "/tmp"]`).

## الأزرار

يختار `buttons:` الصف الذي يعرضه مربع الحوار:

| `buttons` | الصف | الإجابات |
|---|---|---|
| `"ok"` | موافق | `accept()` |
| `"ok-cancel"` (الافتراضي) | موافق، إلغاء | `accept()`، `None` |
| `"ok-cancel-help"` | موافق، إلغاء، مساعدة | كما في السابق |
| `"yes-no"` | نعم، لا | `True`، `False`؛ وEsc يعيد `None` |
| `"yes-no-cancel"` | نعم، لا، إلغاء | `True`، `False`، `None` |
| `"none"` | لا شيء | ما تقوله أزرار مربع الحوار نفسه |

لأزرار أخرى: اكتب `buttons: "none"`، وضع أزرارك في [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) واسردها في `buttons_row`، لتأتي أخيرا في ترتيب التنقل بـ Tab.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True` هو الزر الذي يضغطه Enter أينما كان التركيز.
- يجعل `command:` الزر يطلب أمرا، كما يفعل مفتاحه، بدلا من إطلاق نقرة.
- `prompt` هي الرسالة فوق الأزرار؛ ولا تظهر إلا ما دامت غير فارغة.

## تشغيل مربع حوار

يعرض [`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) مربع الحوار ويعيد إجابته عند إغلاقه. **المعالج يبدؤه ويعود؛ ولا ينتظره بـ await أبدا**، لأن المعالج يمسك الحلقة التي سترسم مربع الحوار. ويرفع `execute()` استثناء إن حاولت ذلك.

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

مربع الرسالة لا يحتاج إلى مستند خاص به:

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## مربع حوار مبني في Python، يعمل بلا شاشة

ينجح الأمر نفسه دون أي ترميز. أبناء مربع الحوار يحتفظون بالأبعاد والمواضع التي أُعطيت لهم:

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## التحقق من الصحة

يُسأل [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) قبل أن يغلق موافق مربع الحوار. أعد False لإبقائه مفتوحا بما كتبه المستخدم؛ واشرح السبب بنفسك.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

السؤال قبل الصرف (Esc، أيقونة الإغلاق، نقرة خارج المربع) هو [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) و[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close)، وهما الزوج نفسه الذي للنافذة (انظر [النوافذ والقوائم](10-windows-and-menus.md#السؤال-قبل-الإغلاق)).

ومن Python، يغلق [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) مربع الحوار بتلك الإجابة.

## أربع قواعد

- **المعالج يبدأ مربع الحوار؛ ولا ينتظره.** `self.spawn(self.work())`، ثم `await dialog.execute()` داخل `work`.
- **أبعاد مربع الحوار مربوطة.** اضبط `modal_width`/`modal_height`، ولا تضبط `width`/`height` أبدا: فالحجم الحرفي يُستبدل بملء الشاشة عند عرض مربع الحوار، والإسناد فوق ربط الصنف الأساسي يرفع استثناء.
- **عناصر تحكم مربع الحوار المشتق تأتي في الشجرة بعد أزرار صنفه الأساسي.** ينقل `Dialog` أزراره إلى آخر ترتيب التنقل؛ ومربع الحوار الذي له أزراره الخاصة يسردها في `buttons_row`.
- **التأثيرات مكانها `mounted()`، لا `__init__`**، لأن مربع الحوار يُزال عند إغلاقه وهذا يتخلص منها.

## التخطيطات

التخطيط يضع أبناءه؛ فلا يأخذون `x`/`y`/`anchors`. يطلب كل ابن مساحته بتلميحات نمط: `basis` (بالخلايا)، و`grow` (حصته مما يتبقى، 1 افتراضيا).

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

تقع `HorizontalLayout` و`VerticalLayout` و`GridLayout` و`DockLayout` و`StackLayout` في `navml/widgets/layout/`.
