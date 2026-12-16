<!-- source: c05477d6bb32 -->
# Button

बीचमा क्याप्सन र आधा-ब्लकको छायाँ भएको, थिच्न मिल्ने बाकस: DOS Navigator ले कोर्ने Turbo Vision को `TButton`। `►` र `◄` ले Enter ले थिच्ने बटन देखाउँछन्। थिचिँदा यसले आफ्नो `command` माग्छ, नत्र एउटा क्लिक emit गर्छ।

![Field छेउमा Browse बटन भएको, OK र Cancel माथि रहेको संवाद बाकस](../../en/widgets/shots/button.svg)

## मार्कअपमा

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

बटन दुई पङ्क्ति अग्लो हुन्छ (यसको अनुहार र छायाँ) र अनुहारभन्दा एक स्तम्भ चौडा। `on_click:` एक लाइनको ह्यान्डलर हो; यो लाइन नभए, `id` भएको चाइल्डमा भएको क्लिक Python आधा भागमा `on_<id>_click` का रूपमा पुग्छ:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python मा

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

क्लिक emit गर्नुको सट्टा आदेश चलाउने बटनले त्यो आदेश `command=` मा लिन्छ: आदेशको क्लास वा इन्स्ट्यान्स, जसलाई कुञ्जी वा मेनु वस्तुले माग्ने तरिकाले नै मागिन्छ।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `text` | `""` | क्याप्सन, जसमा एउटा `~A~` ले बटन थिच्ने अक्षर चिनाउँछ। |
| `default` | `False` | संवाद बाकसको जुनसुकै ठाउँबाट Enter ले यो बटन थिच्छ कि थिच्दैन। एउटा संवाद बाकसमा एउटा मात्र। |
| `command` | `None` | थिचिँदा माग्ने आदेशको क्लास वा इन्स्ट्यान्स; `None` भए बरु क्लिक emit हुन्छ। |
| `flat` | `False` | छायाँबिना कोरिन्छ, अनुहारले पूरै आयत भर्छ: लाइनको छेउमा राखिने एक पङ्क्तिको सानो बटन। |
| `down` | `False` | थिचिएको रूपमा कोरिने कि नकोरिने: माउस वा Space मुनि थिचिराखिँदा। |

## इभेन्ट र कुञ्जीहरू

| इभेन्ट | कहिले |
|---|---|
| `ClickEvent` (`on_click`) | Enter, Space, यसको Alt+अक्षर वा क्लिकले थिचिँदा, र यसमा `command` नहुँदा |

| कुञ्जी | के गर्छ |
|---|---|
| Enter, Space | यसलाई थिच्छ; Space छोडिँदा क्लिक हुन्छ |
| Alt+अक्षर | संवाद बाकसको जुनसुकै ठाउँबाट किबोर्ड लिएर थिच्छ |
| Left, Up, Right, Down | किबोर्डलाई पङ्क्तिको छिमेकी बटनमा लैजान्छ |

माउसको बटन यसमाथि छोडिँदा क्लिक आउँछ। यसको टुलटिपले यसलाई थिच्ने कुञ्जीहरूको नाम दिन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Button`](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md), [इभेन्ट, आदेश र कुञ्जी](../05-events-commands-keys.md)
