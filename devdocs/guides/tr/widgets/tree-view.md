<!-- source: e94529c5565f -->
# TreeView

Açılıp kapanan dalları olan, adlandırılmış düğümlerden oluşan bir ağaç: DOS Navigator'ın `TTreeView`'ı. Satırları gösterilen düğümler olan bir [ListViewer](list-viewer.md)'dır; bu yüzden listenin çerçevesine, imlecine, kaydırma çubuğuna ve fare tekerleğine sahiptir. Düğümler asla widget değil, düz `TreeNode` nesneleridir ve bir dal alt öğelerini ilk açıldığında okuyabilir.

![Bir projenin dizinlerinden oluşan bir ağaç: "widgets" açık, imleç "dialog" üzerinde](../../en/widgets/shots/tree-view.svg)

## İşaretleme dilinde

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

Ağacın kendisi Python'dan verilir: işaretlemede `root` belgenin kökü demektir, bu yüzden bir satır bu özelliği adlandıramaz. Onu elle yazılmış yarıda, `super().__init__()`'ten sonra ya da iletişim kutusunu açan yerden verin (`dialog.tree.root = TreeNode(...)`). Bir düğümde Enter `ChosenEvent` yayar; bu olay Python yarısına `on_tree_chosen` olarak ulaşır:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python'da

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

`select(node)` bir düğümün üstündeki bütün dalları açar ve imleci onun üzerine koyar; `selected_node` imlecin altındaki düğümdür. Bir dal kapalıyken `[+]`, açıkken `[-]` gösterir.

### Alt öğeleri istendiğinde okumak

Alt öğeleri yerine bir `loader` verilmiş bir düğüm, onları dalı ilk açıldığında okur; `/` kökenli bir dizin ağacı bütün diski okumaktan böyle kaçınır. Bir `probe`, hepsini okumadan `[+]` için "hiç var mı?" sorusunu yanıtlar; probe olmadan, yükleyicisi olan bir düğüm açılıp boş bulunana dek `[+]` gösterir.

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

Okumaları bekleyebilen bir ağaç için (bir sunucu, ölü bir bağlama noktası) görünümde `load_in_background` ve `probe_in_background`'u ayarlayın: okumalar bir iş parçacığına gider ve bir dal, okumalar gelene dek açık ve boş görünür. Düğümleri görünümün haberi olmadan değiştirdikten sonra (`node.forget()`, `node.set_children(...)`) `tree.refresh()`'i çağırın.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `root` | `None` | En üstteki `TreeNode`. Bir başkasını atamak onu en baştan gösterir. |
| `collapsible` | `True` | Dalların açılıp kapanıp kapanmadığı (`[+]`, `[-]`); kapalıysa bütün ağaç her zaman gösterilir. |
| `type_to_search` | `True` | Yazmanın hızlı aramayı başlatıp başlatmadığı; kapalıysa yalnızca Ctrl+S başlatır. |
| `load_in_background` | `False` | Açılan bir düğümün alt öğelerinin bir iş parçacığında okunup okunmadığı. |
| `probe_in_background` | `False` | Açılmamış bir düğümün probe'unun bir iş parçacığında çalışıp çalışmadığı. |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md)'ınkiler gibi. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)`, programın ona astığı her şeyi `data` içinde tutar; `names()` kökten ona kadar inen adların yoludur.

## Olaylar ve tuşlar

| Tuş | Ne yapar |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Bir listedeki gibi gezinir |
| Right | Dalı açar ve ilk alt öğesine gider |
| Left | Üst düğüme gider |
| Backspace | Üst düğümün dalını kapatır, imleç onun üzerine geçer |
| Space, `+`, `-` | İmlecin altındaki dalı açar ya da kapatır |
| `*` | Önceden okunmuş bütün dalları açar |
| Enter, çift tıklama | `ChosenEvent(node)` yayar (`on_chosen` ya da üst öğede `on_<id>_chosen`) |
| Ctrl+S ya da yazmak | Hızlı arama: öyle başlayan sonraki ad; `/` eşleşen dalın içine girer, Esc aramayı bitirir |

Bir satırın `[+]`'sine tıklamak onu açar.

## Ayrıca bakınız

- [`TreeView`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
