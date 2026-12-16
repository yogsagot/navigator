<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

अङ्कहरूका निश्चित ठाउँ भएको लाइन: मिति, समय, फाइल मोड। छुट्याउने चिन्हहरू लाइनकै भाग हुन् र तिनमाथि टाइप गर्न सकिँदैन; अङ्क मात्र भित्र जान्छ, अङ्कका लागि भएको ठाउँमा। भित्रबाट यो [InputLine](input-line.md) हो, त्यसैले InputLine बस्ने ठाउँमै बस्छ।

![संवाद बाकसमा दुईवटा मास्क गरिएका लाइन: एउटा मिति र एउटा अक्टल फाइल मोड](../../en/widgets/shots/masked-line.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` आकार हो: `9` अङ्कका लागि ठाउँ हो, `A` चाहिँ 12-घण्टे समयको `am`/`pm` को `a` वा `p` का लागि ठाउँ, र अरू जुनसुकै चिन्ह आफैंको रूपमा पेन्ट हुन्छ र नाघिन्छ। `mask_for("%d-%m-%Y")` (उही मोड्युलमा) ले `strftime` ढाँचाबाट मास्क निकाल्छ।

## Python मा

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` पूरा पाठ हो, छुट्याउने चिन्हहरूसहित। खाली लाइन कुनै अङ्क नपसेसम्म खाली रहन्छ; त्यसपछि खाली ठाउँ स्पेस हुन्छ, त्यसैले `value` लाई मितिको रूपमा पढ्नुअघि जाँच्नुहोस्।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `mask` | `""` | आकार: `9` अङ्कको ठाउँ, `A` एउटा `am`/`pm` ठाउँ, अरू जुनसुकै अक्षरशः। |
| `base` | `10` | ठाउँले कुन अङ्कहरू लिन्छ, `0` देखि `base - 1` सम्म; फाइल मोडका लागि आठ। |
| `page_keys` | `True` | PgUp र PgDn ले ठाउँलाई दसले बढाउने/घटाउने कि नगर्ने; अफ हुँदा ती बाहिरतिर पठाइन्छन्। |
| `value` | `""` | पाठ, [InputLine](input-line.md) को जस्तै। |

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| अङ्क | क्यारेटमुनिको ठाउँमाथि लेख्छ; क्यारेट अर्कोमा जान्छ |
| `a`, `p` | `am`/`pm` ठाउँ सेट गर्छ, क्यारेट जहाँ भए पनि |
| Left, Right, Home, End | ठाउँहरूबीच सार्छ |
| Up, Down | क्यारेटमुनिको सङ्ख्यालाई ठाउँको मानले बढाउँछ/घटाउँछ, हातलगी लैजाँदै र घुमाउँदै |
| PgUp, PgDn | त्यसको दस गुणाले बढाउँछ/घटाउँछ |
| Delete, Backspace | क्यारेटमुनिको ठाउँ खाली गर्छ; त्यसपछि Backspace पछाडि सर्छ |
| Alt+Down | [DateField](date-field.md) वा [TimeField](time-field.md) मा, यसको बटनको पिकर ड्रप गर्छ |

संवाद बाकसका आफ्नै कुञ्जीबाहेक अरू हरेक कुञ्जी अस्वीकार गरिन्छ, अक्षर र पेस्ट पनि।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `MaskedLine`](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
