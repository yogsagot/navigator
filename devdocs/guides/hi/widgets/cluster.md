<!-- source: 312ba75240ee -->
# Cluster

[चेक बॉक्स](check-boxes.md) के एक कॉलम और [रेडियो बटन](radio-buttons.md) के एक कॉलम में जो समान है, वह Turbo Vision का `TCluster`: एक [Control](control.md) जो अपने आइटम ख़ुद पेंट करता है, हर आइटम आगे एक चिह्न वाला कैप्शन, तीर कुंजियों से उनके बीच चलता है और हर आइटम के अक्षर का उत्तर देता है। अपने ख़ुद के नियम वाले विकल्प के लिए इसका सबक्लास बनाएँ; आइटम का चिह्न क्या दिखाता है और Space उसके साथ क्या करता है, यही सबक्लास का पूरा अंतर है।

![एक संवाद बॉक्स जिसमें पाँच में से दो टॉपिंग चुनी जा सकती हैं; दो चुन लेने पर बाकी धूसर हो जाती हैं](../../en/widgets/shots/cluster.svg)

## मार्कअप में

Python में लिखा गया सबक्लास मार्कअप में लाइब्रेरी के क्लस्टर की तरह रखा जाता है, और `items` का अनुवाद भी उन्हीं की तरह होता है:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

जब आपकी अपनी क्लास अपने अलग मॉड्यूल में हो, तो उसकी जगह उसे इम्पोर्ट करें (`from myapp.picks import Picks`)।

## Python में

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

बाकी काम बेस क्लास करती है: तीर कुंजियाँ धूसर आइटम को लाँघ जाती हैं, क्लिक या अक्षर उसे नहीं चुनता, और चिह्न ऐप्लिकेशन के रूप से आते हैं (`[X]`, `(•)`, या बॉक्स)। जो क्लस्टर अपने आइटम से छोटा हो, वह दूसरे कॉलम में आगे चलता है।

टाइप सेलेक्टर पूरी क्लास पदानुक्रम में क्लास के नाम से मेल खाता है, इसलिए `Cluster::item:disabled` पहले से उन आइटम को धूसर कर देता है जिन्हें यह नहीं ले सकता; इसके रंग देना इसका अपना काम है, यहाँ संवाद बॉक्स के क्लस्टर रंगों में:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

इसके बजाय `CheckBoxes` का सबक्लास बनाएँ, तो आपको उसका रूप भी विरासत में मिलता है।

## सबक्लास क्या ओवरराइड करता है

| मेथड | बेस क्लास का उत्तर | यह क्या तय करता है |
|---|---|---|
| `chosen(index)` | `False` | क्या आइटम चालू है। |
| `toggle(index)` | कुछ नहीं | Space, क्लिक या आइटम का अक्षर क्या करता है। |
| `mark_index(index)` | चुना गया हो तो `1`, नहीं तो `0` | यह पाँच में से कौन-सा चिह्न दिखाता है: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`। |
| `mark_states(index)` | `{"checked": chosen}` | वे स्थितियाँ जिनसे `::mark` पार्ट की स्टाइल तय होती है। |
| `item_enabled(index)` | इसका `enable_mask` बिट | क्या इसे चुना जा सकता है। |

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `items` | `[]` | कैप्शन, हर एक में वैकल्पिक `~letter~`। |
| `value` | `0` | क्या चुना गया है; इसका अर्थ सबक्लास तय करता है (हर आइटम का एक बिट, एक इंडेक्स)। |
| `sel` | `0` | कीबोर्ड किस आइटम पर है। इसे हिलाना चुनना नहीं है। |
| `enable_mask` | `-1` | हर आइटम का एक बिट: साफ़ बिट उसे धूसर करता है। |
| `tooltips` | `[]` | हर आइटम का एक, `items` के साथ क्रम में; `""` होने पर क्लस्टर का `tooltip` लिया जाता है। |
| `look` (स्टाइल) | `auto` | चिह्न: `auto` ऐप्लिकेशन का अनुसरण करता है, या नाम से एक सेट। |

पार्ट: `::item`, `::mark` और `::shortcut`, साथ में `:selected` (फ़ोकस होने पर कीबोर्ड वाला आइटम) और `:disabled`। कुंजियाँ: Up/Down चलाती हैं, Left/Right एक कॉलम चलाती हैं, Home/End, Space टॉगल करता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Cluster`](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) और [RadioButtons](radio-buttons.md), लाइब्रेरी के दो क्लस्टर
- [Control](control.md), इसकी बेस क्लास
