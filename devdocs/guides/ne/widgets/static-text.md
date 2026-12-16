<!-- source: ca0c83f4b971 -->
# StaticText

र्‍याप हुने र कहिल्यै किबोर्ड नलिने पाठको एउटा खण्ड: Turbo Vision को `TStaticText`। संवाद बाकसका आफ्नै शब्दहरू यसैमा राखिन्छन्। कुनै कन्ट्रोलको हुने र त्यसलाई फोकस गर्ने क्याप्सनचाहिँ बरु [Label](label.md) हो।

![संवाद बाकसमा स्थिर पाठ: र्‍याप गरिएको अनुच्छेद र बीचमा राखिएको लाइन](../../en/widgets/shots/static-text.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` अन्यथा नभनेसम्म एक पङ्क्ति अग्लो हुन्छ: र्‍याप हुने पाठका लागि यसलाई `height` दिनुहोस्।

## Python मा

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

यसले भन्ने कुरा `text` असाइन गरेर बदल्नुहोस्; यो फेरि पेन्ट हुन्छ।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `text` | `""` | पाठ। यसमा नयाँ लाइनहरू र एउटा `~A~` भाग हुन सक्छ, जुन सर्टकट रङमा पेन्ट हुन्छ। |
| `align` | `"left"` | `left`, `center` वा `right`, हरेक लाइनका लागि छुट्टाछुट्टै। |
| `wrap` | `False` | विजेटभन्दा लामो लाइनलाई अर्को लाइनमा भाँच्छ; अफ हुँदा लाइन काटिन्छ। |
| `links` | `False` | पाठमा भएको `http://` वा `https://` ठेगानालाई टर्मिनलले खोल्न सक्ने हाइपरलिङ्कको रूपमा लेख्छ। |

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `StaticText`](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
