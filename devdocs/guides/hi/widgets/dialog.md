<!-- source: 1cf80c3f3072 -->
# Dialog

फ़्रेम वाला, बीच में रखा गया, मोडल बॉक्स, जिसमें बटनों की एक पंक्ति और एक उत्तर होता है: Turbo Vision का `TDialog`। इस शोरूम का हर दूसरा कंट्रोल आमतौर पर किसी संवाद बॉक्स में ही रहता है। संवाद बॉक्स बटनों वाला एक [Modal](modal.md) है।

![एक संवाद बॉक्स जो पूछता है कि फ़ाइल मिटाई जाए या नहीं, Yes और No के साथ](../../en/widgets/shots/dialog.svg)

## मार्कअप में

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

## Python में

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

## इसे चलाना और उत्तर पढ़ना

`execute(app)` संवाद बॉक्स दिखाता है और उसके बंद होने पर उत्तर देता है। हैंडलर कभी इसका await नहीं करता: वह एक टास्क शुरू करता है जो await करता है, वरना फ़्रेम लूप डेडलॉक हो जाता है।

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

उत्तर बटनों की पंक्ति पर निर्भर करता है; OK वही उत्तर देता है जो `accept()` लौटाता है:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `title` | `""` | ऊपरी किनारे पर कैप्शन। |
| `buttons` | `"ok-cancel"` | पंक्ति: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` या `none`। |
| `prompt` | `""` | बटनों के ऊपर पाठ की एक पंक्ति। |
| `modal_width`, `modal_height` | `50`, `10` | वह आकार जो यह माँगता है; इसे बीच में रखा जाता है। |
| `first_focus` | `None` | वह कंट्रोल जिस पर कीबोर्ड सबसे पहले जाता है। |
| `help_topic` | `""` | जब तक कीबोर्ड इसके भीतर है, F1 क्या दिखाता है। |
| `closable` | `True` | क्या `[■]` कोना पेंट होता है और इसे बंद करता है। |
| `close_on_outside_click` | `False` | क्या बाहर क्लिक करने से यह रद्द होता है, जैसे Esc से। |
| `buttons_row` | इसके अपने | संवाद बॉक्स के अपने बटन, टैब क्रम में अंत में; `buttons: "none"` के साथ अपने बटन सूचीबद्ध करें। |

| उत्तर | पंक्ति |
|---|---|
| `accept()` / `None` | OK / Cancel या Esc |
| `True` / `False` / `None` | Yes / No / Cancel या Esc |

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Tab, Shift+Tab | अगला या पिछला कंट्रोल; संवाद बॉक्स के बटन अंत में आते हैं |
| Alt+अक्षर | वह कंट्रोल जिसका कैप्शन उस अक्षर को `~` से चिह्नित करता है |
| Enter | डिफ़ॉल्ट बटन (OK, Yes) |
| Esc | रद्द करना: संवाद बॉक्स `None` उत्तर देता है |

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Dialog`](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
