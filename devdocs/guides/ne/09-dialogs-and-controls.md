<!-- source: 6b5688c2e2ed -->
# संवाद बाकस र कन्ट्रोलहरू

संवाद बाकस एउटा [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) हो: फ्रेम भएको, बीचमा राखिएको, मोडल बाकस, जसमा बटनहरूको एउटा पङ्क्ति र एउटा जवाफ हुन्छ। यो पृष्ठले एउटा संवाद बाकस बनाउँछ, चलाउँछ र यसले दिएको जवाफ पढ्छ।

## मार्कअपमा संवाद बाकस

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

- `modal_width`/`modal_height` ले बाकसको आकार दिन्छन्; बेस क्लासले यसलाई बीचमा राख्छ।
- `buttons:` लाइन नभए संवाद बाकसले तल OK र रद्द देखाउँछ।
- Tab ले कन्ट्रोलहरूमा ट्री क्रममा घुमाउँछ, संवाद बाकसका आफ्नै बटनहरू अन्तिममा। Alt+अक्षरले त्यो कन्ट्रोलमा पुर्‍याउँछ जसको क्याप्सनले त्यो अक्षरलाई `~` ले चिन्ह लगाएको छ।

## कन्ट्रोलहरू

| कन्ट्रोल | यसमा के हुन्छ |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` भए लाइनमा बेरिन्छ; कहिल्यै फोकस हुँदैन |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | एउटा क्याप्सन, जसको `~X~` अक्षरले यसको `link` लाई फोकस दिन्छ |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | पाठको एउटा लाइन, `value`; `password: True` ले `*` देखाउँछ |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | एउटै पङ्क्तिमा `Label`, `InputLine` र ऐच्छिक इतिहास बटन; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` बिटहरूको सेट हो, वस्तु *i* का लागि बिट *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` छानिएको इन्डेक्स हो |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` पठाउँछ (emit) |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` र एउटा `cursor` |

एक पङ्क्तिका कन्ट्रोलहरू (`Label`, `InputLine`, `Field`, `StaticText`) पूर्वनिर्धारित रूपमा एक पङ्क्ति अग्ला हुन्छन्; तिनमा `height: 1` नलेख्नुहोस्।

### इतिहास

`Field` मा `history_id` ले `▐↓▌` बटन थप्छ, जसले त्यही id भएका फिल्डहरूमा पहिले टाइप गरिएका लाइनहरू खसाल्छ। OK ले लाइन रेकर्ड गर्छ; रद्दले गर्दैन। Id हरू संवाद बाकसहरूबीच साझा गरिने सादा स्ट्रिङ हुन्:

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

इतिहासको सट्टा निश्चित सूची चाहिए: फिल्डको `choices` Python बाट सेट गर्नुहोस् (`self.target.choices = ["/", "/tmp"]`)।

## बटनहरू

`buttons:` ले संवाद बाकसले देखाउने पङ्क्ति छान्छ:

| `buttons` | पङ्क्ति | जवाफ |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (पूर्वनिर्धारित) | OK, रद्द | `accept()`, `None` |
| `"ok-cancel-help"` | OK, रद्द, मद्दत | माथि जस्तै |
| `"yes-no"` | हो, होइन | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | हो, होइन, रद्द | `True`, `False`, `None` |
| `"none"` | केही पनि होइन | संवाद बाकसका आफ्नै बटनहरूले जे भन्छन् |

अरू बटनहरू: `buttons: "none"` लेख्नुहोस्, आफ्ना बटनहरू [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) मा राख्नुहोस् र तिनलाई `buttons_row` मा सूचीबद्ध गर्नुहोस्, ताकि ट्याब क्रममा तिनीहरू अन्तिममा आऊन्।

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

- `default: True` त्यो बटन हो जसलाई फोकस जहाँ भए पनि Enter ले थिच्छ।
- `command:` ले बटनलाई क्लिक पठाउनुको सट्टा, यसको कुञ्जीले जस्तै, आदेश माग्न लगाउँछ।
- `prompt` बटनहरूमाथिको सन्देश हो; यो खाली नभएसम्म मात्र देखिन्छ।

## संवाद बाकस चलाउने

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) ले संवाद बाकस देखाउँछ र बन्द हुँदा यसको जवाफ फर्काउँछ। **ह्यान्डलरले यसलाई सुरु गर्छ र फर्कन्छ; कहिल्यै यसलाई await गर्दैन**, किनकि संवाद बाकस पेन्ट गर्ने लुप ह्यान्डलरले नै समातेको हुन्छ। तपाईंले त्यसो गर्न खोज्नुभयो भने `execute()` ले एक्सेप्सन उठाउँछ।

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

सन्देश बाकसलाई आफ्नै डकुमेन्ट चाहिँदैन:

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

## Python मा बनाइएको संवाद बाकस, स्क्रिनबिना चलाइएको

मार्कअप बिल्कुलै नभए पनि यही काम गर्छ। संवाद बाकसका चाइल्ड विजेटहरूले दिइएको ज्यामिति राख्छन्:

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

## प्रमाणीकरण

OK ले संवाद बाकस बन्द गर्नुअघि [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) लाई सोधिन्छ। प्रयोगकर्ताले टाइप गरेकोसहित बाकस खुलै राख्न False फर्काउनुहोस्; किन भन्ने कुरा आफैँ भन्नुहोस्।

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

खारेज गर्नुअघि सोध्ने (Esc, बन्द गर्ने आइकन, बाहिर क्लिक) काम [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) र [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) को हो, विन्डोसँग भएकै जोडी (हेर्नुहोस् [विन्डो र मेनुहरू](10-windows-and-menus.md#बन्द-गर्नुअघि-सोध्ने))।

Python बाट, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) ले संवाद बाकसलाई त्यो जवाफसहित बन्द गर्छ।

## चार नियम

- **ह्यान्डलरले संवाद बाकस सुरु गर्छ; त्यसको प्रतीक्षा गर्दैन।** `self.spawn(self.work())`, अनि `work` भित्र `await dialog.execute()`।
- **संवाद बाकसको ज्यामिति बाइन्ड गरिएको हुन्छ।** `modal_width`/`modal_height` सेट गर्नुहोस्, कहिल्यै `width`/`height` होइन: संवाद बाकस देखाउँदा लिटरल आकार पूरा स्क्रिनमा बदलिन्छ, र बेस क्लासको बाइन्डिङमाथि मान दिँदा एक्सेप्सन उठ्छ।
- **व्युत्पन्न संवाद बाकसका कन्ट्रोलहरू ट्रीमा यसको बेस क्लासका बटनहरूपछि आउँछन्।** `Dialog` ले आफ्ना बटनहरू ट्याब क्रमको अन्तमा सार्छ; आफ्नै बटन भएको संवाद बाकसले तिनलाई `buttons_row` मा सूचीबद्ध गर्छ।
- **इफेक्टहरू `__init__` मा होइन, `mounted()` मा राखिन्छन्**, किनकि संवाद बाकस बन्द हुँदा हटाइन्छ र त्यसले तिनलाई डिस्पोज गर्छ।

## लेआउटहरू

लेआउटले आफ्ना चाइल्ड विजेटहरू राख्छ; तिनले `x`/`y`/`anchors` लिँदैनन्। प्रत्येक चाइल्डले स्टाइल संकेतहरूले ठाउँ माग्छ: `basis` (सेलहरू), `grow` (बाँकी रहेकोको भाग, पूर्वनिर्धारित रूपमा 1)।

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` र `StackLayout` `navml/widgets/layout/` मा छन्।
