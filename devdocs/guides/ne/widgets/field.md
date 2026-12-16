<!-- source: 42c4982f6bf9 -->
# Field

एउटा क्याप्सन र त्यसले नाम दिने लाइन, छेउछेउमा, पहिले टाइप गरिएका लाइनहरू ड्रप गर्ने ऐच्छिक `▐↓▌` बटनसहित: एउटा पङ्क्तिमा [Label](label.md), [InputLine](input-line.md) र [History](history-list.md) बटन। धेरैजसो संवाद बाकसले पाठको एउटा लाइन माग्ने तरिका यही हो।

![संवाद बाकसमा दुई फिल्ड, पहिलोमा इतिहास बटनसहित](../../en/widgets/shots/field.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

फिल्ड एक पङ्क्ति अग्लो हुन्छ; `height: 1` नलेख्नुहोस्। एउटै `history_id` भएका फिल्डहरूमा टाइप गरिएका लाइनहरू ती सबैले प्रस्ताव गर्छन्; OK ले लाइन रेकर्ड गर्छ, Cancel ले गर्दैन।

## Python मा

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` दुवैतर्फ भित्रको लाइनसम्म पुग्छ (`field.entry.value`); यसलाई `accept()` बाट पढ्नुहोस्।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `value` | `""` | लाइनमा भएको पाठ (`entry.value` को उपनाम)। |
| `label_text` | `""` | एउटा `~A~` भाग भएको क्याप्सन। |
| `label_width` | `12` | लाइन सुरु हुनुअघि क्याप्सनले लिने स्तम्भहरू। |
| `history_id` | `""` | लाइनले सम्झिने इतिहास; एउटाको नाम दिँदा `▐↓▌` बटन देखिन्छ, जसले तीन स्तम्भ लिन्छ। |
| `choices` | `[]` | इतिहासको सट्टा बटनले ड्रप गर्ने स्थिर सूची। |
| `key` | `""` | फिल्डले नामअनुसार के सम्पादन गर्छ, आफ्ना फिल्डहरूलाई सुरुको मान दिने र सङ्कलन गर्ने पृष्ठका लागि। |

यसका भागहरूका id हुन्छन्: `caption` (`Label`), `entry` (`InputLine`) र `history` (बटन)।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Alt+अक्षर | किबोर्डलाई लाइनमा राख्छ, अक्षर चाहिँ क्याप्सनले चिन्ह लगाएको हो |
| Down | इतिहास वा छनोटहरू ड्रप गर्छ |

अरू हरेक कुञ्जी [InputLine](input-line.md) को हो।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Field`](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
