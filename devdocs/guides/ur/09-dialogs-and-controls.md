<!-- source: 6b5688c2e2ed -->
# ڈائیلاگ باکس اور کنٹرول

ڈائیلاگ باکس ایک [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) ہے: فریم والا، درمیان میں رکھا گیا، موڈل باکس، جس میں بٹنوں کی ایک قطار ہوتی ہے اور جو ایک جواب دیتا ہے۔ یہ صفحہ ایک ڈائیلاگ باکس بناتا ہے، اسے چلاتا ہے اور اس کا جواب پڑھتا ہے۔

## مارک اپ میں ڈائیلاگ باکس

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

- `modal_width`/`modal_height` باکس کا سائز طے کرتے ہیں؛ بیس کلاس اسے درمیان میں رکھتی ہے۔
- `buttons:` والی لائن نہ ہو تو ڈائیلاگ باکس نیچے OK اور منسوخ دکھاتا ہے۔
- Tab کنٹرولز میں درخت کی ترتیب سے چلتا ہے، اور ڈائیلاگ باکس کے اپنے بٹن آخر میں آتے ہیں۔ Alt+حرف اس کنٹرول تک پہنچاتا ہے جس کے کیپشن میں وہ حرف `~` سے نشان زد ہو۔

## کنٹرول

| کنٹرول | اس میں کیا ہوتا ہے |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`، جو `wrap: True` سے لپیٹا جاتا ہے؛ اسے کبھی فوکس نہیں ملتا |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | ایک کیپشن جس کا `~X~` حرف اس کے `link` کو فوکس دیتا ہے |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | متن کی ایک لائن، `value`؛ `password: True` ہو تو `*` دکھاتا ہے |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | ایک قطار میں ایک `Label`، ایک `InputLine` اور اختیاری تاریخچہ بٹن؛ `value`، `label_text`، `label_width`، `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`؛ `value` بٹس کا ایک سیٹ ہے، آئٹم *i* کے لیے بٹ *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`؛ `value` چنے گئے آئٹم کا انڈیکس ہے |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`، `default`، `command`؛ `ClickEvent` بھیجتا ہے |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` اور ایک `cursor` |

ایک قطار والے کنٹرول (`Label`، `InputLine`، `Field`، `StaticText`) پہلے سے ہی ایک قطار اونچے ہوتے ہیں؛ ان کے نیچے `height: 1` نہ لکھیں۔

### تاریخچہ

`Field` پر `history_id` ایک `▐↓▌` بٹن جوڑتا ہے جو وہ لائنیں دکھاتا ہے جو پہلے اسی id والے فیلڈز میں ٹائپ کی گئی تھیں۔ OK لائن کو محفوظ کرتا ہے؛ منسوخ نہیں کرتا۔ Id سادہ سٹرنگز ہیں جو ڈائیلاگ باکسز کے درمیان مشترک ہوتی ہیں:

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

تاریخچے کے بجائے ایک مقررہ فہرست: فیلڈ کے `choices` کو Python سے سیٹ کریں (`self.target.choices = ["/", "/tmp"]`)۔

## بٹن

`buttons:` طے کرتا ہے کہ ڈائیلاگ باکس کون سی قطار دکھائے:

| `buttons` | قطار | جواب |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (پہلے سے طے) | OK، منسوخ | `accept()`، `None` |
| `"ok-cancel-help"` | OK، منسوخ، مدد | اوپر کی طرح |
| `"yes-no"` | ہاں، نہیں | `True`، `False`؛ Esc پر `None` |
| `"yes-no-cancel"` | ہاں، نہیں، منسوخ | `True`، `False`، `None` |
| `"none"` | کچھ نہیں | جو ڈائیلاگ باکس کے اپنے بٹن کہیں |

دوسرے بٹن: `buttons: "none"` لکھیں، اپنے بٹن ایک [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) میں رکھیں اور انہیں `buttons_row` میں درج کریں، تاکہ وہ Tab کی ترتیب میں آخر میں آئیں۔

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

