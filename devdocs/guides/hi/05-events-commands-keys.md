<!-- source: 720aa5a61f92 -->
# इवेंट, कमांड और कुंजियाँ

इनपुट नीचे की ओर उस विजेट तक जाता है जिस पर फ़ोकस है; विजेट के अपने इवेंट उससे ऊपर की ओर जाते हैं। कमांड वह इवेंट है जिसे उपयोगकर्ता कुंजी, मेनू या बटन से माँगता है, कीबोर्ड चाहे जहाँ हो।

## इवेंट और उनके हैंडलर

[`Event`](../../reference/navkit/events.md#event) एक फ़्रोज़न (frozen) dataclass है। उसके हैंडलर का नाम क्लास के नाम से बनता है: `Event` हटाइए, बाकी को snake_case में लिखिए, आगे `on_` लगाइए।

| इवेंट | हैंडलर |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (आपका अपना) | `on_click` |
| `MakeDirectory` (एक कमांड) | `on_make_directory` |

हर हैंडलर `async def` होता है और इवेंट निपटा लेने पर `True` लौटाता है।

## अपने इवेंट भेजना

इवेंट घोषित कीजिए, उसे विजेट के `emits` में लिखिए, और [`emit()`](../../reference/navkit/widget.md#widgetemit) से भेजिए। इवेंट पहले स्वयं विजेट के पास जाता है, फिर एक-एक करके हर पूर्वज (ancestor) के पास, फिर ऐप्लिकेशन के पास, और उस पहले हैंडलर पर रुक जाता है जो `True` लौटाता है।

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

मार्कअप किसी चाइल्ड के इवेंट को उसकी id के ज़रिए एक मेथड से जोड़ता है: `on_<id>_<event>` (देखें [`.nml` भाषा](07-nml-syntax.md))।

## कमांड

[`Command`](../../reference/navkit/commands.md#command) एक इवेंट है जिसमें मेनू और कुंजी पट्टी के लिए एक `title` होता है। उसे फ़ोकस वाले विजेट से बाहर की ओर भेजा जाता है, इसलिए **हैंडलर वाला सबसे नज़दीकी विजेट उसे चलाता है**, कुंजी चाहे किसी ने भी बाइंड की हो।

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

## कुंजी तालिकाएँ

विजेट का `keys` कुंजी स्पेसिफ़िकेशन (key spec) को कमांड से मैप करता है। जब कोई कुंजी फ़ोकस पथ पर स्थित किसी विजेट तक पहुँचती है, तो उसके `on_key` से पहले उसकी तालिका देखी जाती है। तालिकाएँ क्लास पदानुक्रम में नीचे की ओर मर्ज होती हैं, और सबक्लास की बाइंडिंग जीतती है।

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

- **कुंजी स्पेसिफ़िकेशन** छोटे अक्षरों में होते हैं, मॉडिफ़ायर इस क्रम में: `ctrl+alt+shift+super`; स्पेस `space` है, `+` है `plus`। कॉर्ड (chord) खाली जगह से अलग की गई कुंजियाँ है: `"ctrl+k b"`। जो स्पेसिफ़िकेशन किसी कुंजी से मेल नहीं खा सकता, उसे क्लास बनते समय ही अस्वीकार कर दिया जाता है।
- **जिस कमांड को कोई नहीं संभालता, वह अक्षम होता है**, और अक्षम कमांड की कुंजी आगे निकल जाती है, मानो वह बाइंड ही न हो।
- **सबसे नज़दीकी हैंडलर फ़ैसला करता है।** कारण बताने के लिए [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) को ओवरराइड कीजिए (धूसर मेनू आइटम या कुंजी पट्टी आइटम उसे टूलटिप के रूप में दिखाता है); [`enables()`](../../reference/navkit/widget.md#widgetenables) बराबर है `not refusal(...)` के।
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) टॉगल के लिए `True`/`False` लौटाता है, जिसे मेनू टिक के रूप में दिखाता है; बाकी हर चीज़ के लिए `None`।
- इन्हें रिएक्टिव स्टेट से पढ़िए: मेनू और कुंजी पट्टी हर फ़्रेम में इनसे पूछते हैं।

मार्कअप में तालिका रूट पर एक `keys:` ब्लॉक होती है:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## ऐप्लिकेशन की तालिका

`Application.keys` को किसी भी विजेट से पहले देखा जाता है, उन कुंजियों के लिए जिन्हें हर जगह काम करना है, और **जब तक कोई मोडल खुला है, वह एक ओर हट जाती है**। ऐप्लिकेशन का अपना `on_key` कुंजी को इस तालिका के बाद और विजेटों से पहले देखता है।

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

## कोड से कमांड चलाना

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) कमांड को ऐसे माँगता है मानो उसकी कुंजी दबाई गई हो; मेनू आइटम और कुंजी पट्टी के बटन इसी को बुलाते हैं। [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) और [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) वह बताते हैं जो मेनू को दिखाना है।

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## कुंजी पट्टी

Navigator की कुंजी पट्टी बाइंडिंग से पढ़ी जाती है: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) वे सभी कुंजियाँ हैं जो कीबोर्ड की वर्तमान जगह से कोई कमांड माँगती हैं, सबसे नज़दीकी पहले। [`key_label()`](../../reference/navkit/commands.md#key_label) कुंजी को दिखाने लायक़ रूप में लिखता है, और [`key_for()`](../../reference/navkit/commands.md#key_for) वह कुंजी ढूँढता है जो किसी कमांड को चलाती है।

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

इसलिए कुंजी पट्टी *F3 View* को पूरा दिखाती है और *F4 Edit* को धूसर। जो कुंजियाँ कोई विजेट बिना तालिका के लेता है (सूची का Space, किसी मोड के तीर), उन्हें [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) `(label, caption)` जोड़ियों के रूप में कुंजी पट्टी को देता है। हर कुंजी संकेत कुंजी पट्टी पर होता है, विंडो के फ़्रेम में कभी नहीं।
