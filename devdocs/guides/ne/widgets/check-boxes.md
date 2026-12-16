<!-- source: ab11515117ab -->
# CheckBoxes

एकअर्कासँग स्वतन्त्र अन/अफ बाकसहरूको एउटा स्तम्भ: Turbo Vision को `TCheckBoxes`। यसको `value` एउटै सङ्ख्या हो, हरेक वस्तुको लागि एक बिट, त्यसैले पहिलो र अन्तिममा टिक लगाइएका तीन बाकस `0b101` पढिन्छन्। [RadioButtons](radio-buttons.md) जस्तै, यो पनि एउटा [Cluster](cluster.md) हो।

![संवाद बाकसमा तीनवटा चेक बाकस, पहिलो र अन्तिममा टिक लगाइएको, बीचको मिश्रित](../../en/widgets/shots/check-boxes.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

टिकहरू Python बाट सङ्ख्याको रूपमा सुरुमा राख्नुहोस्: `dialog.options.value = 0b101`।

## Python मा

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

यसलाई बिटद्वारा वा क्याप्सनद्वारा फेरि पढ्नुहोस्:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` ले बाकसलाई `[?]` को रूपमा देखाउँछ, न अन न अफ: एकअर्कासँग नमिल्ने धेरै कुराहरूमाथिको एउटा संवाद बाकस। यस्तो बिट `value` मा अफ हुन्छ। थिच्दा यो अन हुन्छ; `tristate` मा भएको बिट फेरि `[?]` मा फर्कन सक्छ।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `items` | `[]` | क्याप्सनहरू, हरेकमा ऐच्छिक `~A~` अक्षरसहित। |
| `value` | `0` | टिक लगाइएका बाकसहरू, वस्तु *i* को लागि बिट *i*। |
| `mixed` | `0` | `[?]` देखाइने बाकसहरू। |
| `tristate` | `0` | थिच्दा `[?]` मा फर्काउन सकिने बाकसहरू। |
| `sel` | `0` | किबोर्ड भएको वस्तु; यसलाई सार्दा केहीमा पनि टिक लाग्दैन। |
| `enable_mask` | `-1` | परिवर्तन गर्न सकिने वस्तुहरू, हरेकको एक बिट; हटाइएको बिटले वस्तुलाई खैरो बनाउँछ। |
| `tooltips` | `[]` | हरेक वस्तुको टुलटिप, `items` सँग मिलाएर। |
| `checked` | | टिक लगाइएका क्याप्सनहरू, तिनका `~` चिन्हबिना (पढ्न मात्र)। |

`height` मा अटाउनेभन्दा बढी पङ्क्तिहरू अर्को स्तम्भमा जान्छन्। चिन्हहरू एप्लिकेसनको `--marks` (`[X]`, `[■]`...) वा स्टाइल प्रोपर्टी `look` अनुसार हुन्छन्।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Up, Down, Home, End | वस्तुहरूबीच सार्छ |
| Left, Right | अर्को स्तम्भ, धेरै भएमा |
| Space | वस्तुमा टिक लगाउँछ वा हटाउँछ |
| Alt+अक्षर, अक्षर | जुन वस्तुको क्याप्सनले त्यो अक्षर चिन्ह लगाउँछ, त्यसमा टिक लगाउँछ वा हटाउँछ |

क्लिकले पोइन्टरमुनिको वस्तुमा टिक लगाउँछ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `CheckBoxes`](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
