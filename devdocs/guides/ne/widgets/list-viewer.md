<!-- source: 5b7e60cc24ee -->
# ListViewer

कर्सर भएको, आफ्नै फ्रेमभित्र स्क्रोल हुने सूची: Turbo Vision को `TListViewer`। यसले आफ्ना पङ्क्तिहरू आफैँ पेन्ट गर्छ, त्यसैले पङ्क्ति जुनसुकै मान हुन सक्छ, विजेट कहिल्यै होइन; सूची यसका पङ्क्तिहरूभन्दा लामो भएपछि दायाँ फ्रेममा स्क्रोल पट्टी देखा पर्छ। [TreeView](tree-view.md), [FileList](file-list.md) र [HistoryList](history-list.md) यही प्रकारका सूचीहरू हुन्।

![संवाद बाकसमा रङ योजनाहरूको सूची, कर्सर "nord" मा](../../en/widgets/shots/list-viewer.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

संवाद बाकसमा सूची आफ्नै फ्रेमबिना राखिन्छ (`framed: False`), जसरी DOS Navigator मा थियो: संवाद बाकसको फ्रेम नै पर्याप्त हुन्छ, र स्क्रोल पट्टीले अन्तिम स्तम्भ लिन्छ। `items` र `cursor` लाई सुरुको मान दिइन्छ, कहिल्यै बाइन्ड गरिँदैन: सूचीले कर्सर आफैँ सार्छ, र सूची परिवर्तन भएको गनिन त्यसलाई ठाउँमै बदल्ने होइन, सट्टामा अर्को राख्नुपर्छ (`schemes.items = [*schemes.items, "ember"]`)।

## Python मा

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` कर्सरमुनिको वस्तु हो (`schemes.selected == "nord"`), वा खाली सूचीमा `None`।

पङ्क्तिले के भन्छ, फ्रेमका क्याप्सनहरू र Enter को अर्थ ओभरराइड गर्ने मेथडहरू हुन्:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `items` | `[]` | सूचीबद्ध गरिने कुरा। सुरुको मान दिइन्छ, कहिल्यै बाइन्ड गरिँदैन; बदल्न अर्को राख्नुहोस्। |
| `cursor` | `0` | कर्सर रहेको पङ्क्ति। सुरुको मान दिइन्छ, कहिल्यै बाइन्ड गरिँदैन। |
| `scroll` | `0` | देखाइएको पहिलो पङ्क्ति; यसले कर्सरलाई आफैँ पछ्याउँछ। |
| `header` | `0` | स्तम्भ शीर्षकहरूका लागि माथिल्लो फ्रेममुनि राखिने लाइनहरू। |
| `framed` | `True` | सूचीले आफ्नै फ्रेम कोर्छ कि कोर्दैन; बन्द हुँदा स्क्रोल पट्टीले अन्तिम स्तम्भ लिन्छ। |
| `tooltips` | `[]` | हरेक वस्तुका लागि एउटा टुलटिप, वस्तुहरूकै क्रममा। |
| `page_keys` | `True` | PgUp र PgDn ले सूचीलाई पृष्ठ-पृष्ठ सार्छन् कि सार्दैनन्; बन्द हुँदा तिनीहरू बाहिरतिर (ट्याब भ्युमा) जान्छन्। |
| `error` | `None` | पङ्क्तिहरूको सट्टा देखाइने सन्देश। |

कर्सर पङ्क्ति सूचीमा किबोर्ड हुँदा मात्र देखिन्छ।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Up, Down | अघिल्लो वा अर्को पङ्क्ति |
| PgUp, PgDn | एक पृष्ठ माथि वा तल |
| Home, End | पहिलो वा अन्तिम पङ्क्ति |
| Enter | `choose()`: सबक्लासले नभनेसम्म केही पनि होइन |

क्लिकले कर्सर सार्छ र थिचिराखिएको बटनले यसलाई तान्छ, किनारभन्दा पर स्क्रोल गर्दै; डबल-क्लिक `choose()` हो; व्हिलले तीन पङ्क्ति स्क्रोल गर्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `ListViewer`](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
