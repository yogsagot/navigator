<!-- source: 6b5688c2e2ed -->
# ডায়ালগ ও কন্ট্রোল

একটি ডায়ালগ হলো একটি [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): ফ্রেমে ঘেরা, মাঝখানে বসানো একটি মোডাল বক্স, যাতে এক সারি বোতাম ও একটি উত্তর থাকে। এই পাতায় একটি ডায়ালগ তৈরি করা হয়, চালানো হয়, এবং তার উত্তর পড়া হয়।

## মার্কআপে একটি ডায়ালগ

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

- `modal_width`/`modal_height` বক্সের আকার ঠিক করে; বেস ক্লাস সেটিকে মাঝখানে বসায়।
- `buttons:` লাইন না থাকলে ডায়ালগ নিচে OK ও বাতিল দেখায়।
- Tab ট্রির ক্রমে কন্ট্রোলগুলোর মধ্য দিয়ে যায়, ডায়ালগের নিজের বোতামগুলো সবশেষে। Alt+অক্ষর সেই কন্ট্রোলে পৌঁছায় যার ক্যাপশন ওই অক্ষরটিকে `~` দিয়ে চিহ্নিত করে।

## কন্ট্রোল

| কন্ট্রোল | কী ধরে রাখে |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` দিলে মোড়ানো; কখনো ফোকাস পায় না |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | একটি ক্যাপশন, যার `~X~` অক্ষর তার `link`-কে ফোকাস দেয় |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | এক লাইন লেখা, `value`; `password: True` দিলে `*` দেখায় |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | এক সারিতে একটি `Label`, একটি `InputLine` ও ঐচ্ছিক একটি ইতিহাস বোতাম; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` একটি বিট সেট, আইটেম *i*-এর জন্য বিট *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` বেছে নেওয়া আইটেমের ইনডেক্স |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` পাঠায় |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` ও একটি `cursor` |

এক সারির কন্ট্রোলগুলো (`Label`, `InputLine`, `Field`, `StaticText`) ডিফল্টভাবে এক সারি উঁচু; এদের নিচে `height: 1` লিখবেন না।

### ইতিহাস

একটি `Field`-এ `history_id` একটি `▐↓▌` বোতাম যোগ করে, যা ওই id-এর ফিল্ডগুলোতে আগে টাইপ করা লাইনগুলোর তালিকা খোলে। OK লাইনটি লিখে রাখে; বাতিল রাখে না। Id হলো সাধারণ স্ট্রিং, যা ডায়ালগগুলোর মধ্যে ভাগ করা থাকে:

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

ইতিহাসের বদলে একটি নির্দিষ্ট তালিকা: Python থেকে ফিল্ডের `choices` সেট করুন (`self.target.choices = ["/", "/tmp"]`)।

## বোতাম

`buttons:` ঠিক করে ডায়ালগ কোন সারি দেখাবে:

| `buttons` | সারি | উত্তর |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (ডিফল্ট) | OK, বাতিল | `accept()`, `None` |
| `"ok-cancel-help"` | OK, বাতিল, সাহায্য | উপরের মতো |
| `"yes-no"` | হ্যাঁ, না | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | হ্যাঁ, না, বাতিল | `True`, `False`, `None` |
| `"none"` | কিছুই না | ডায়ালগের নিজের বোতামগুলো যা বলে |

অন্য বোতাম: `buttons: "none"` লিখুন, নিজের বোতামগুলো একটি [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)-এ রাখুন এবং `buttons_row`-এ তাদের তালিকা দিন, যাতে ট্যাব ক্রমে সেগুলো সবশেষে আসে।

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

- `default: True` সেই বোতাম, ফোকাস যেখানেই থাকুক Enter যেটি চাপে।
- `command:` বোতামটিকে ক্লিক পাঠানোর বদলে একটি কমান্ড চাইতে বলে, যেমন তার কী চাইত।
- `prompt` হলো বোতামগুলোর উপরের বার্তা; এটি খালি না থাকা পর্যন্তই দেখা যায়।

## একটি ডায়ালগ চালানো

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) ডায়ালগটি দেখায় এবং বন্ধ হলে তার উত্তর ফেরত দেয়। **একটি হ্যান্ডলার এটি শুরু করে ফিরে যায়; কখনো এর জন্য await করে না**, কারণ যে লুপ ডায়ালগটি আঁকবে, হ্যান্ডলার সেটিকেই আটকে রাখে। আপনি চেষ্টা করলে `execute()` এক্সেপশন তোলে।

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

একটি মেসেজ বক্সের জন্য আলাদা কোনো ডকুমেন্ট লাগে না:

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

## Python-এ তৈরি একটি ডায়ালগ, হেডলেস চালানো

মার্কআপ ছাড়াও একই জিনিস কাজ করে। একটি ডায়ালগের চাইল্ডগুলো তাদের দেওয়া জ্যামিতি রেখে দেয়:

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

## যাচাই

OK ডায়ালগটি বন্ধ করার আগে [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) জিজ্ঞাসা করা হয়। ব্যবহারকারী যা টাইপ করেছেন তা নিয়ে ডায়ালগটি খোলা রাখতে False ফেরত দিন; কেন, তা নিজে জানান।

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

বন্ধ করে দেওয়ার আগে জিজ্ঞাসা করা (Esc, বন্ধ করার আইকন, বাইরে ক্লিক) হলো [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) ও [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), একটি উইন্ডোর যে জোড়া আছে সেটিই ([উইন্ডো ও মেনু](10-windows-and-menus.md#বন্ধ-করার-আগে-জিজ্ঞাসা) দেখুন)।

Python থেকে [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) ওই উত্তর দিয়ে একটি ডায়ালগ বন্ধ করে।

## চারটি নিয়ম

- **একটি হ্যান্ডলার ডায়ালগ শুরু করে; তার জন্য অপেক্ষা করে না।** `self.spawn(self.work())`, তারপর `work`-এর ভেতরে `await dialog.execute()`।
- **একটি ডায়ালগের জ্যামিতি বাইন্ড করা।** `modal_width`/`modal_height` সেট করুন, কখনো `width`/`height` নয়: ডায়ালগ দেখানোর সময় একটি আক্ষরিক আকার পুরো স্ক্রিনে বদলে লেখা হয়, এবং বেস ক্লাসের বাইন্ডিংয়ের উপর মান বসালে এক্সেপশন ওঠে।
- **একটি ডিরাইভড ডায়ালগের কন্ট্রোলগুলো ট্রিতে তার বেসের বোতামগুলোর পরে আসে।** `Dialog` তার নিজের বোতামগুলো ট্যাব ক্রমের শেষে সরিয়ে দেয়; নিজের বোতাম থাকা একটি ডায়ালগ সেগুলো `buttons_row`-এ তালিকাভুক্ত করে।
- **ইফেক্ট `mounted()`-এ যায়, `__init__`-এ নয়**, কারণ একটি ডায়ালগ বন্ধ হলে সরিয়ে ফেলা হয় এবং তাতে সেগুলো বাতিল হয়ে যায়।

## লেআউট

একটি লেআউট তার চাইল্ডগুলোকে বসায়; তারা কোনো `x`/`y`/`anchors` নেয় না। প্রতিটি চাইল্ড স্টাইলের ইঙ্গিত দিয়ে জায়গা চায়: `basis` (ঘর), `grow` (যা বাকি থাকে তার ভাগ, ডিফল্টভাবে 1)।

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` ও `StackLayout` থাকে `navml/widgets/layout/`-এ।
