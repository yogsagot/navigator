<!-- source: c47ab470ac06 -->
# DockLayout

किनारहरूमा डक गरिएका चाइल्डहरू, र बीचमा बाँकी रहेको ठाउँ भरिएको। हरेक चाइल्डले आफ्नो `dock` स्टाइल सङ्केतले कहाँ र आफ्नो `basis` ले कति मोटो भन्छ। यसले आफैँ केही पेन्ट गर्दैन; यहाँ यसले एउटा संवाद बाकसमा दुई सूची र पाठका दुई लाइन राख्छ।

![माथि डक गरिएको एउटा लाइन, तल एउटा, बायाँ एउटा सूची र बाँकी ठाउँ भर्ने एउटा सूची भएको संवाद बाकस](../../en/widgets/shots/dock-layout.svg)

## मार्कअपमा

सङ्केतहरू चाइल्डको `style:` ब्लकमा जान्छन्। किनारका चाइल्डहरूले आउने क्रममा बाँकी ठाउँबाट आफ्नो पट्टी काट्छन्, त्यसैले पहिलो `top` सबैभन्दा माथि हुन्छ र त्यसपछिको `left` त्यसको मुनिबाट सुरु हुन्छ।

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Python मा

यिनै सङ्केतहरू `merge_style` ले दिइन्छन्, म्यापिङ वा घोषणा स्ट्रिङको रूपमा:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## सङ्केतहरू, हरेक चाइल्डबाट पढिने

| सङ्केत | पूर्वनिर्धारित | के हो |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` वा `none`। |
| `basis` | `0` | किनारतर्फ चाइल्डको मोटाइ: `top` र `bottom` का लागि पङ्क्तिहरू, `left` र `right` का लागि स्तम्भहरू। |

- हरेक `fill` चाइल्डले बाँकी रहेको **उही** आयत पाउँछ, त्यसैले धेरै भए ती तहहरू हुन्छन्, पछिल्लो अघिल्लोमाथि पेन्ट हुन्छ; चाइल्डहरूबीच जहाँ आए पनि ती सबै किनारपछि राखिन्छन्।
- `none` ले चाइल्डको ज्यामिति छुँदैन: बाँकीमाथि तैरिने कुनै कुराका लागि।
- लुकाइएको चाइल्डले पट्टी पाउँदैन, र अरूले त्यसको ठाउँ लिन्छन्।

लेआउटको आफ्नै कुनै प्रोपर्टी छैन।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `DockLayout`](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md#लेआउटहरू)
