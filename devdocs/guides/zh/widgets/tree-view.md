<!-- source: e94529c5565f -->
# TreeView

一棵由带名字的节点组成的树，分支可以展开和折叠：DOS Navigator 的 `TTreeView`。它是一个 [ListViewer](list-viewer.md)，其各行就是当前显示的节点，所以它具有列表的边框、光标、滚动条和滚轮；节点是普通的 `TreeNode` 对象，绝不是控件，而且分支可以在第一次展开时才读取它的子节点。

![一个项目目录的树，"widgets" 已展开，光标在 "dialog" 上](../../en/widgets/shots/tree-view.svg)

## 在标记中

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

树本身从 Python 传入：在标记中 `root` 指的是文档的根，所以一行标记无法指名这个属性。在手写的一半中、`super().__init__()` 之后给出它，或者由打开对话框的一方给出（`dialog.tree.root = TreeNode(...)`）。在节点上按 Enter 会发出 `ChosenEvent`，它以 `on_tree_chosen` 的形式到达 Python 那一半：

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

`select(node)` 展开节点之上的每个分支并把光标放到它上面；`selected_node` 是光标下的节点。分支折叠时显示 `[+]`，展开时显示 `[-]`。

### 按需读取子节点

给定了 `loader` 而不是子节点的节点，会在其分支第一次展开时读取子节点，以 `/` 为根的目录树就是这样避免读取整个磁盘的。`probe` 回答“有没有子节点？”，以便显示 `[+]`，而不必把它们全部读出；没有 probe 时，带 loader 的节点会一直显示 `[+]`，直到被展开并发现为空。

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

对于读取可能需要等待的树（服务器、失效的挂载点），在视图上设置 `load_in_background` 和 `probe_in_background`：读取交给线程，分支在结果到来之前显示为已展开且为空。在视图背后改变了节点之后（`node.forget()`、`node.set_children(...)`），调用 `tree.refresh()`。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `root` | `None` | 最顶层的 `TreeNode`。赋给另一个节点时从顶部开始显示它。 |
| `collapsible` | `True` | 分支是否可以展开和折叠（`[+]`、`[-]`）；关闭时，总是显示整棵树。 |
| `type_to_search` | `True` | 键入是否开始快速搜索；关闭时，只有 Ctrl+S 可以。 |
| `load_in_background` | `False` | 展开的节点的子节点是否在线程上读取。 |
| `probe_in_background` | `False` | 未展开节点的 probe 是否在线程上运行。 |
| `framed`, `cursor`, `page_keys`, `error` | | 同 [ListViewer](list-viewer.md) 的。 |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` 在 `data` 中保存程序挂在它上面的任何东西；`names()` 是从根到它的名字路径。

## 事件和按键

| 按键 | 作用 |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | 移动，与列表中相同 |
| Right | 展开分支并转到其第一个子节点 |
| Left | 转到父节点 |
| Backspace | 折叠父节点的分支，光标移到父节点上 |
| Space, `+`, `-` | 展开或折叠光标下的分支 |
| `*` | 展开所有已读取的分支 |
| Enter, 双击 | 发出 `ChosenEvent(node)`（`on_chosen`，或父控件上的 `on_<id>_chosen`） |
| Ctrl+S，或直接键入 | 快速搜索：下一个以所键入内容开头的名字；`/` 进入匹配到的分支，Esc 结束搜索 |

单击某行的 `[+]` 会展开它。

## 另请参阅

- [库参考中的 `TreeView`](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md)、[FileList](file-list.md)
- [对话框和控件](../09-dialogs-and-controls.md)
