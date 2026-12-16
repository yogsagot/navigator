<!-- source: 36b89890519f -->
# MaskedField

छेउछेउमा एउटा क्याप्सन र एउटा [MaskedLine](masked-line.md): निश्चित ठाउँहरूमा अङ्कहरू, र अरू केही होइन। [Field](field.md) कै आकार, इतिहास बटनबिना।

![संवाद बाकसमा समय राखेको मास्क गरिएको फिल्ड](../../en/widgets/shots/masked-field.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Python मा

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` दुवैतर्फ भित्रको लाइनसम्म पुग्छ (`field.entry.value`)।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `value` | `""` | लाइनमा भएको पाठ (`entry.value` को उपनाम)। |
| `label_text` | `""` | एउटा `~A~` भाग भएको क्याप्सन। |
| `label_width` | `12` | लाइन सुरु हुनुअघि क्याप्सनले लिने स्तम्भहरू। |
| `mask` | `""` | आकार: `9` अङ्कको ठाउँ, अरू जे पनि अक्षरशः। |
| `base` | `10` | एउटा ठाउँले कुन अङ्कहरू लिन्छ, `0` देखि `base - 1` सम्म। |
| `page_keys` | `True` | PgUp र PgDn ले लाइनलाई दसले सार्छन् कि बाहिरतिर पठाउँछन्। |
| `key` | `""` | फिल्डले नामअनुसार के सम्पादन गर्छ, आफ्ना फिल्डहरूलाई सुरुको मान दिने र सङ्कलन गर्ने पृष्ठका लागि। |

यसका भागहरूका id हुन्छन्: `caption` (`Label`) र `entry` (`MaskedLine`)।

## कुञ्जीहरू

Alt+अक्षरले किबोर्डलाई लाइनमा राख्छ; अरू हरेक कुञ्जी [MaskedLine](masked-line.md) को हो।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `MaskedField`](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
