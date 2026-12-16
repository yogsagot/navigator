<!-- source: ff1567019586 -->
# ChoiceLine

छानेर भरिने, कहिल्यै टाइप नगरिने लाइन: यसको पाठ एउटा स्थिर सूचीबाट मात्र आउन सक्छ, जुन यसको छेउको `▐↓▌` बटनले ड्रप गर्छ (तल खोल्छ)। यो [InputLine](input-line.md) जस्तै देखिन्छ र त्यसैगरी फोकस लिन्छ, त्यसैले टाइप गल्ती हुनै सक्दैन। धेरैजसो संवाद बाकसहरूले यसलाई [ChoiceField](choice-field.md) मार्फत प्रयोग गर्छन्, जसले क्याप्सन र बटन थप्छ।

!["root" राखिएको छनोट लाइन, यसको ड्रप बटनसहित](../../en/widgets/shots/choice-line.svg)

## मार्कअपमा

सूची बटनको हो: `choices` दिइएको र लाइनसँग जोडिएको एउटा `History`:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Python मा

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` ले कोडबाट सूची ड्रप गर्छ; `owner.value` छनोट हो।

## प्रोपर्टीहरू

`ChoiceLine` ले [InputLine](input-line.md) का प्रोपर्टीहरूमा कुनै प्रोपर्टी थप्दैन: `value` पाठ हो, बटनका `choices` मध्ये एउटा वा सुरुमा जे राखिएको थियो त्यो। सूची जोडिएको `History` को `choices` हो।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| तलका बाहेक जुनसुकै कुञ्जी, Enter सहित | सूची ड्रप गर्छ; छापिने कुञ्जीले यसको खोजी पनि सुरु गर्छ, त्यसैले `ro` ले `root` मा पुर्‍याउँछ |
| Tab, Shift+Tab, Esc, Alt+अक्षर | संवाद बाकसलाई छोडिन्छ |
| Up, Down | संवाद बाकसलाई छोडिन्छ |

क्लिकले पनि सूची ड्रप गर्छ; पेस्ट अस्वीकार गरिन्छ। ड्रप गरिएको सूचीमा Enter वा डबल-क्लिकले प्रविष्टि लिन्छ, र Esc ले लाइनलाई जस्तो थियो त्यस्तै छोड्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `ChoiceLine`](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
