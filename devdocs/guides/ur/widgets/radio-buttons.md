<!-- source: 6d035ea79436 -->
# RadioButtons

انتخابات کا ایک کالم جس میں سے ٹھیک ایک لیا جاتا ہے: Turbo Vision کا `TRadioButtons`۔ اس کی `value` لیے گئے انتخاب کا انڈیکس ہے۔ ایک [Cluster](cluster.md)، جیسے [CheckBoxes](check-boxes.md) ہیں۔

![ایک ڈائیلاگ باکس میں تین ریڈیو بٹن، دوسرا لیا ہوا](../../en/widgets/shots/radio-buttons.svg)

## مارک اپ میں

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

## Python میں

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

جواب کو انڈیکس کے طور پر یا اس کے کیپشن کے طور پر پڑھیں:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `items` | `[]` | کیپشن، ہر ایک اختیاری `~A~` حرف کے ساتھ۔ |
| `value` | `0` | لیے گئے آئٹم کا انڈیکس۔ |
| `sel` | `0` | وہ آئٹم جس پر کی بورڈ ہے؛ یہاں اسے حرکت دینے سے آئٹم بھی لے لیا جاتا ہے۔ |
| `enable_mask` | `-1` | وہ آئٹمز جو لیے جا سکتے ہیں، ہر ایک کا ایک بٹ؛ صاف کیا گیا بٹ آئٹم کو مدھم کر دیتا ہے۔ |
| `tooltips` | `[]` | ہر آئٹم کا ٹول ٹپ، `items` کے ساتھ ترتیب میں۔ |
| `choice` | | لیا گیا کیپشن، اس کے `~` نشان کے بغیر (صرف پڑھنے کے لیے)۔ |

`height` میں سمانے سے زیادہ قطاریں ایک اور کالم میں جاری رہتی ہیں۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Up، Down، Home، End | حرکت، اور جس آئٹم پر پہنچیں اسے لینا |
| Left، Right | اگلا کالم، جب کئی ہوں |
| Space | آئٹم لینا |
| Alt+حرف، حرف | وہ آئٹم لینا جس کا کیپشن اس حرف کو نمایاں کرتا ہے |

کلک پوائنٹر کے نیچے والا آئٹم لے لیتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `RadioButtons`](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md)، [ChoiceField](choice-field.md)، [Cluster](cluster.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
