<!-- source: e94529c5565f -->
# TreeView

Một cây các nút có tên với các nhánh mở ra và đóng lại: `TTreeView` của DOS Navigator. Nó là một
[ListViewer](list-viewer.md) mà các hàng là các nút đang hiển thị, nên nó có khung, con trỏ, thanh cuộn và con lăn
chuột của danh sách; các nút là những đối tượng `TreeNode` thông thường, không bao giờ là widget, và một nhánh có thể
đọc các nút con của nó vào lần đầu tiên được mở.

![Một cây các thư mục của một dự án, với "widgets" đang mở và con trỏ ở "dialog"](../../en/widgets/shots/tree-view.svg)

## Trong markup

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

Bản thân cây được đưa vào từ Python: `root` trong markup nghĩa là gốc của tài liệu, nên một dòng không thể gọi tên
thuộc tính này. Hãy cung cấp nó trong nửa viết tay, sau `super().__init__()`, hoặc từ bên mở hộp thoại
(`dialog.tree.root = TreeNode(...)`). Enter trên một nút phát ra `ChosenEvent`, sự kiện này đến nửa Python dưới dạng
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Trong Python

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

`select(node)` mở mọi nhánh phía trên một nút và đặt con trỏ lên nó; `selected_node` là nút dưới con trỏ. Một nhánh
hiển thị `[+]` khi đóng và `[-]` khi mở.

### Đọc các nút con khi được hỏi

Một nút được cho một `loader` thay vì các nút con sẽ đọc chúng vào lần đầu nhánh của nó được mở, đó là cách một cây
thư mục có gốc ở `/` tránh việc đọc cả ổ đĩa. Một `probe` trả lời câu hỏi "có nút con nào không?" cho `[+]` mà không
cần đọc hết chúng; nếu không có probe, một nút có loader hiển thị `[+]` cho đến khi nó được mở và thấy rỗng.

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

Với một cây mà việc đọc có thể phải chờ (một máy chủ, một điểm gắn kết đã chết), hãy đặt `load_in_background` và
`probe_in_background` trên view: việc đọc được chuyển sang một luồng, và một nhánh hiển thị mở và rỗng cho đến khi
kết quả đến. Sau khi thay đổi các nút sau lưng view (`node.forget()`, `node.set_children(...)`), hãy gọi
`tree.refresh()`.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `root` | `None` | `TreeNode` trên cùng. Gán một nút khác sẽ hiển thị nó từ đầu. |
| `collapsible` | `True` | Các nhánh có mở và đóng được không (`[+]`, `[-]`); khi tắt, toàn bộ cây luôn được hiển thị. |
| `type_to_search` | `True` | Gõ phím có bắt đầu tìm kiếm nhanh không; khi tắt, chỉ Ctrl+S làm vậy. |
| `load_in_background` | `False` | Các nút con của một nút được mở có được đọc trên một luồng không. |
| `probe_in_background` | `False` | Probe của một nút chưa mở có chạy trên một luồng không. |
| `framed`, `cursor`, `page_keys`, `error` | | Như của [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` giữ bất cứ thứ gì chương trình
gắn vào nó trong `data`; `names()` là đường dẫn các tên từ gốc xuống đến nó.

## Sự kiện và phím

| Phím | Tác dụng |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Di chuyển, như trong một danh sách |
| Right | Mở nhánh và đi tới nút con đầu tiên của nó |
| Left | Đi tới nút cha |
| Backspace | Đóng nhánh của nút cha, con trỏ chuyển lên nút cha |
| Space, `+`, `-` | Mở hoặc đóng nhánh dưới con trỏ |
| `*` | Mở mọi nhánh đã được đọc |
| Enter, nhấp đúp | Phát ra `ChosenEvent(node)` (`on_chosen`, hoặc `on_<id>_chosen` trên widget cha) |
| Ctrl+S, hoặc gõ phím | Tìm kiếm nhanh: tên tiếp theo bắt đầu như vậy; `/` đi vào nhánh khớp, Esc kết thúc |

Một lần nhấp vào `[+]` của một hàng sẽ mở nó.

## Xem thêm

- [`TreeView` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
