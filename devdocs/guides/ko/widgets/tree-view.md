<!-- source: e94529c5565f -->
# TreeView

가지가 열리고 닫히는, 이름 붙은 노드들의 트리로, DOS Navigator의 `TTreeView`입니다. 보이는 노드들이 행인 [ListViewer](list-viewer.md)이므로 목록의 테두리, 커서, 스크롤 막대, 휠을 그대로 가집니다. 노드는 위젯이 아닌 평범한 `TreeNode` 객체이며, 가지는 처음 열릴 때 자식을 읽어 올 수 있습니다.

![프로젝트 디렉터리의 트리. "widgets"가 열려 있고 커서는 "dialog"에 있습니다](../../en/widgets/shots/tree-view.svg)

## 마크업에서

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

트리 자체는 Python에서 넘겨줍니다. 마크업에서 `root`는 문서의 루트를 뜻하므로 한 줄로는 그 프로퍼티를 가리킬 수 없습니다. 직접 작성한 절반에서 `super().__init__()` 뒤에 주거나, 대화 상자를 여는 쪽에서 줍니다(`dialog.tree.root = TreeNode(...)`). 노드에서 Enter를 누르면 `ChosenEvent`가 발생하며, Python 절반에는 `on_tree_chosen`으로 닿습니다.

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python에서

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

`select(node)`는 노드 위의 모든 가지를 열고 커서를 그 노드에 둡니다. `selected_node`는 커서 아래의 노드입니다. 가지는 닫혀 있는 동안 `[+]`, 열려 있는 동안 `[-]`로 표시됩니다.

### 필요할 때 자식 읽기

자식 대신 `loader`를 받은 노드는 가지가 처음 열릴 때 자식을 읽습니다. `/`에서 시작하는 디렉터리 트리가 디스크 전체를 읽지 않는 방법이 이것입니다. `probe`는 자식을 모두 읽지 않고 `[+]`를 위해 "자식이 있는가?"에 답합니다. probe가 없으면 loader가 있는 노드는 열어서 비어 있음이 드러날 때까지 `[+]`를 보여 줍니다.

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

읽기가 기다릴 수 있는 트리(서버, 응답 없는 마운트)라면 뷰에 `load_in_background`와 `probe_in_background`를 설정하십시오. 읽기가 스레드로 가고, 결과가 도착할 때까지 가지는 열린 채 비어 있는 것으로 보입니다. 뷰 모르게 노드를 바꾼 뒤에는(`node.forget()`, `node.set_children(...)`) `tree.refresh()`를 호출하십시오.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `root` | `None` | 맨 위의 `TreeNode`. 다른 것을 대입하면 그것을 맨 위부터 보여 줍니다. |
| `collapsible` | `True` | 가지가 열리고 닫히는지(`[+]`, `[-]`) 여부. 끄면 트리 전체가 늘 표시됩니다. |
| `type_to_search` | `True` | 입력하면 빠른 검색이 시작되는지 여부. 끄면 Ctrl+S로만 시작됩니다. |
| `load_in_background` | `False` | 열린 노드의 자식을 스레드에서 읽는지 여부. |
| `probe_in_background` | `False` | 열리지 않은 노드의 probe를 스레드에서 실행하는지 여부. |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md)의 것과 같습니다. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)`는 프로그램이 붙여 두는 것을 무엇이든 `data`에 담습니다. `names()`는 루트에서 그 노드까지 내려가는 이름들의 경로입니다.

## 이벤트와 키

| 키 | 동작 |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | 목록에서처럼 이동합니다 |
| Right | 가지를 열고 첫 자식으로 갑니다 |
| Left | 부모 노드로 갑니다 |
| Backspace | 부모의 가지를 닫고 커서를 부모에 둡니다 |
| Space, `+`, `-` | 커서 아래의 가지를 열거나 닫습니다 |
| `*` | 이미 읽은 모든 가지를 엽니다 |
| Enter, 더블 클릭 | `ChosenEvent(node)`를 발생시킵니다(`on_chosen`, 또는 부모의 `on_<id>_chosen`) |
| Ctrl+S 또는 입력 | 빠른 검색: 그렇게 시작하는 다음 이름. `/`는 일치한 가지 안으로 들어가고 Esc는 검색을 끝냅니다 |

행의 `[+]`를 클릭하면 그 가지가 열립니다.

## 참고 항목

- [라이브러리 레퍼런스의 `TreeView`](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
