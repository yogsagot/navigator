<!-- source: ff1567019586 -->
# ChoiceLine

एक पंक्ति जिसमें चुना जाता है, कभी टाइप नहीं किया जाता: इसका पाठ केवल एक स्थिर सूची से आ सकता है, जिसे इसके बगल का `▐↓▌` बटन खोलता है। यह [InputLine](input-line.md) जैसी दिखती है और उसी तरह फ़ोकस लेती है, इसलिए टाइपिंग की गलती हो ही नहीं सकती। ज़्यादातर संवाद बॉक्स इसे [ChoiceField](choice-field.md) के ज़रिए उपयोग करते हैं, जो कैप्शन और बटन जोड़ता है।

!["root" वाली एक विकल्प पंक्ति, अपने सूची खोलने वाले बटन के साथ](../../en/widgets/shots/choice-line.svg)

## मार्कअप में

सूची बटन की होती है: एक `History`, जिसे `choices` दिए गए हों और जो पंक्ति से जुड़ा हो:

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

## Python में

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

`owner.drop()` कोड से सूची खोलता है; `owner.value` चुना गया विकल्प है।

## प्रॉपर्टी

`ChoiceLine` [InputLine](input-line.md) की प्रॉपर्टी में कोई प्रॉपर्टी नहीं जोड़ता: `value` पाठ है, बटन के `choices` में से एक, या वह जिससे इसे शुरू में भरा गया था। सूची जुड़े हुए `History` के `choices` है।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| नीचे दी गई कुंजियों के सिवा कोई भी कुंजी, Enter सहित | सूची खोलना; छापने योग्य कुंजी उसकी खोज भी शुरू करती है, इसलिए `ro` लिखने पर `root` पर पहुँचते हैं |
| Tab, Shift+Tab, Esc, Alt+अक्षर | संवाद बॉक्स पर छोड़ी जाती हैं |
| Up, Down | संवाद बॉक्स पर छोड़ी जाती हैं |

क्लिक भी सूची खोलता है; पेस्ट अस्वीकार किया जाता है। खुली सूची में Enter या डबल क्लिक प्रविष्टि ले लेता है, और Esc पंक्ति को वैसा ही छोड़ देता है जैसी वह थी।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `ChoiceLine`](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
