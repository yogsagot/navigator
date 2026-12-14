<!-- source: e94529c5565f -->
# TreeView

Pohon simpul bernama dengan cabang yang dapat dibuka dan ditutup: `TTreeView` dari DOS Navigator. Ia adalah
[ListViewer](list-viewer.md) yang baris-barisnya adalah simpul yang sedang tampil, sehingga ia memiliki bingkai,
kursor, bilah gulir, dan roda mouse milik daftar; simpul-simpulnya adalah objek `TreeNode` biasa, bukan widget, dan
sebuah cabang dapat membaca anak-anaknya saat pertama kali dibuka.

![Pohon direktori sebuah proyek, dengan "widgets" terbuka dan kursor pada "dialog"](../../en/widgets/shots/tree-view.svg)

## Dalam markup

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

Pohonnya sendiri diserahkan dari Python: `root` berarti root dokumen di dalam markup, sehingga sebuah baris tidak dapat
menyebut properti itu. Berikan di bagian yang ditulis tangan, setelah `super().__init__()`, atau dari siapa pun yang
membuka kotak dialog itu (`dialog.tree.root = TreeNode(...)`). Enter pada sebuah simpul memancarkan `ChosenEvent`,
yang sampai ke bagian Python sebagai `on_tree_chosen`:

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

`select(node)` membuka setiap cabang di atas sebuah simpul dan menaruh kursor padanya; `selected_node` adalah simpul di
bawah kursor. Cabang menampilkan `[+]` selagi tertutup dan `[-]` selagi terbuka.

### Membaca anak-anaknya saat diminta

Simpul yang diberi `loader` alih-alih anak-anaknya membaca anak-anak itu saat cabangnya pertama kali dibuka; dengan
cara inilah pohon direktori yang berakar di `/` tidak membaca seluruh disk. Sebuah `probe` menjawab "apakah ada
anaknya?" untuk `[+]` tanpa membaca semuanya; tanpa probe, simpul dengan loader menampilkan `[+]` sampai dibuka dan
ternyata kosong.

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

Untuk pohon yang pembacaannya mungkin harus menunggu (sebuah server, mount yang mati), setel `load_in_background` dan
`probe_in_background` pada tampilannya: pembacaan dilakukan di sebuah thread, dan cabang tampil terbuka dan kosong
sampai hasilnya tiba. Setelah mengubah simpul-simpul tanpa sepengetahuan tampilan (`node.forget()`,
`node.set_children(...)`), panggil `tree.refresh()`.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `root` | `None` | `TreeNode` teratas. Memberi nilai lain menampilkannya dari atas. |
| `collapsible` | `True` | Apakah cabang dapat dibuka dan ditutup (`[+]`, `[-]`); bila mati, seluruh pohon selalu ditampilkan. |
| `type_to_search` | `True` | Apakah mengetik memulai pencarian cepat; bila mati, hanya Ctrl+S yang memulainya. |
| `load_in_background` | `False` | Apakah anak-anak simpul yang dibuka dibaca di sebuah thread. |
| `probe_in_background` | `False` | Apakah probe simpul yang belum dibuka dijalankan di sebuah thread. |
| `framed`, `cursor`, `page_keys`, `error` | | Seperti pada [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` menyimpan apa pun yang
digantungkan program padanya di `data`; `names()` adalah jalur nama dari root sampai ke simpul itu.

## Peristiwa dan tombol

| Tombol | Fungsinya |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Berpindah, seperti dalam daftar |
| Right | Membuka cabang dan pergi ke anak pertamanya |
| Left | Pergi ke simpul induk |
| Backspace | Menutup cabang induk, dengan kursor pindah ke induk itu |
| Space, `+`, `-` | Membuka atau menutup cabang di bawah kursor |
| `*` | Membuka setiap cabang yang sudah dibaca |
| Enter, klik ganda | Memancarkan `ChosenEvent(node)` (`on_chosen`, atau `on_<id>_chosen` pada induknya) |
| Ctrl+S, atau mengetik | Pencarian cepat: nama berikutnya yang berawalan demikian; `/` masuk ke cabang yang cocok, Esc mengakhirinya |

Klik pada `[+]` sebuah baris membukanya.

## Lihat juga

- [`TreeView` di referensi pustaka](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
