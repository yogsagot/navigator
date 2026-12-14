<!-- source: ea6e78e6edaf -->
# DropDown

वह बॉक्स जिसे कोई बटन संवाद बॉक्स की किसी पंक्ति पर खोलता है: फ़्रेम वाला, छाया डालता हुआ, संवाद बॉक्स के ऊपर मोडल के रूप में रखा गया, और Esc, किसी चुनाव या उसके बाहर क्लिक से फिर हटा दिया जाता है। यह ऐसा विजेट नहीं है जिसे आप रखते हैं, बल्कि वह आधार है जिसे लाइब्रेरी की तीन ड्रॉप-डाउन सूचियाँ साझा करती हैं -- [HistoryList](history-list.md) (एक सूची), [DateButton](date-button.md) का `Calendar` (एक महीना) और [TimeButton](time-button.md) का `TimePicker` (घड़ी का डायल) -- और आपकी अपनी ड्रॉप-डाउन सूची का भी आधार।

![एक चयन फ़ील्ड, जिसकी उपयोगकर्ताओं की सूची संवाद बॉक्स के ऊपर खुली है](../../en/widgets/shots/drop-down.svg)

## मार्कअप में

ड्रॉप-डाउन सूची कभी घोषित नहीं की जाती: वह बटन घोषित किया जाता है जो उसे खोलता है। यहाँ [ChoiceField](choice-field.md) का `▐↓▌` उसके `choices` की एक `HistoryList` खोलता है:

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

## Python में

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

`dialog.owner.entry.drop()` इसे कोड से खोलता है, जैसे कोई कुंजी या पंक्ति पर क्लिक करता है।

## अपनी ड्रॉप-डाउन सूची

`DropDown` को उस व्यू के बाद मिलाएँ (mix in) जो वह है, उसे `pin_rect` से स्क्रीन निर्देशांकों में रखें और ऐप्लिकेशन के `overlay` को सौंप दें। `close()` उसे हटा देता है:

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

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `close_on_outside_click` | `True` | क्या बाहर क्लिक करने से यह बंद होता है, जैसे Esc से। |
| `shadow` | `True` | विंडो जैसी छाया डालता है (एक क्लास ऐट्रिब्यूट)। |

यह शुरू से ही मोडल है: बंद होने तक कीबोर्ड इसी में रहता है।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Esc | कुछ चुने बिना इसे बंद करें |
| Enter, डबल क्लिक | चुनें (व्यू का अपना `choose()`) |

व्यू की अपनी कुंजियाँ पहले आती हैं: `HistoryList` तीर कुंजियों से चलती है और टाइप करते ही खोजती है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `DropDown`](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
