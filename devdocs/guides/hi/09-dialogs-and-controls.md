<!-- source: 6b5688c2e2ed -->
# संवाद बॉक्स और कंट्रोल

संवाद बॉक्स एक [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) है: फ़्रेम वाला, बीच में रखा गया, मोडल बॉक्स, जिसमें बटनों की एक पंक्ति और एक उत्तर होता है। यह पृष्ठ एक संवाद बॉक्स बनाता है, उसे चलाता है और उसका उत्तर पढ़ता है।

## मार्कअप में संवाद बॉक्स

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

- `modal_width`/`modal_height` बॉक्स का आकार तय करते हैं; बेस क्लास उसे बीच में रखती है।
- `buttons:` पंक्ति न हो तो संवाद बॉक्स नीचे OK और *रद्द करें* दिखाता है।
- Tab ट्री के क्रम में कंट्रोलों से होकर जाता है, संवाद बॉक्स के अपने बटन सबसे अंत में। Alt+अक्षर उस कंट्रोल तक पहुँचाता है जिसके कैप्शन में वह अक्षर `~` से चिह्नित है।

## कंट्रोल

| कंट्रोल | क्या रखता है |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` के साथ लपेटा हुआ; उस पर फ़ोकस कभी नहीं जाता |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | एक कैप्शन, जिसका `~X~` अक्षर उसके `link` पर फ़ोकस ले जाता है |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | पाठ की एक पंक्ति, `value`; `password: True` होने पर `*` दिखता है |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | एक पंक्ति में `Label`, `InputLine` और वैकल्पिक इतिहास बटन; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` एक बिट सेट है, आइटम *i* के लिए बिट *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` चुने गए आइटम का इंडेक्स है |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` भेजता है |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` और एक `cursor` |

एक पंक्ति वाले कंट्रोल (`Label`, `InputLine`, `Field`, `StaticText`) डिफ़ॉल्ट रूप से एक पंक्ति ऊँचे होते हैं; उनके नीचे `height: 1` न लिखें।

### इतिहास

`Field` पर `history_id` एक `▐↓▌` बटन जोड़ता है, जो उसी id वाले फ़ील्डों में पहले टाइप की गई पंक्तियों की सूची खोलता है। OK पंक्ति को दर्ज करता है; *रद्द करें* नहीं करता। Id सादी स्ट्रिंग हैं, जो सभी संवाद बॉक्सों में साझा होती हैं:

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

इतिहास के बजाय एक तय सूची: फ़ील्ड का `choices` Python से सेट करें (`self.target.choices = ["/", "/tmp"]`)।

## बटन

`buttons:` चुनता है कि संवाद बॉक्स कौन सी पंक्ति दिखाए:

| `buttons` | पंक्ति | उत्तर |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (डिफ़ॉल्ट) | OK, रद्द करें | `accept()`, `None` |
| `"ok-cancel-help"` | OK, रद्द करें, सहायता | ऊपर की तरह |
| `"yes-no"` | हाँ, नहीं | `True`, `False`; Esc पर `None` |
| `"yes-no-cancel"` | हाँ, नहीं, रद्द करें | `True`, `False`, `None` |
| `"none"` | कुछ नहीं | जो भी संवाद बॉक्स के अपने बटन कहें |

दूसरे बटन: `buttons: "none"` लिखें, अपने बटन एक [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) में रखें और उन्हें `buttons_row` में गिनाएँ, ताकि टैब क्रम में वे सबसे अंत में आएँ।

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

- `default: True` वह बटन है जिसे Enter दबाता है, फ़ोकस चाहे कहीं भी हो।
- `command:` से बटन क्लिक भेजने के बजाय एक कमांड माँगता है, जैसे उसकी कुंजी माँगती।
- `prompt` बटनों के ऊपर का संदेश है; वह तभी दिखता है जब तक वह ख़ाली नहीं है।

## संवाद बॉक्स चलाना

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) संवाद बॉक्स दिखाता है और बंद होने पर उसका उत्तर लौटाता है। **हैंडलर उसे शुरू करता है और लौट जाता है; वह उसका await कभी नहीं करता**, क्योंकि हैंडलर उस लूप को रोके रखता है जो संवाद बॉक्स को पेंट करता। ऐसा करने की कोशिश करने पर `execute()` एक्सेप्शन उठाता है।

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

संदेश बॉक्स को अपने अलग दस्तावेज़ की ज़रूरत नहीं होती:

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

## Python में बना संवाद बॉक्स, बिना स्क्रीन के चलाया गया

यही बिना किसी मार्कअप के भी काम करता है। संवाद बॉक्स के चाइल्ड विजेट वही ज्यामिति रखते हैं जो उन्हें दी जाती है:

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

## सत्यापन

OK के संवाद बॉक्स बंद करने से पहले [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) से पूछा जाता है। उपयोगकर्ता ने जो टाइप किया है उसके साथ बॉक्स को खुला रखने के लिए False लौटाएँ; कारण आपको ख़ुद बताना होगा।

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

ख़ारिज करने (Esc, बंद करने का आइकन, बाहर क्लिक) से पहले पूछना [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) और [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) का काम है, वही जोड़ी जो विंडो के पास होती है ([विंडो और मेनू](10-windows-and-menus.md#बंद-करने-से-पहले-पूछना) देखें)।

Python से, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) संवाद बॉक्स को उस उत्तर के साथ बंद करता है।

## चार नियम

- **हैंडलर संवाद बॉक्स शुरू करता है; उसका इंतज़ार नहीं करता।** `self.spawn(self.work())`, फिर `work` के अंदर `await dialog.execute()`।
- **संवाद बॉक्स की ज्यामिति बाउंड होती है।** `modal_width`/`modal_height` सेट करें, `width`/`height` कभी नहीं: संवाद बॉक्स दिखाए जाने पर लिटरल आकार पूरी स्क्रीन से बदल दिया जाता है, और बेस क्लास की बाइंडिंग के ऊपर मान असाइन करने पर एक्सेप्शन उठता है।
- **व्युत्पन्न संवाद बॉक्स के कंट्रोल ट्री में बेस क्लास के बटनों के बाद आते हैं।** `Dialog` अपने बटनों को टैब क्रम के अंत में ले जाता है; अपने ख़ुद के बटनों वाला संवाद बॉक्स उन्हें `buttons_row` में गिनाता है।
- **इफ़ेक्ट `mounted()` में रखें, `__init__` में नहीं**, क्योंकि संवाद बॉक्स बंद होने पर हटा दिया जाता है और इससे वे नष्ट हो जाते हैं।

## लेआउट

लेआउट अपने चाइल्ड विजेटों को स्वयं रखता है; वे `x`/`y`/`anchors` नहीं लेते। हर चाइल्ड स्टाइल संकेतों से जगह माँगता है: `basis` (सेल), `grow` (बची हुई जगह में हिस्सा, डिफ़ॉल्ट रूप से 1)।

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` और `StackLayout` `navml/widgets/layout/` में हैं।
