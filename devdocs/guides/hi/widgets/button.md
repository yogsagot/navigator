<!-- source: c05477d6bb32 -->
# Button

बीच में रखे कैप्शन और आधे ब्लॉक की छाया वाला एक दबाने योग्य बॉक्स: Turbo Vision का `TButton`, जैसा DOS Navigator उसे बनाता है। `►` और `◄` उस बटन को चिह्नित करते हैं जिसे Enter दबाएगा। दबाए जाने पर यह अपना `command` माँगता है, या एक क्लिक भेजता है।

![एक फ़ील्ड के बगल में Browse बटन वाला संवाद बॉक्स, OK और Cancel के ऊपर](../../en/widgets/shots/button.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

बटन दो पंक्ति ऊँचा होता है (उसका चेहरा और उसकी छाया) और अपने चेहरे से एक कॉलम चौड़ा। `on_click:` एक पंक्ति का हैंडलर है; कोई पंक्ति न हो, तो `id` वाले चाइल्ड पर क्लिक Python वाले आधे भाग तक `on_<id>_click` के रूप में पहुँचता है:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python में

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

जो बटन क्लिक भेजने के बजाय कोई कमांड चलाता है, वह उसे `command=` के रूप में लेता है: एक कमांड क्लास या इंस्टेंस, जिसे वैसे ही माँगा जाता है जैसे कोई कुंजी या मेनू आइटम माँगता।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `text` | `""` | कैप्शन, जिसमें एक `~A~` हिस्सा उस अक्षर को चिह्नित करता है जो इसे दबाता है। |
| `default` | `False` | क्या Enter संवाद बॉक्स में कहीं से भी इस बटन को दबाता है। हर संवाद बॉक्स में एक। |
| `command` | `None` | दबाए जाने पर माँगी जाने वाली कमांड क्लास या इंस्टेंस; `None` होने पर इसके बजाय एक क्लिक भेजा जाता है। |
| `flat` | `False` | बिना छाया के बनाया जाता है, चेहरा पूरा आयत भरता है: किसी पंक्ति के बगल में एक छोटा, एक पंक्ति का बटन। |
| `down` | `False` | क्या इसे दबा हुआ बनाया जाता है: माउस के नीचे या Space के नीचे दबा रखा गया। |

## इवेंट और कुंजियाँ

| इवेंट | कब |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, इसके Alt+अक्षर या क्लिक से दबाया जाए, और इसका कोई `command` न हो |

| कुंजी | यह क्या करती है |
|---|---|
| Enter, Space | इसे दबाती है; Space छोड़े जाने पर क्लिक करता है |
| Alt+अक्षर | संवाद बॉक्स में कहीं से भी कीबोर्ड लेकर इसे दबाती है |
| Left, Up, Right, Down | कीबोर्ड को पंक्ति के पड़ोसी बटन पर ले जाती है |

क्लिक तब आता है जब माउस बटन इसके ऊपर छोड़ा जाता है। इसका टूलटिप उन कुंजियों के नाम बताता है जो इसे दबाती हैं।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Button`](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md), [इवेंट, कमांड और कुंजियाँ](../05-events-commands-keys.md)
