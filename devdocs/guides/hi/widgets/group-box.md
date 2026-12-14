<!-- source: 9e5d10a7bc22 -->
# GroupBox

संबंधित कंट्रोलों के चारों ओर शीर्षक वाला एकल फ़्रेम, जैसे DOS Navigator की सिस्टम जानकारी अपने बॉक्स बनाती थी: Turbo Vision का फ़्रेम वाला व्यू, जिसकी ऊपरी पंक्ति पर एक लेबल होता है। यह कभी कीबोर्ड नहीं लेता; इसके भीतर के कंट्रोल लेते हैं।

![दो चेक बॉक्सों के चारों ओर Options शीर्षक वाला एक ग्रुप बॉक्स](../../en/widgets/shots/group-box.svg)

## मार्कअप में

चाइल्ड बॉक्स के अपने निर्देशांकों में रखे जाते हैं; फ़्रेम हर ओर की बाहरी पंक्ति और कॉलम ले लेता है, इसलिए पहला ख़ाली सेल `x: 1`, `y: 1` है।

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

## Python में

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

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `title` | `""` | ऊपरी किनारे पर कैप्शन, दो सेल अंदर, दोनों ओर एक ख़ाली सेल के साथ; `~A~` वाला भाग शॉर्टकट रंग में बनाया जाता है। ख़ाली: कोई कैप्शन नहीं। |

| स्टाइल प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `border` | `single` | फ़्रेम के अक्षर: बॉक्स कैरेक्टर सेटों में से एक (`single`, `double`...)। |

इसके पार्ट `title` और `shortcut` हैं, ताकि स्टाइलशीट कैप्शन और उसके चिह्नित अक्षर को रंग दे सके।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `GroupBox`](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [स्टाइलशीट](../06-stylesheets.md)
