<!-- source: 9e5d10a7bc22 -->
# GroupBox

सम्बन्धित कन्ट्रोलहरू वरिपरि शीर्षकसहितको एकल फ्रेम, जसरी DOS Navigator को System Information ले आफ्ना बाकसहरू कोर्थ्यो: माथिल्लो लाइनमा लेबल भएको Turbo Vision को फ्रेमसहितको भ्यू। यसले कहिल्यै किबोर्ड लिँदैन; यसभित्रका कन्ट्रोलहरूले लिन्छन्।

![दुईवटा चेक बाकस वरिपरि Options शीर्षक भएको समूह बाकस](../../en/widgets/shots/group-box.svg)

## मार्कअपमा

चाइल्डहरू बाकसको आफ्नै निर्देशाङ्कमा राखिन्छन्; फ्रेमले हरेक छेउको बाहिरी पङ्क्ति र स्तम्भ लिन्छ, त्यसैले पहिलो खाली सेल `x: 1`, `y: 1` हो।

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Python मा

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `title` | `""` | माथिल्लो किनारामा, दुई सेल भित्र, दुवैतिर एक खाली ठाउँसहितको क्याप्सन; `~A~` भाग सर्टकट रङमा कोरिन्छ। खाली: क्याप्सन छैन। |

| स्टाइल प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `border` | `single` | फ्रेमका अक्षरहरू: बाकस क्यारेक्टर सेटहरू (`single`, `double`...) मध्ये एउटा। |

यसका पार्टहरू `title` र `shortcut` हुन्, जसले स्टाइलसिटलाई क्याप्सन र यसको चिन्ह लगाइएको अक्षर रङ्गाउन दिन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `GroupBox`](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [स्टाइलसिट](../06-stylesheets.md)
