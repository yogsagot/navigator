<!-- source: 312ba75240ee -->
# Cluster

[चेक बाकसहरू](check-boxes.md) को स्तम्भ र [रेडियो बटनहरू](radio-buttons.md) को स्तम्भमा जे साझा छ, Turbo Vision को `TCluster`: आफ्ना वस्तुहरू आफैँ पेन्ट गर्ने एउटा [Control](control.md), जसको हरेक वस्तु अगाडि चिन्ह भएको क्याप्सन हो; यो एरो कुञ्जीले तिनका बीच सर्छ र हरेक वस्तुको अक्षरको जवाफ दिन्छ। आफ्नै नियम भएको छनोटका लागि यसको सबक्लास बनाउनुहोस्; वस्तुको चिन्हले के देखाउँछ र Space ले त्यसलाई के गर्छ, सबक्लासको भिन्नता यति मात्र हो।

![पाँचमध्ये दुईवटा टपिङ छान्न मिल्ने संवाद बाकस; दुईवटा छानिएपछि बाँकी खैरो हुन्छन्](../../en/widgets/shots/cluster.svg)

## मार्कअपमा

Python मा लेखिएको सबक्लास पनि लाइब्रेरीका क्लस्टरहरूजस्तै मार्कअपमा राखिन्छ, र यसका `items` पनि तिनका जस्तै अनुवाद हुन्छन्:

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

तपाईंको क्लास आफ्नै मोड्युलमा पुगेपछि यसको ठाउँमा त्यसलाई इम्पोर्ट गर्नुहोस् (`from myapp.picks import Picks`)।

## Python मा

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

बाँकी काम बेस क्लासले गर्छ: एरो कुञ्जीहरू खैरो वस्तु नाघेर जान्छन्, क्लिक वा अक्षरले त्यस्तो वस्तु लिँदैन, र चिन्हहरू एप्लिकेसनको रूपबाट आउँछन् (`[X]`, `(•)`, वा बाकसहरू)। आफ्ना वस्तुहरूभन्दा छोटो क्लस्टर दोस्रो स्तम्भमा जारी रहन्छ।

टाइप सेलेक्टर पूरै क्लास-पदानुक्रममा क्लासको नामले मिल्छ, त्यसैले `Cluster::item:disabled` ले यसले लिन नसक्ने वस्तुहरूलाई पहिले नै खैरो बनाउँछ; यसका रङ यसले आफैँ दिनुपर्छ, यहाँ संवाद बाकसका क्लस्टर रङहरूमा:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

बरु `CheckBoxes` को सबक्लास बनाउनुहोस् भने यसको रूप पनि तपाईंले विरासतमा पाउनुहुन्छ।

## सबक्लासले के ओभरराइड गर्छ

| मेथड | बेस क्लासको उत्तर | यसले के निर्णय गर्छ |
|---|---|---|
| `chosen(index)` | `False` | वस्तु अन छ कि छैन। |
| `toggle(index)` | केही होइन | Space, क्लिक वा वस्तुको अक्षरले के गर्छ। |
| `mark_index(index)` | छानिएको भए `1`, नत्र `0` | पाँचवटा चिन्हमध्ये कुन देखाउँछ: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`। |
| `mark_states(index)` | `{"checked": chosen}` | `::mark` पार्टको स्टाइल कुन अवस्थाहरूद्वारा तय हुन्छ। |
| `item_enabled(index)` | यसको `enable_mask` बिट | यसलाई छान्न मिल्छ कि मिल्दैन। |

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `items` | `[]` | क्याप्सनहरू, हरेकमा ऐच्छिक `~letter~` सहित। |
| `value` | `0` | के छानिएको छ; यसको अर्थ सबक्लासले तय गर्छ (हरेक वस्तुको एउटा बिट, वा एउटा इन्डेक्स)। |
| `sel` | `0` | किबोर्ड कुन वस्तुमा छ। यसलाई सार्नु छान्नु होइन। |
| `enable_mask` | `-1` | हरेक वस्तुको एउटा बिट: खाली बिटले वस्तुलाई खैरो बनाउँछ। |
| `tooltips` | `[]` | हरेक वस्तुको एउटा, `items` सँग मेल खाने गरी; `""` भए क्लस्टरको `tooltip` प्रयोग हुन्छ। |
| `look` (स्टाइल) | `auto` | चिन्हहरू: `auto` ले एप्लिकेसनलाई पछ्याउँछ, वा नामद्वारा एउटा सेट। |

पार्टहरू: `::item`, `::mark` र `::shortcut`, `:selected` (फोकस हुँदा किबोर्ड भएको वस्तु) र `:disabled` सहित। कुञ्जीहरू: Up/Down ले सार्छन्, Left/Right ले एक स्तम्भ सार्छन्, Home/End, Space ले टगल गर्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Cluster`](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) र [RadioButtons](radio-buttons.md), लाइब्रेरीका दुईवटा
- [Control](control.md), यसको बेस क्लास
