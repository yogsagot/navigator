<!-- source: a743ccc0260b -->
# Modal

स्थिर, बीचमा राखिएको, फ्रेम भएको बाकस, जसले बन्द नहुन्जेल सबै इनपुट आफूसँग राख्छ: हरेक [Dialog](dialog.md) मा हुने फ्रेम, शीर्षक र बन्द गर्ने आइकन, बटनहरू र जवाफबिना। केही देखाउने र कोडले हटाउने बाकसका लागि यसलाई प्रयोग गर्नुहोस्, जस्तै "कृपया पर्खनुहोस्"; केही सोध्ने जुनसुकै कुराका लागि `Dialog` प्रयोग गर्नुहोस्।

![डाइरेक्टरी पढ्दै छ भन्ने मोडल बाकस](../../en/widgets/shots/modal.svg)

## मार्कअपमा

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

आकार `modal_width` र `modal_height` मा बाइन्ड गरिएको हुन्छ, र बाकस बीचमा राखिन्छ: ती सेट गर्नुहोस्, `width` र `height` कहिल्यै होइन, नत्र देखाइँदा बाकस पूरै स्क्रिनभरि तन्किन्छ।

## Python मा

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

मोडलमा `execute()` हुँदैन: यसलाई एप्लिकेसनको `overlay()` ले देखाउनुहोस् र `close()` ले हटाउनुहोस्। यो देखिएको बेला यसबाहिरका कुञ्जी र क्लिक कतै पुग्दैनन्, र यो बन्द हुँदा फोकस पहिले जहाँ थियो त्यहीँ फर्कन्छ।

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

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `title` | `""` | माथिल्लो किनारामा बीचमा, दुवैतिर एक-एक खाली ठाउँसहित। |
| `modal_width`, `modal_height` | `50`, `10` | यसले माग्ने आकार; यो बीचमा राखिन्छ। |
| `closable` | `True` | `[■]` कुना पेन्ट हुन्छ र त्यसमा क्लिक गर्दा बाकस बन्द हुन्छ कि हुँदैन। |
| `first_focus` | `None` | किबोर्ड सबैभन्दा पहिले जाने कन्ट्रोल, वा ट्याब क्रमको पहिलो। |
| `help_topic` | `""` | किबोर्ड यहाँभित्र हुँदा F1 ले के देखाउँछ। |

स्टाइल प्रोपर्टीहरू: `border` (पूर्वनिर्धारित रूपमा `double`) र पार्टहरू `::title` र `::icon`। मोडलले छायाँ पार्छ।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Alt+अक्षर | क्याप्सनमा त्यो अक्षर `~` ले चिनाइएको कन्ट्रोल सक्रिय गर्छ |

Tab र Esc [Dialog](dialog.md) का हुन्; खाली मोडलले तिनलाई आफ्ना कन्ट्रोलहरूमा छोडिदिन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Modal`](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