- `default: True` وہ بٹن ہے جسے Enter دباتا ہے، فوکس جہاں بھی ہو۔
- `command:` بٹن کو کلک بھیجنے کے بجائے ایک کمانڈ مانگنے پر لگاتا ہے، جیسے اس کی کلید مانگتی۔
- `prompt` بٹنوں کے اوپر والا پیغام ہے؛ یہ صرف اس وقت دکھتا ہے جب خالی نہ ہو۔

## ڈائیلاگ باکس چلانا

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) ڈائیلاگ باکس دکھاتا ہے اور بند ہونے پر اس کا جواب لوٹاتا ہے۔ **ہینڈلر اسے شروع کر کے لوٹ جاتا ہے؛ وہ کبھی اس کا انتظار (await) نہیں کرتا**، کیونکہ ہینڈلر نے وہ لوپ روک رکھا ہوتا ہے جو ڈائیلاگ باکس کو ڈرا کرتا۔ اگر آپ کوشش کریں تو `execute()` ایکسیپشن پھینکتا ہے۔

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

پیغام باکس کو اپنی الگ دستاویز کی ضرورت نہیں:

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

## Python میں بنا ڈائیلاگ باکس، اسکرین کے بغیر (headless) چلایا گیا

یہی کام مارک اپ کے بغیر بھی ہوتا ہے۔ ڈائیلاگ باکس کے بچے وہی جیومیٹری رکھتے ہیں جو انہیں دی جائے:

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

## توثیق

OK کے ڈائیلاگ باکس بند کرنے سے پہلے [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) سے پوچھا جاتا ہے۔ صارف کے ٹائپ کیے ہوئے متن کے ساتھ اسے کھلا رکھنے کے لیے False لوٹائیں؛ وجہ خود بتائیں۔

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

برخاستگی (Esc، بند کرنے کا آئیکن، باہر کلک) سے پہلے پوچھنا [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) اور [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) کا کام ہے، وہی جوڑی جو ونڈو کے پاس ہوتی ہے (دیکھیں [ونڈوز اور مینو](10-windows-and-menus.md#بند-کرنے-سے-پہلے-پوچھنا))۔

Python سے [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) ڈائیلاگ باکس کو اس جواب کے ساتھ بند کرتا ہے۔

## چار اصول

- **ہینڈلر ڈائیلاگ باکس شروع کرتا ہے؛ اس کا انتظار نہیں کرتا۔** `self.spawn(self.work())`، پھر `work` کے اندر `await dialog.execute()`۔
- **ڈائیلاگ باکس کی جیومیٹری بائنڈ ہوتی ہے۔** `modal_width`/`modal_height` سیٹ کریں، کبھی `width`/`height` نہیں: لفظی سائز ڈائیلاگ باکس دکھاتے وقت پوری اسکرین سے بدل دیا جاتا ہے، اور بیس کلاس کی بائنڈنگ پر ویلیو لکھنا ایکسیپشن پھینکتا ہے۔
- **اخذ شدہ ڈائیلاگ باکس کے کنٹرول درخت میں اس کی بیس کلاس کے بٹنوں کے بعد آتے ہیں۔** `Dialog` اپنے بٹنوں کو Tab کی ترتیب کے آخر میں لے جاتا ہے؛ اپنے بٹنوں والا ڈائیلاگ باکس انہیں `buttons_row` میں درج کرتا ہے۔
- **ایفیکٹس `mounted()` میں جاتے ہیں، `__init__` میں نہیں**، کیونکہ ڈائیلاگ باکس بند ہونے پر ہٹا دیا جاتا ہے اور یہ انہیں ختم کر دیتا ہے۔

## لے آؤٹ

لے آؤٹ اپنے بچوں کو جگہ دیتا ہے؛ وہ `x`/`y`/`anchors` نہیں لیتے۔ ہر بچہ اسٹائل کے اشاروں سے جگہ مانگتا ہے: `basis` (خانے)، `grow` (باقی جگہ میں حصہ، پہلے سے 1)۔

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

`HorizontalLayout`، `VerticalLayout`، `GridLayout`، `DockLayout` اور `StackLayout` `navml/widgets/layout/` میں ہیں۔
