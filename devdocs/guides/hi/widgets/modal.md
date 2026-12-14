<!-- source: a743ccc0260b -->
# Modal

एक स्थिर, बीच में रखा गया, फ़्रेम वाला बॉक्स जो बंद होने तक सारा इनपुट अपने पास रखता है: वह फ़्रेम, शीर्षक और बंद करने का आइकन जो हर [Dialog](dialog.md) में होता है, बटनों और उत्तर के बिना। इसे ऐसे बॉक्स के लिए उपयोग करें जो कुछ दिखाता है और कोड द्वारा हटाया जाता है, जैसे "कृपया प्रतीक्षा करें"; जो कुछ भी पूछता है, उसके लिए `Dialog` उपयोग करें।

![एक मोडल बॉक्स जो बताता है कि वह एक डायरेक्टरी पढ़ रहा है](../../en/widgets/shots/modal.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

आकार `modal_width` और `modal_height` से बाइंड है, और बॉक्स बीच में रखा जाता है: इन्हें सेट करें, `width` और `height` को कभी नहीं, वरना दिखाए जाने पर बॉक्स पूरी स्क्रीन पर फैल जाता है।

## Python में

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

मोडल में कोई `execute()` नहीं है: इसे ऐप्लिकेशन के `overlay()` से दिखाएँ और `close()` से हटाएँ। जब तक यह दिख रहा है, इसके बाहर की कुंजियाँ और क्लिक कहीं नहीं पहुँचते, और इसके बंद होने पर फ़ोकस वहीं लौट जाता है जहाँ था।

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `title` | `""` | ऊपरी किनारे के बीच में, दोनों ओर एक स्पेस के साथ। |
| `modal_width`, `modal_height` | `50`, `10` | वह आकार जो यह माँगता है; यह बीच में रखा जाता है। |
| `closable` | `True` | क्या `[■]` कोना पेंट होता है और उस पर क्लिक बॉक्स बंद करता है। |
| `first_focus` | `None` | वह कंट्रोल जिस पर कीबोर्ड पहले जाता है, या टैब क्रम में पहला। |
| `help_topic` | `""` | जब कीबोर्ड यहाँ हो, तब F1 क्या दिखाता है। |

स्टाइल प्रॉपर्टी: `border` (डिफ़ॉल्ट `double`) और पार्ट `::title` और `::icon`। मोडल छाया डालता है।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Alt+अक्षर | उस कंट्रोल को सक्रिय करती है जिसका कैप्शन उस अक्षर को `~` से चिह्नित करता है |

Tab और Esc [Dialog](dialog.md) के हैं; केवल मोडल उन्हें अपने कंट्रोल पर छोड़ देता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Modal`](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
