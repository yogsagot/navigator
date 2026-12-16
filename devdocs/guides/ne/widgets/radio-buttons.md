<!-- source: 6d035ea79436 -->
# RadioButtons

छनोटहरूको स्तम्भ, जसमध्ये ठ्याक्कै एउटा लिइन्छ: Turbo Vision को `TRadioButtons`। यसको `value` लिइएकोको इन्डेक्स हो। एउटा [Cluster](cluster.md), [CheckBoxes](check-boxes.md) जस्तै।

![संवाद बाकसमा तीन रेडियो बटन, दोस्रो लिइएको](../../en/widgets/shots/radio-buttons.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python मा

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

जवाफलाई इन्डेक्सका रूपमा वा यसको क्याप्सनका रूपमा पढ्नुहोस्:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `items` | `[]` | क्याप्सनहरू, हरेकमा ऐच्छिक `~A~` अक्षर। |
| `value` | `0` | लिइएको वस्तुको इन्डेक्स। |
| `sel` | `0` | किबोर्ड रहेको वस्तु; यहाँ यसलाई सार्दा वस्तु पनि लिइन्छ। |
| `enable_mask` | `-1` | लिन सकिने वस्तुहरू, हरेकको एक बिट; खाली बिटले वस्तुलाई धमिलो बनाउँछ। |
| `tooltips` | `[]` | हरेक वस्तुको टुलटिप, `items` सँग मेल खाने क्रममा। |
| `choice` | | लिइएको क्याप्सन, यसको `~` चिनोबिना (पढ्न मात्र)। |

`height` ले अटाउनेभन्दा बढी पङ्क्तिहरू अर्को स्तम्भमा जारी रहन्छन्।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Up, Down, Home, End | सर्छ, र सरेको ठाउँको वस्तु लिन्छ |
| Left, Right | धेरै स्तम्भ हुँदा, अर्को स्तम्भ |
| Space | वस्तु लिन्छ |
| Alt+अक्षर, अक्षर | क्याप्सनले त्यो अक्षर चिन्ह लगाएको वस्तु लिन्छ |

क्लिकले पोइन्टरमुनिको वस्तु लिन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `RadioButtons`](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
