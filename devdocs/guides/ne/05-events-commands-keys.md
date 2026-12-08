<!-- source: 720aa5a61f92 -->
# इभेन्ट, आदेश र कुञ्जी

इनपुट तल फोकस भएको विजेटसम्म पुग्छ; विजेटका आफ्नै इभेन्टहरू त्यहाँबाट माथि जान्छन्। आदेश भनेको प्रयोगकर्ताले कुञ्जी, मेनु वा बटनबाट माग्ने इभेन्ट हो, किबोर्ड जहाँसुकै भए पनि।

## इभेन्ट र तिनका ह्यान्डलर

[`Event`](../../reference/navkit/events.md#event) एउटा frozen dataclass हो। यसको ह्यान्डलरको नाम क्लासको नामबाट बन्छ: `Event` हटाउनुहोस्, बाँकीलाई snake_case मा लेख्नुहोस्, अगाडि `on_` थप्नुहोस्।

| इभेन्ट | ह्यान्डलर |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (तपाईंको आफ्नै) | `on_click` |
| `MakeDirectory` (एउटा आदेश) | `on_make_directory` |

हरेक ह्यान्डलर `async def` हो र इभेन्ट सम्हालेपछि `True` फर्काउँछ।

## आफ्नै इभेन्ट पठाउनु

इभेन्ट घोषणा गर्नुहोस्, त्यसलाई विजेटको `emits` मा सूचीबद्ध गर्नुहोस्, र [`emit()`](../../reference/navkit/widget.md#widgetemit) गर्नुहोस्। इभेन्ट पहिले विजेट आफैँमा, त्यसपछि हरेक पुर्खा विजेटमा, अनि एप्लिकेसनमा पुग्छ, र `True` फर्काउने पहिलो ह्यान्डलरमा रोकिन्छ।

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

मार्कअपले बच्चा विजेटको इभेन्टलाई त्यसको id अनुसार मेथडसँग जोड्छ: `on_<id>_<event>` ([`.nml` भाषा](07-nml-syntax.md) हेर्नुहोस्)।

## आदेशहरू

[`Command`](../../reference/navkit/commands.md#command) मेनु र कुञ्जी पट्टीका लागि `title` भएको इभेन्ट हो। यो फोकस भएको विजेटबाट बाहिरतिर पठाइन्छ, त्यसैले कुञ्जी जसले बाइन्ड गरे पनि **ह्यान्डलर भएको सबैभन्दा नजिकको विजेटले यसलाई चलाउँछ**।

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

## कुञ्जी तालिकाहरू

विजेटको `keys` ले कुञ्जी स्पेसिफिकेसनलाई आदेशसँग जोड्छ। फोकस मार्गमा रहेको विजेटमा कुञ्जी पुग्दा, त्यसको `on_key` भन्दा पहिले त्यसको तालिका हेरिन्छ। तालिकाहरू क्लास पदानुक्रममा तलतिर मर्ज हुन्छन्, र सबक्लासको बाइन्डिङ जित्छ।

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

- **कुञ्जी स्पेसिफिकेसन** साना अक्षरमा लेखिन्छ, मोडिफायरहरू `ctrl+alt+shift+super` क्रममा; स्पेस `space` हो, `+` चाहिँ `plus` हो। कर्ड (chord) भनेको खाली ठाउँले छुट्याइएका कुञ्जीहरू हुन्: `"ctrl+k b"`। कुनै कुञ्जीसँग मेल खान नसक्ने स्पेसिफिकेसन क्लास बन्दा नै अस्वीकार गरिन्छ।
- **कसैले नसम्हाल्ने आदेश निष्क्रिय हुन्छ**, र निष्क्रिय आदेशको कुञ्जी बाइन्ड नभएझैँ अगाडि बढ्छ।
- **सबैभन्दा नजिकको ह्यान्डलरले निर्णय गर्छ।** किन होइन भनेर बताउन [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) ओभरराइड गर्नुहोस् (खैरो पारिएको मेनु प्रविष्टि वा कुञ्जी पट्टीको वस्तुले यसलाई टुलटिपका रूपमा देखाउँछ); [`enables()`](../../reference/navkit/widget.md#widgetenables) भनेको `not refusal(...)` हो।
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) ले टगलका लागि `True`/`False` फर्काउँछ, जसलाई मेनुले टिक चिन्हका रूपमा देखाउँछ; अरू कुनै पनि कुराका लागि `None`।
- यिनलाई रियाक्टिभ अवस्थाबाट पढ्नुहोस्: मेनु र कुञ्जी पट्टीले हरेक फ्रेममा यिनलाई सोध्छन्।

मार्कअपमा तालिका रुट ब्लकको `keys:` ब्लक हो:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## एप्लिकेसनको तालिका

`Application.keys` कुनै पनि विजेटभन्दा पहिले हेरिन्छ, जहाँसुकै काम गर्नुपर्ने कुञ्जीहरूका लागि, र **मोडल खुला रहँदा यो पन्छिन्छ**। एप्लिकेसनको आफ्नै `on_key` ले कुञ्जीलाई त्यो तालिकापछि र विजेटहरूभन्दा पहिले देख्छ।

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

## कोडबाट आदेश चलाउनु

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) ले आदेशलाई त्यसको कुञ्जी थिचिएझैँ माग्छ; मेनु प्रविष्टि र कुञ्जी पट्टीका बटनहरूले यसैलाई बोलाउँछन्। [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) र [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) ले मेनुलाई देखाउन चाहिने कुराको उत्तर दिन्छन्।

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## कुञ्जी पट्टी

Navigator को कुञ्जी पट्टी बाइन्डिङहरूबाट पढिन्छ: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) भनेको किबोर्ड अहिले जहाँ छ त्यहाँबाट आदेश माग्ने हरेक कुञ्जी हो, नजिकको पहिले। [`key_label()`](../../reference/navkit/commands.md#key_label) ले कुञ्जीलाई देखाउने रूपमा लेख्छ, र [`key_for()`](../../reference/navkit/commands.md#key_for) ले आदेश चलाउने कुञ्जी पत्ता लगाउँछ।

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

त्यसैले कुञ्जी पट्टीले *F3 View* पूर्ण रूपमा र *F4 Edit* खैरो पारेर देखाउँछ। विजेटले तालिकाबिना लिने कुञ्जीहरू (सूचीको Space, कुनै मोडका तीर कुञ्जी) [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) ले `(label, caption)` जोडीका रूपमा कुञ्जी पट्टीलाई दिन्छ। हरेक कुञ्जी संकेत कुञ्जी पट्टीमै पर्छ, विन्डोको फ्रेममा कहिल्यै होइन।
