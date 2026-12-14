<!-- source: e94529c5565f -->
# TreeView

Pepohon nod bernama dengan cabang yang dibuka dan ditutup: `TTreeView` DOS Navigator. Ia ialah sebuah [ListViewer](list-viewer.md) yang barisnya ialah nod yang sedang dipaparkan, jadi ia mempunyai bingkai, kursor, bar skrol dan roda tetikus senarai; nodnya ialah objek `TreeNode` biasa, tidak pernah widget, dan sesuatu cabang boleh membaca anak-anaknya kali pertama ia dibuka.

![Pepohon direktori sebuah projek, dengan "widgets" terbuka dan kursor pada "dialog"](../../en/widgets/shots/tree-view.svg)

## Dalam penanda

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

Pepohon itu sendiri diserahkan dari Python: `root` bermaksud akar dokumen dalam penanda, jadi sesuatu baris tidak boleh menamakan sifat itu. Berikannya dalam separuh tulisan tangan, selepas `super().__init__()`, atau daripada sesiapa yang membuka kotak dialog itu (`dialog.tree.root = TreeNode(...)`). Enter pada nod memancarkan `ChosenEvent`, yang sampai ke separuh Python sebagai `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Dalam Python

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

`select(node)` membuka setiap cabang di atas sesuatu nod dan meletakkan kursor padanya; `selected_node` ialah nod di bawah kursor. Cabang menunjukkan `[+]` semasa tertutup dan `[-]` semasa terbuka.

### Membaca anak-anak apabila diminta

Nod yang diberi `loader` dan bukannya anak-anaknya membaca anak-anak itu kali pertama cabangnya dibuka; begitulah pepohon direktori yang berakar pada `/` mengelak daripada membaca seluruh cakera. `probe` menjawab "adakah ia mempunyai anak?" untuk `[+]` tanpa membaca kesemuanya; tanpanya, nod yang mempunyai `loader` menunjukkan `[+]` sehingga ia dibuka dan didapati kosong.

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

Untuk pepohon yang bacaannya mungkin terpaksa menunggu (pelayan, lekapan yang mati), tetapkan `load_in_background` dan `probe_in_background` pada paparan itu: bacaan dilakukan pada thread, dan cabang kelihatan terbuka dan kosong sehingga bacaan itu tiba. Selepas mengubah nod tanpa pengetahuan paparan (`node.forget()`, `node.set_children(...)`), panggil `tree.refresh()`.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `root` | `None` | `TreeNode` teratas. Memberikan yang lain menunjukkannya dari atas. |
| `collapsible` | `True` | Sama ada cabang dibuka dan ditutup (`[+]`, `[-]`); jika dimatikan, seluruh pepohon sentiasa ditunjukkan. |
| `type_to_search` | `True` | Sama ada menaip memulakan carian pantas; jika dimatikan, hanya Ctrl+S yang memulakannya. |
| `load_in_background` | `False` | Sama ada anak-anak nod yang dibuka dibaca pada thread. |
| `probe_in_background` | `False` | Sama ada `probe` nod yang belum dibuka dijalankan pada thread. |
| `framed`, `cursor`, `page_keys`, `error` | | Seperti pada [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` menyimpan apa sahaja yang disangkutkan oleh program padanya dalam `data`; `names()` ialah laluan nama dari akar turun kepadanya.

## Peristiwa dan kekunci

| Kekunci | Fungsinya |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Bergerak, seperti dalam senarai |
| Right | Membuka cabang dan pergi ke anak pertamanya |
| Left | Pergi ke nod induk |
| Backspace | Menutup cabang induk, dengan kursor padanya |
| Space, `+`, `-` | Membuka atau menutup cabang di bawah kursor |
| `*` | Membuka setiap cabang yang sudah dibaca |
| Enter, klik dua kali | Memancarkan `ChosenEvent(node)` (`on_chosen`, atau `on_<id>_chosen` pada induk) |
| Ctrl+S, atau menaip | Carian pantas: nama seterusnya yang bermula sedemikian; `/` masuk ke cabang yang sepadan, Esc menamatkannya |

Klik pada `[+]` sesuatu baris membukanya.

## Lihat juga

- [`TreeView` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
