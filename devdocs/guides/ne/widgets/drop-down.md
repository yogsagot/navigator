<!-- source: ea6e78e6edaf -->
# DropDown

बटनले संवाद बाकसको लाइनमाथि ड्रप गर्ने बाकस: फ्रेम भएको, छाया पार्ने, मोडलका रूपमा संवाद बाकसमाथि राखिने, र Esc, छनोट वा यसभन्दा बाहिरको क्लिकले फेरि हटाइने। यो तपाईंले राख्ने विजेट होइन, बरु लाइब्रेरीका तीन ड्रप-डाउनहरूले साझा गर्ने आधार हो -- [HistoryList](history-list.md) (एउटा सूची), [DateButton](date-button.md) को `Calendar` (एउटा महिना) र [TimeButton](time-button.md) को `TimePicker` (घडीको मुहार) -- र तपाईंको आफ्नै ड्रप-डाउनको पनि आधार।

![संवाद बाकसमाथि प्रयोगकर्ताहरूको सूची ड्रप गरिएको छनोट फिल्ड](../../en/widgets/shots/drop-down.svg)

## मार्कअपमा

ड्रप-डाउन कहिल्यै घोषणा गरिँदैन: यसलाई ड्रप गर्ने बटन घोषणा गरिन्छ। यहाँ [ChoiceField](choice-field.md) को `▐↓▌` ले यसका `choices` को `HistoryList` ड्रप गर्छ:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Python मा

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` ले यसलाई कोडबाट ड्रप गर्छ, जसरी लाइनमा कुञ्जी वा क्लिकले गर्छ।

## आफ्नै ड्रप-डाउन

`DropDown` लाई यो जुन भ्यु हो त्यसपछि मिक्स इन गर्नुहोस्, `pin_rect` ले स्क्रिन निर्देशाङ्कमा राख्नुहोस् र एप्लिकेसनको `overlay` लाई दिनुहोस्। `close()` ले यसलाई हटाउँछ:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `close_on_outside_click` | `True` | बाहिरको क्लिकले यसलाई Esc ले जस्तै बन्द गर्छ कि गर्दैन। |
| `shadow` | `True` | विन्डोको छाया पार्छ (क्लास एट्रिब्युट)। |

यो सुरुदेखि नै मोडल हुन्छ: बन्द नभएसम्म किबोर्ड यसैमा रहन्छ।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Esc | केही नछानी बन्द गर्छ |
| Enter, डबल-क्लिक | छान्छ (भ्युको आफ्नै `choose()`) |

भ्युका आफ्नै कुञ्जीहरू पहिले आउँछन्: `HistoryList` तीर कुञ्जीहरूले सर्छ र तपाईंले टाइप गर्दै जाँदा खोज्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `DropDown`](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
