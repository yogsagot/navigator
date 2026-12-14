<!-- source: e94529c5565f -->
# TreeView

নাম দেওয়া নোডের একটি ট্রি, যার শাখাগুলো খোলে ও বন্ধ হয়: DOS Navigator-এর `TTreeView`। এটি একটি [ListViewer](list-viewer.md), যার সারিগুলো হলো দৃশ্যমান নোডগুলো, তাই এতে তালিকার ফ্রেম, কার্সর, স্ক্রল বার ও চাকা আছে; নোডগুলো সাধারণ `TreeNode` অবজেক্ট, কখনো উইজেট নয়, এবং একটি শাখা প্রথমবার খোলার সময় তার চাইল্ডগুলো পড়তে পারে।

![একটি প্রকল্পের ডিরেক্টরিগুলোর ট্রি, "widgets" খোলা এবং কার্সর "dialog"-এর ওপর](../../en/widgets/shots/tree-view.svg)

## মার্কআপে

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

ট্রিটি নিজে Python থেকে দেওয়া হয়: মার্কআপে `root` মানে ডকুমেন্টের রুট, তাই কোনো লাইন এই প্রপার্টির নাম নিতে পারে না। এটি হাতে লেখা অংশে দিন, `super().__init__()`-এর পরে, অথবা যে ডায়ালগটি খোলে তার কাছ থেকে (`dialog.tree.root = TreeNode(...)`)। একটি নোডে Enter চাপলে `ChosenEvent` পাঠানো (emit) হয়, যা Python অংশে পৌঁছায় `on_tree_chosen` হিসেবে:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python-এ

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

`select(node)` একটি নোডের ওপরের প্রতিটি শাখা খোলে এবং কার্সর তার ওপর রাখে; `selected_node` হলো কার্সরের নিচের নোড। একটি শাখা বন্ধ থাকলে `[+]` এবং খোলা থাকলে `[-]` দেখায়।

### চাওয়া হলে চাইল্ডগুলো পড়া

যে নোডকে তার চাইল্ডদের বদলে একটি `loader` দেওয়া হয়, সেটি তার শাখা প্রথমবার খোলার সময় সেগুলো পড়ে; এভাবেই `/`-তে রুট করা একটি ডিরেক্টরি ট্রি পুরো ডিস্ক পড়া এড়ায়। একটি `probe` সবগুলো না পড়েই `[+]`-এর জন্য "কোনো চাইল্ড আছে কি?" প্রশ্নের উত্তর দেয়; probe না থাকলে loader-যুক্ত একটি নোড খোলা ও ফাঁকা পাওয়া পর্যন্ত `[+]` দেখায়।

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

যে ট্রির পড়ায় অপেক্ষা করতে হতে পারে (একটি সার্ভার, একটি মৃত মাউন্ট), তার জন্য ভিউতে `load_in_background` ও `probe_in_background` চালু করুন: পড়াগুলো একটি থ্রেডে যায়, এবং সেগুলো না আসা পর্যন্ত একটি শাখা খোলা ও ফাঁকা দেখায়। ভিউর অগোচরে নোডগুলো বদলানোর পর (`node.forget()`, `node.set_children(...)`), `tree.refresh()` ডাকুন।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `root` | `None` | সবার ওপরের `TreeNode`। আরেকটি বসালে সেটি ওপর থেকে দেখানো হয়। |
| `collapsible` | `True` | শাখাগুলো খোলে ও বন্ধ হয় কি না (`[+]`, `[-]`); বন্ধ থাকলে পুরো ট্রি সবসময় দেখানো হয়। |
| `type_to_search` | `True` | টাইপ করলে দ্রুত খোঁজ শুরু হয় কি না; বন্ধ থাকলে কেবল Ctrl+S তা করে। |
| `load_in_background` | `False` | খোলা নোডের চাইল্ডগুলো একটি থ্রেডে পড়া হয় কি না। |
| `probe_in_background` | `False` | না-খোলা নোডের probe একটি থ্রেডে চলে কি না। |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md)-এর মতো। |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` প্রোগ্রাম এতে যা ঝুলিয়ে রাখে তা `data`-তে রাখে; `names()` হলো রুট থেকে নিচে এটি পর্যন্ত নামগুলোর পথ।

## ইভেন্ট ও কী

| কী | কাজ |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | চলাচল, তালিকার মতো |
| Right | শাখাটি খোলা এবং তার প্রথম চাইল্ডে যাওয়া |
| Left | প্যারেন্ট নোডে যাওয়া |
| Backspace | প্যারেন্টের শাখা বন্ধ করা, কার্সর তার ওপর |
| Space, `+`, `-` | কার্সরের নিচের শাখা খোলা বা বন্ধ করা |
| `*` | ইতিমধ্যে পড়া প্রতিটি শাখা খোলা |
| Enter, ডাবল-ক্লিক | `ChosenEvent(node)` পাঠানো (`on_chosen`, অথবা প্যারেন্টে `on_<id>_chosen`) |
| Ctrl+S, বা টাইপ করা | দ্রুত খোঁজ: এভাবে শুরু হওয়া পরের নাম; `/` মিলে যাওয়া শাখার ভেতরে যায়, Esc খোঁজ শেষ করে |

একটি সারির `[+]`-এ ক্লিক করলে সেটি খোলে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `TreeView`](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
