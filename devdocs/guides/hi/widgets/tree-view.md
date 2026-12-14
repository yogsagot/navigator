<!-- source: e94529c5565f -->
# TreeView

नाम वाले नोड का एक ट्री, जिसकी शाखाएँ खुलती और बंद होती हैं: DOS Navigator का `TTreeView`। यह एक [ListViewer](list-viewer.md) है जिसकी पंक्तियाँ दिखाई दे रहे नोड हैं, इसलिए इसमें सूची का फ़्रेम, कर्सर, स्क्रॉल बार और व्हील है; नोड साधारण `TreeNode` ऑब्जेक्ट हैं, कभी विजेट नहीं, और कोई शाखा अपने चाइल्ड पहली बार खोले जाने पर पढ़ सकती है।

![किसी प्रोजेक्ट की डायरेक्टरियों का ट्री, "widgets" खुला हुआ और कर्सर "dialog" पर](../../en/widgets/shots/tree-view.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import TreeView

#: Pick a directory of a project.
FolderDialog(Dialog):
    modal_width: 36
    modal_height: 15
    title: "Choose folder"

    TreeView:
        id: tree
        framed: False
        x: 2
        y: 2
        height: 9
        anchors:
            right: 2
```

ट्री ख़ुद Python से दिया जाता है: मार्कअप में `root` का अर्थ डॉक्यूमेंट का रूट है, इसलिए कोई पंक्ति इस प्रॉपर्टी का नाम नहीं ले सकती। इसे हाथ से लिखे आधे भाग में, `super().__init__()` के बाद, या संवाद बॉक्स खोलने वाले की ओर से दें (`dialog.tree.root = TreeNode(...)`)। किसी नोड पर Enter `ChosenEvent` भेजता है, जो Python वाले आधे भाग तक `on_tree_chosen` के रूप में पहुँचता है:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python में

<!-- shot: 40x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import TreeNode, TreeView


def example() -> Dialog:
    dialog = Dialog(title="Choose folder", modal_width=36, modal_height=15)
    tree = TreeView(parent=dialog, x=2, y=2, width=32, height=9, framed=False)
    dialog_node = TreeNode("dialog", [TreeNode("button"), TreeNode("list_viewer"), TreeNode("tree_view")])
    tree.root = TreeNode("navml", [
        TreeNode("locales"),
        TreeNode("models"),
        TreeNode("widgets", [dialog_node, TreeNode("layout"), TreeNode("menu")]),
        TreeNode("tests"),
    ], expanded=True)
    tree.select(dialog_node)
    tree.focus()
    return dialog
```

`select(node)` किसी नोड के ऊपर की हर शाखा खोलता है और कर्सर उस पर रखता है; `selected_node` कर्सर के नीचे का नोड है। शाखा बंद रहते हुए `[+]` और खुली रहते हुए `[-]` दिखाती है।

### माँगे जाने पर चाइल्ड पढ़ना

जिस नोड को उसके चाइल्ड के बजाय `loader` दिया गया हो, वह अपनी शाखा पहली बार खोले जाने पर उन्हें पढ़ता है; इसी तरह `/` पर रूट वाला डायरेक्टरी ट्री पूरी डिस्क पढ़ने से बचता है। `probe` सबको पढ़े बिना `[+]` के लिए "क्या इसमें कुछ है?" का उत्तर देता है; उसके बिना, loader वाला नोड तब तक `[+]` दिखाता है जब तक उसे खोला न जाए और ख़ाली न पाया जाए।

```python
import os
from pathlib import Path

from navml.widgets.dialog.tree_view import TreeNode


def directories(node: TreeNode) -> list[TreeNode]:
    path = Path(node.data)
    return [
        TreeNode(entry.name, loader=directories, data=entry.path)
        for entry in sorted(os.scandir(path), key=lambda entry: entry.name)
        if entry.is_dir(follow_symlinks=False)
    ]


home = TreeNode("~", loader=directories, data=os.path.expanduser("~"), expanded=True)
```

ऐसे ट्री के लिए जिसकी रीडिंग में प्रतीक्षा हो सकती है (एक सर्वर, एक मृत माउंट), व्यू पर `load_in_background` और `probe_in_background` सेट करें: रीडिंग थ्रेड पर जाती है, और जब तक वह पूरी न हो, शाखा खुली और ख़ाली दिखती है। व्यू से छिपकर नोड बदलने के बाद (`node.forget()`, `node.set_children(...)`), `tree.refresh()` बुलाएँ।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `root` | `None` | सबसे ऊपर का `TreeNode`। दूसरा असाइन करने पर वह ऊपर से दिखाया जाता है। |
| `collapsible` | `True` | क्या शाखाएँ खुलती और बंद होती हैं (`[+]`, `[-]`); बंद हो तो पूरा ट्री हमेशा दिखता है। |
| `type_to_search` | `True` | क्या टाइप करने से त्वरित खोज शुरू होती है; बंद हो तो केवल Ctrl+S से। |
| `load_in_background` | `False` | क्या खोले गए नोड के चाइल्ड थ्रेड पर पढ़े जाते हैं। |
| `probe_in_background` | `False` | क्या न खोले गए नोड का probe थ्रेड पर चलता है। |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md) की तरह। |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` प्रोग्राम उस पर जो कुछ भी टाँगता है उसे `data` में रखता है; `names()` रूट से नीचे उस तक के नामों का पाथ है।

## इवेंट और कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | चलना, जैसे सूची में |
| Right | शाखा खोलना और उसके पहले चाइल्ड पर जाना |
| Left | पैरेंट नोड पर जाना |
| Backspace | पैरेंट की शाखा बंद करना, कर्सर उस पर |
| Space, `+`, `-` | कर्सर के नीचे की शाखा खोलना या बंद करना |
| `*` | पहले से पढ़ी गई हर शाखा खोलना |
| Enter, डबल क्लिक | `ChosenEvent(node)` भेजना (`on_chosen`, या पैरेंट पर `on_<id>_chosen`) |
| Ctrl+S, या टाइप करना | त्वरित खोज: ऐसे शुरू होने वाला अगला नाम; `/` मेल खाई शाखा में जाता है, Esc इसे समाप्त करता है |

किसी पंक्ति के `[+]` पर क्लिक करने से वह खुलती है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `TreeView`](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
