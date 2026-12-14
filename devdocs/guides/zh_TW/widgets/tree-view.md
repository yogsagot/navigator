<!-- source: e94529c5565f -->
# TreeView

一棵由具名節點組成、分支可以展開和收合的樹：DOS Navigator 的 `TTreeView`。它是一個 [ListViewer](list-viewer.md)，其中的列就是目前顯示的節點，因此具有清單的框線、游標、捲軸和滾輪；節點是一般的 `TreeNode` 物件，絕不是控制項，而分支可以在第一次展開時才讀取它的子項。

![一個專案目錄的樹狀結構，「widgets」已展開，游標在「dialog」上](../../en/widgets/shots/tree-view.svg)

## 在標記中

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

樹本身是從 Python 傳入的：在標記中 `root` 指的是文件的根，所以一行標記無法指名這個屬性。請在手寫的那一半、`super().__init__()` 之後給定它，或由開啟對話方塊的一方給定（`dialog.tree.root = TreeNode(...)`）。在節點上按 Enter 會發出 `ChosenEvent`，它以 `on_tree_chosen` 到達 Python 那一半：

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## 在 Python 中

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

`select(node)` 會展開節點上方的每個分支，並把游標放在該節點上；`selected_node` 是游標下的節點。分支收合時顯示 `[+]`，展開時顯示 `[-]`。

### 需要時才讀取子項

給了 `loader` 而不是子項的節點，會在它的分支第一次展開時才讀取子項，以 `/` 為根的目錄樹就是這樣避免讀取整個磁碟。`probe` 可以在不全部讀取的情況下回答「有沒有子項？」，以決定是否顯示 `[+]`；沒有 probe 時，帶有 loader 的節點會一直顯示 `[+]`，直到被展開並發現是空的為止。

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

對於讀取可能需要等待的樹（伺服器、失效的掛載點），請在檢視上設定 `load_in_background` 和 `probe_in_background`：讀取會交給執行緒，分支在結果到達之前顯示為已展開且是空的。在檢視不知情的情況下變更了背後的節點（`node.forget()`、`node.set_children(...)`）之後，請呼叫 `tree.refresh()`。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `root` | `None` | 最上層的 `TreeNode`。指派另一個節點會從頂端開始顯示它。 |
| `collapsible` | `True` | 分支是否可以展開和收合（`[+]`、`[-]`）；關閉時，一律顯示整棵樹。 |
| `type_to_search` | `True` | 輸入文字是否會開始快速搜尋；關閉時，只有 Ctrl+S 會。 |
| `load_in_background` | `False` | 展開節點的子項是否在執行緒上讀取。 |
| `probe_in_background` | `False` | 未展開節點的 probe 是否在執行緒上執行。 |
| `framed`, `cursor`, `page_keys`, `error` | | 與 [ListViewer](list-viewer.md) 的相同。 |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` 把程式掛在它上面的任何東西保存在 `data` 中；`names()` 是從根一路到它的名稱路徑。

## 事件與按鍵

| 按鍵 | 作用 |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | 移動，與清單中相同 |
| Right | 展開分支並移到它的第一個子項 |
| Left | 移到父節點 |
| Backspace | 收合父節點的分支，游標移到父節點上 |
| Space, `+`, `-` | 展開或收合游標下的分支 |
| `*` | 展開所有已讀取的分支 |
| Enter、按兩下 | 發出 `ChosenEvent(node)`（`on_chosen`，或父項上的 `on_<id>_chosen`） |
| Ctrl+S，或直接輸入 | 快速搜尋：移到下一個以此開頭的名稱；`/` 進入符合的分支，Esc 結束搜尋 |

點按某列的 `[+]` 會展開它。

## 另請參閱

- [程式庫參考中的 `TreeView`](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md)、[FileList](file-list.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
