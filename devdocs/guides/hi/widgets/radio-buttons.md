<!-- source: 6d035ea79436 -->
# RadioButtons

विकल्पों का एक कॉलम जिनमें से ठीक एक लिया जाता है: Turbo Vision का `TRadioButtons`। इसका `value` लिए गए विकल्प का इंडेक्स है। यह एक [Cluster](cluster.md) है, जैसे [CheckBoxes](check-boxes.md) हैं।

![संवाद बॉक्स में तीन रेडियो बटन, दूसरा चुना हुआ](../../en/widgets/shots/radio-buttons.svg)

## मार्कअप में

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

## Python में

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

उत्तर को इंडेक्स के रूप में या उसके कैप्शन के रूप में पढ़ें:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `items` | `[]` | कैप्शन, हर एक वैकल्पिक `~A~` अक्षर के साथ। |
| `value` | `0` | लिए गए आइटम का इंडेक्स। |
| `sel` | `0` | वह आइटम जिस पर कीबोर्ड है; यहाँ इसे चलाने से आइटम भी ले लिया जाता है। |
| `enable_mask` | `-1` | वे आइटम जो लिए जा सकते हैं, हर एक का एक बिट; साफ़ किया गया बिट आइटम को धूसर कर देता है। |
| `tooltips` | `[]` | हर आइटम का टूलटिप, `items` के क्रम में। |
| `choice` | | लिया गया कैप्शन, बिना `~` चिह्न के (केवल पढ़ने के लिए)। |

`height` में जितनी समाती हैं उससे अधिक पंक्तियाँ एक और कॉलम में जारी रहती हैं।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Up, Down, Home, End | चलें, और जिस आइटम पर पहुँचे उसे लें |
| Left, Right | अगला कॉलम, जब कई हों |
| Space | आइटम लें |
| Alt+अक्षर, अक्षर | वह आइटम लें जिसका कैप्शन उस अक्षर को चिह्नित करता है |

क्लिक पॉइंटर के नीचे का आइटम ले लेता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `RadioButtons`](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
