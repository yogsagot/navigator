<!-- source: e94529c5565f -->
# TreeView

名前の付いたノードのツリーで、枝を開いたり閉じたりできます。DOS Navigator の `TTreeView` にあたります。表示中のノードを行とする [ListViewer](list-viewer.md) なので、リストの枠、カーソル、スクロールバー、ホイールを持ちます。ノードはウィジェットではなく普通の `TreeNode` オブジェクトで、枝は初めて開かれたときに子を読み込むことができます。

![プロジェクトのディレクトリのツリー。「widgets」が開かれ、カーソルは「dialog」の上](../../en/widgets/shots/tree-view.svg)

## マークアップで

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

ツリー自体は Python から渡します。マークアップでは `root` はドキュメントのルートを意味するので、1 行でこのプロパティを指定することはできません。手書きの半分で `super().__init__()` の後に与えるか、ダイアログを開く側から与えます (`dialog.tree.root = TreeNode(...)`)。ノード上で Enter を押すと `ChosenEvent` が送出され、Python の半分には `on_tree_chosen` として届きます:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python で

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

`select(node)` はノードより上のすべての枝を開き、カーソルをそのノードに置きます。`selected_node` はカーソルの下のノードです。枝は閉じている間は `[+]`、開いている間は `[-]` と表示されます。

### 要求されたときに子を読み込む

子の代わりに `loader` を与えたノードは、枝が初めて開かれたときに子を読み込みます。`/` をルートとするディレクトリツリーがディスク全体を読まずに済むのはこのためです。`probe` は、すべてを読まずに `[+]` のために「子があるか」に答えます。probe がなければ、loader を持つノードは開かれて空だとわかるまで `[+]` と表示されます。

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

読み込みが待たされうるツリー (サーバー、応答しないマウント) では、ビューに `load_in_background` と `probe_in_background` を設定します。読み込みはスレッドで行われ、結果が届くまで枝は開いた空の状態で表示されます。ビューを介さずにノードを変更したら (`node.forget()`、`node.set_children(...)`)、`tree.refresh()` を呼んでください。

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `root` | `None` | 最上位の `TreeNode`。別のものを代入すると、それを先頭から表示します。 |
| `collapsible` | `True` | 枝を開閉できるか (`[+]`、`[-]`)。オフならツリー全体が常に表示されます。 |
| `type_to_search` | `True` | 文字を打つとクイック検索が始まるか。オフなら Ctrl+S でだけ始まります。 |
| `load_in_background` | `False` | 開かれたノードの子をスレッドで読み込むか。 |
| `probe_in_background` | `False` | 開かれていないノードの probe をスレッドで実行するか。 |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md) と同じです。 |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` は、プログラムが結び付けるものを何でも `data` に保持します。`names()` はルートからそのノードまでの名前のパスです。

## イベントとキー

| キー | 動作 |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | リストと同じく移動します |
| Right | 枝を開き、その最初の子に移ります |
| Left | 親ノードに移ります |
| Backspace | 親の枝を閉じ、カーソルを親に置きます |
| Space, `+`, `-` | カーソルの下の枝を開く、または閉じます |
| `*` | すでに読み込まれたすべての枝を開きます |
| Enter、ダブルクリック | `ChosenEvent(node)` を送出します (`on_chosen`、または親の `on_<id>_chosen`) |
| Ctrl+S、または文字入力 | クイック検索: そう始まる次の名前に移ります。`/` で一致した枝の中に入り、Esc で終わります |

行の `[+]` をクリックすると、その枝が開きます。

## 関連項目

- [ライブラリリファレンスの `TreeView`](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [ダイアログとコントロール](../09-dialogs-and-controls.md)
