<!-- source: 9c2100ae9b4a -->
# Tooltip

विजेटको `tooltip` देखाइने बाकस: टुलटिप भएको विजेटमाथि माउस अडिँदा navkit ले पोइन्टरको छेउमा यो देखाउँछ, र अर्को इनपुटमा हटाउँछ। Shift+F11 ले किबोर्ड जहाँ छ त्यहाँको टुलटिप देखाउँछ, अडिएको पोइन्टर रिपोर्ट नगर्ने टर्मिनलका लागि र माउस नचलाउनेका लागि। पाठ तपाईं दिनुहुन्छ; बाकस एप्लिकेसनले बनाउँछ।

![दोस्रो चेक बाकसमा फोकस भएको संवाद बाकस, त्यसको टुलटिप त्यसको मुनि देखाइएको](../../en/widgets/shots/tooltip.svg)

## मार्कअपमा

`tooltip` हरेक विजेटको प्रोपर्टी हो, त्यसैले विजेट जहाँ घोषणा गरिन्छ त्यहीँ यो एक लाइन मात्र हो:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

क्लस्टरले हरेक वस्तुका लागि एउटा टुलटिप लिन्छ (`tooltips`); टुलटिप नभएको वस्तुले क्लस्टरको आफ्नै `tooltip` देखाउँछ। टुलटिप नभएको विजेटले टुलटिप भएको सबैभन्दा नजिकको पुर्खाले भन्ने कुरा देखाउँछ।

## Python मा

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

तस्बिर दोस्रो चेक बाकसमा Shift+F11 थिचिएको हो: `app.show_focus_tooltip()` ले कोडबाट त्यही गर्छ। धेरै कुरा पेन्ट गर्ने विजेटले `tooltip_at(x, y)` ओभरराइड गरेर ठाउँअनुसार उत्तर दिन्छ, र तीमध्ये किबोर्ड कहाँ छ भनेर `tooltip_anchor()` बाट भन्छ:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## टुलटिपमा कुञ्जीहरू

साधारण string जस्तो छ त्यस्तै देखाइन्छ, टिल्डहरूसमेत, त्यसैले पाथलाई कहिल्यै escape गर्नुपर्दैन। टुलटिपको `key` रङमा कुञ्जीलाई छुट्याउन, पाठ `with_keys` ले बनाउनुहोस्, जसले यसलाई `Markup` बनाउँछ:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## प्रोपर्टीहरू

| जुनसुकै विजेटमा | के हो |
|---|---|
| `tooltip` | यसमाथि माउस अडिँदा देखिने कुरा; केही नभएमा `""`। |
| `tooltip_passes` | आफ्नो टुलटिप नहुँदा यसले आफ्ना पुर्खाहरूलाई उत्तर दिन दिन्छ कि दिँदैन। सूचीको स्क्रोल पट्टीमा `False`। |
| `tooltip_at(x, y)` | यसको आफ्नै निर्देशाङ्कको एउटा बिन्दुको टुलटिप: ओभरराइड नगरिएसम्म `tooltip`। |
| `tooltip_anchor()` | Shift+F11 का लागि, यसमा किबोर्ड कहाँ छ: क्यारेट, नत्र कुना। |

| एप्लिकेसनमा | के हो |
|---|---|
| `tooltip_delay` | बाकस देखिनुअघि पोइन्टर अडिने मिलिसेकेन्ड। |
| `show_focus_tooltip()` | किबोर्डको टुलटिप अहिले नै देखाउँछ; नभएमा `False`। |

`Tooltip` विजेट आफैंसँग `text` (हरेक `\n` मा एक लाइन) र `anchor`, पोइन्टरको सेल, हुन्छ। यसले आफैंलाई anchor को एक सेल तल र दायाँ राख्छ, वा किनारा नाघ्ने ठाउँमा त्यसको बायाँ वा माथि, र स्क्रिनभन्दा चौडा लाइनहरू र्‍याप गर्छ। यसको `::key` पार्टले `Markup` मा नाम लिइएका कुञ्जीहरू रङ्गाउँछ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Tooltip`](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), आफैं जाने बाकस
- [Widget](widget.md), जहाँ `tooltip` घोषणा गरिएको छ
