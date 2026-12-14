<!-- source: 36b89890519f -->
# MaskedField

एक कैप्शन और एक [MaskedLine](masked-line.md) अगल-बगल: तय स्थानों पर अंक, और कुछ नहीं। [Field](field.md) का आकार, हिस्ट्री बटन के बिना।

![संवाद बॉक्स में एक समय रखे हुए मास्क वाला फ़ील्ड](../../en/widgets/shots/masked-field.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Python में

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` दोनों दिशाओं में भीतर की पंक्ति (`field.entry.value`) तक पहुँचता है।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `value` | `""` | पंक्ति में पाठ (`entry.value` का उपनाम)। |
| `label_text` | `""` | कैप्शन, एक `~A~` खंड के साथ। |
| `label_width` | `12` | पंक्ति शुरू होने से पहले कैप्शन जितने कॉलम लेता है। |
| `mask` | `""` | आकार: `9` एक अंक का स्थान, बाकी कुछ भी शाब्दिक वर्ण। |
| `base` | `10` | एक स्थान कौन-से अंक लेता है, `0` से `base - 1` तक। |
| `page_keys` | `True` | क्या PgUp और PgDn पंक्ति के मान को दस से बदलते हैं, या बाहर की ओर आगे भेज दिए जाते हैं। |
| `key` | `""` | फ़ील्ड नाम से क्या संपादित करता है, उस पृष्ठ के लिए जो अपने फ़ील्ड भरता और इकट्ठा करता है। |

इसके भागों की id हैं: `caption` (`Label`) और `entry` (`MaskedLine`)।

## कुंजियाँ

Alt+अक्षर कीबोर्ड को पंक्ति में ले जाता है; बाकी हर कुंजी [MaskedLine](masked-line.md) की है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `MaskedField`](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
