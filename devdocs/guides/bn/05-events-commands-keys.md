<!-- source: 720aa5a61f92 -->
# ইভেন্ট, কমান্ড ও কী

ইনপুট নিচে নেমে ফোকাস থাকা উইজেটে পৌঁছায়; একটি উইজেটের নিজের ইভেন্ট সেখান থেকে ওপরে ওঠে। কমান্ড হলো এমন একটি ইভেন্ট যা ব্যবহারকারী কী, মেনু বা বোতাম দিয়ে চান, কীবোর্ড যেখানেই থাকুক।

## ইভেন্ট ও তাদের হ্যান্ডলার

[`Event`](../../reference/navkit/events.md#event) একটি অপরিবর্তনীয় (frozen) dataclass। এর হ্যান্ডলারের নাম ক্লাসের নাম থেকে আসে: `Event` বাদ দিন, বাকিটা snake_case-এ লিখুন, সামনে `on_` যোগ করুন।

| ইভেন্ট | হ্যান্ডলার |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (আপনার নিজের) | `on_click` |
| `MakeDirectory` (একটি কমান্ড) | `on_make_directory` |

প্রতিটি হ্যান্ডলার `async def`, এবং ইভেন্টটি সামলে নিলে `True` ফেরত দেয়।

## নিজের ইভেন্ট পাঠানো

ইভেন্টটি ঘোষণা করুন, উইজেটের `emits`-এ তার নাম দিন, এবং [`emit()`](../../reference/navkit/widget.md#widgetemit) দিয়ে পাঠান। ইভেন্টটি প্রথমে উইজেটের নিজের কাছে যায়, তারপর প্রতিটি পূর্বপুরুষের কাছে, তারপর অ্যাপ্লিকেশনের কাছে, এবং প্রথম যে হ্যান্ডলার `True` ফেরত দেয় সেখানে থামে।

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

মার্কআপ একটি চাইল্ডের ইভেন্টকে তার id দিয়ে একটি মেথডের সঙ্গে জোড়ে: `on_<id>_<event>` ([`.nml` ভাষা](07-nml-syntax.md) দেখুন)।

## কমান্ড

[`Command`](../../reference/navkit/commands.md#command) হলো মেনু ও কী বারের জন্য একটি `title`-সহ ইভেন্ট। এটি ফোকাস থাকা উইজেট থেকে বাইরের দিকে পাঠানো হয়, তাই কী-টি যে-ই বাইন্ড করুক, **হ্যান্ডলারসহ সবচেয়ে কাছের উইজেট এটি চালায়**।

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## কী টেবিল

একটি উইজেটের `keys` কী স্পেককে কমান্ডের সঙ্গে মেলায়। ফোকাস পথের কোনো উইজেটে একটি কী পৌঁছালে, তার `on_key`-এর আগে তার টেবিল দেখা হয়। টেবিলগুলো ক্লাস হায়ারার্কি ধরে নিচের দিকে মিশে যায়, এবং সাবক্লাসের বাইন্ডিং জেতে।

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **কী স্পেক** ছোট হাতের অক্ষরে লেখা হয়, মডিফায়ার এই ক্রমে: `ctrl+alt+shift+super`; স্পেস হলো `space`, `+` হলো `plus`। কর্ড হলো ফাঁকা জায়গা দিয়ে আলাদা করা কয়েকটি কী: `"ctrl+k b"`। যে স্পেক কোনো কী-র সঙ্গে মিলতে পারে না, ক্লাস তৈরির সময়েই তা বাতিল হয়।
- **যে কমান্ড কেউ সামলায় না তা নিষ্ক্রিয়**, এবং নিষ্ক্রিয় কমান্ডের কী এমনভাবে এগিয়ে যায় যেন সেটি বাইন্ড করাই নেই।
- **সবচেয়ে কাছের হ্যান্ডলার সিদ্ধান্ত নেয়।** কেন নয় তা বলতে [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) ওভাররাইড করুন (ধূসর মেনু আইটেম বা কী বার আইটেম এটি টুলটিপ হিসেবে দেখায়); [`enables()`](../../reference/navkit/widget.md#widgetenables) হলো `not refusal(...)`।
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) টগলের জন্য `True`/`False` ফেরত দেয়, যা মেনু টিক চিহ্ন হিসেবে দেখায়; অন্য সব কিছুর জন্য `None`।
- এগুলো রিঅ্যাক্টিভ অবস্থা থেকে পড়ুন: মেনু ও কী বার প্রতি ফ্রেমে এগুলো জিজ্ঞাসা করে।

মার্কআপে টেবিলটি রুটের ওপর একটি `keys:` ব্লক:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## অ্যাপ্লিকেশনের টেবিল

`Application.keys` যেকোনো উইজেটের আগে দেখা হয়, এমন কী-র জন্য যা সব জায়গায় কাজ করতে হবে, এবং **কোনো মোডাল খোলা থাকলে এটি সরে দাঁড়ায়**। অ্যাপ্লিকেশনের নিজের `on_key` একটি কী দেখে সেই টেবিলের পরে এবং উইজেটগুলোর আগে।

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## কোড থেকে কমান্ড চালানো

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) একটি কমান্ড এমনভাবে চায় যেন তার কী চাপা হয়েছে; মেনু আইটেম ও কী বারের বোতাম এটিই ডাকে। [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) ও [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) জানায় মেনুকে কী দেখাতে হবে।

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## কী বার

Navigator-এর কী বার বাইন্ডিং থেকে পড়া হয়: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) হলো কীবোর্ড এখন যেখানে আছে সেখান থেকে কমান্ড চাওয়া প্রতিটি কী, সবচেয়ে কাছেরটি আগে। [`key_label()`](../../reference/navkit/commands.md#key_label) দেখানোর জন্য একটি কী-র নাম লেখে, আর [`key_for()`](../../reference/navkit/commands.md#key_for) একটি কমান্ড চালায় এমন কী খুঁজে দেয়।

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

ফলে কী বার *F3 View* পুরোপুরি দেখায় এবং *F4 Edit* ধূসর করে। যে কী-গুলো একটি উইজেট টেবিল ছাড়াই নেয় (তালিকার Space, কোনো মোডের তীরচিহ্ন কী), সেগুলো [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) `(label, caption)` জোড়া হিসেবে কী বারে দেয়। প্রতিটি কী হিন্টের জায়গা কী বারে, কখনো উইন্ডোর ফ্রেমে নয়।
