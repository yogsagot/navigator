<!-- source: e94529c5565f -->
# TreeView

खुल्ने र बन्द हुने हाँगाहरू भएको नाम दिइएका नोडहरूको रूख: DOS Navigator को `TTreeView`। यो एउटा [ListViewer](list-viewer.md) हो जसका पङ्क्तिहरू देखिइरहेका नोडहरू हुन्, त्यसैले यससँग सूचीकै फ्रेम, कर्सर, स्क्रोल पट्टी र माउस ह्वील हुन्छ; नोडहरू साधारण `TreeNode` वस्तुहरू हुन्, कहिल्यै विजेट होइनन्, र हाँगाले पहिलोपटक खोलिँदा आफ्ना चाइल्डहरू पढ्न सक्छ।

![एउटा प्रोजेक्टका डाइरेक्टरीहरूको रूख, "widgets" खुला र कर्सर "dialog" मा](../../en/widgets/shots/tree-view.svg)

## मार्कअपमा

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

रूख आफैं Python बाट दिइन्छ: मार्कअपमा `root` को अर्थ डकुमेन्टको रुट हो, त्यसैले कुनै लाइनले यो प्रोपर्टीको नाम लिन सक्दैन। यसलाई हातले लेखिएको आधा भागमा, `super().__init__()` पछि, वा संवाद बाकस खोल्नेबाट (`dialog.tree.root = TreeNode(...)`) दिनुहोस्। नोडमा Enter ले `ChosenEvent` emit गर्छ, जुन Python आधा भागमा `on_tree_chosen` को रूपमा पुग्छ:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python मा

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

`select(node)` ले नोडमाथिका हरेक हाँगा खोल्छ र कर्सर त्यसमा राख्छ; `selected_node` कर्सरमुनिको नोड हो। हाँगा बन्द हुँदा `[+]` र खुला हुँदा `[-]` देखाउँछ।

### सोधिँदा चाइल्डहरू पढ्नु

आफ्ना चाइल्डहरूको सट्टा `loader` दिइएको नोडले आफ्नो हाँगा पहिलोपटक खोलिँदा तिनलाई पढ्छ; यसरी `/` मा रुट भएको डाइरेक्टरी रूखले पूरै डिस्क पढ्नबाट जोगिन्छ। `probe` ले सबै नपढी `[+]` का लागि "कुनै छ?" भन्ने प्रश्नको उत्तर दिन्छ; यो नभए, loader भएको नोडले खोलिएर खाली नभेटिएसम्म `[+]` देखाउँछ।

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

पढाइ पर्खिनुपर्न सक्ने रूख (सर्भर, मरेको माउन्ट) का लागि, भ्यूमा `load_in_background` र `probe_in_background` सेट गर्नुहोस्: पढाइहरू थ्रेडमा जान्छन्, र ती नआइपुगेसम्म हाँगा खुला र खाली देखिन्छ। भ्यूलाई थाहा नदिई पछाडिका नोडहरू बदलेपछि (`node.forget()`, `node.set_children(...)`), `tree.refresh()` कल गर्नुहोस्।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `root` | `None` | सबैभन्दा माथिको `TreeNode`। अर्को असाइन गर्दा त्यसलाई माथिदेखि देखाउँछ। |
| `collapsible` | `True` | हाँगाहरू खुल्ने र बन्द हुने (`[+]`, `[-]`) कि नहुने; अफ हुँदा पूरै रूख सधैं देखाइन्छ। |
| `type_to_search` | `True` | टाइप गर्दा द्रुत खोजी सुरु हुने कि नहुने; अफ हुँदा Ctrl+S ले मात्र गर्छ। |
| `load_in_background` | `False` | खोलिएको नोडका चाइल्डहरू थ्रेडमा पढिने कि नपढिने। |
| `probe_in_background` | `False` | नखोलिएको नोडको probe थ्रेडमा चल्ने कि नचल्ने। |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md) को जस्तै। |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` ले प्रोग्रामले यसमा झुन्ड्याउने जुनसुकै कुरा `data` मा राख्छ; `names()` रुटदेखि यससम्मको नामहरूको पाथ हो।

## इभेन्ट र कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | सूचीमा जस्तै सार्छ |
| Right | हाँगा खोल्छ र यसको पहिलो चाइल्डमा जान्छ |
| Left | प्यारेन्ट नोडमा जान्छ |
| Backspace | प्यारेन्टको हाँगा बन्द गर्छ, कर्सर त्यसमा |
| Space, `+`, `-` | कर्सरमुनिको हाँगा खोल्छ वा बन्द गर्छ |
| `*` | पहिले नै पढिएका हरेक हाँगा खोल्छ |
| Enter, डबल-क्लिक | `ChosenEvent(node)` emit गर्छ (`on_chosen`, वा प्यारेन्टमा `on_<id>_chosen`) |
| Ctrl+S, वा टाइप गर्नु | द्रुत खोजी: त्यसरी सुरु हुने अर्को नाम; `/` मिलेको हाँगाभित्र जान्छ, Esc ले यसलाई सक्छ |

पङ्क्तिको `[+]` मा क्लिक गर्दा त्यो खुल्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `TreeView`](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
