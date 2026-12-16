<!-- source: 1cf80c3f3072 -->
# Dialog

बटनहरूको पङ्क्ति र एउटा उत्तरसहितको फ्रेम भएको, बीचमा राखिएको, मोडल बाकस: Turbo Vision को `TDialog`। यस प्रदर्शनीका अरू सबै कन्ट्रोलहरू प्रायः यस्तै एउटाभित्र बस्छन्। संवाद बाकस भनेको बटनहरूसहितको [Modal](modal.md) हो।

![फाइल मेटाउने हो कि भनेर सोध्ने, Yes र No भएको संवाद बाकस](../../en/widgets/shots/dialog.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Python मा

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## चलाउनु र उत्तर पढ्नु

`execute(app)` ले संवाद बाकस देखाउँछ र बन्द भएपछि उत्तर दिन्छ। ह्यान्डलरले यसलाई कहिल्यै await गर्दैन: यसले त्यसो गर्ने एउटा टास्क सुरु गर्छ, नत्र फ्रेम लुप डेडलक हुन्छ।

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

यसले के उत्तर दिन्छ भन्ने बटन पङ्क्तिमा भर पर्छ; OK ले `accept()` ले फर्काएको जे पनि उत्तर दिन्छ:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `title` | `""` | माथिल्लो किनारको क्याप्सन। |
| `buttons` | `"ok-cancel"` | पङ्क्ति: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` वा `none`। |
| `prompt` | `""` | बटनहरूमाथि पाठको एउटा लाइन। |
| `modal_width`, `modal_height` | `50`, `10` | यसले माग्ने आकार; यो बीचमा राखिन्छ। |
| `first_focus` | `None` | किबोर्ड सबैभन्दा पहिले जाने कन्ट्रोल। |
| `help_topic` | `""` | किबोर्ड यहाँभित्र हुँदा F1 ले देखाउने कुरा। |
| `closable` | `True` | `[■]` कुना पेन्ट गरिन्छ र त्यसले यसलाई बन्द गर्छ कि गर्दैन। |
| `close_on_outside_click` | `False` | बाहिर गरिएको क्लिकले Esc ले जस्तै यसलाई रद्द गर्छ कि गर्दैन। |
| `buttons_row` | आफ्नै | संवाद बाकसका आफ्नै बटनहरू, ट्याब क्रममा अन्तिम; आफ्नै बटनहरू `buttons: "none"` सँग सूचीबद्ध गर्नुहोस्। |

| उत्तर | पङ्क्ति |
|---|---|
| `accept()` / `None` | OK / Cancel वा Esc |
| `True` / `False` / `None` | Yes / No / Cancel वा Esc |

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Tab, Shift+Tab | अर्को वा अघिल्लो कन्ट्रोल; संवाद बाकसका बटनहरू अन्तिममा आउँछन् |
| Alt+अक्षर | आफ्नो क्याप्सनमा त्यो अक्षरलाई `~` ले चिन्ह लगाउने कन्ट्रोल |
| Enter | पूर्वनिर्धारित बटन (OK, Yes) |
| Esc | रद्द: संवाद बाकसले `None` उत्तर दिन्छ |

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Dialog`](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
