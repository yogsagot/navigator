<!-- source: e94529c5565f -->
# TreeView

Açılıb-bağlanan budaqları olan adlı düyünlər ağacı: DOS Navigator-un `TTreeView`-u. Bu, sətirləri görünən düyünlər
olan [ListViewer](list-viewer.md)-dir, buna görə də siyahının çərçivəsi, kursoru, sürüşdürmə zolağı və təkəri
ondadır; düyünlər adi `TreeNode` obyektləridir, heç vaxt vidcet deyil, budaq isə uşaq elementlərini ilk dəfə
açıldıqda oxuya bilər.

![Layihənin qovluqlar ağacı, "widgets" açıqdır, kursor "dialog" üzərindədir](../../en/widgets/shots/tree-view.svg)

## Nişanlamada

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

Ağacın özü Python-dan verilir: nişanlamada `root` sənədin kökü deməkdir, buna görə də sətir bu xassəni adlandıra
bilməz. Onu əl ilə yazılmış yarıda, `super().__init__()`-dən sonra, və ya dialoqu açan tərəfdən verin
(`dialog.tree.root = TreeNode(...)`). Düyün üzərində Enter `ChosenEvent` göndərir, bu, Python yarısına
`on_tree_chosen` kimi çatır:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python-da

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

`select(node)` düyündən yuxarıdakı bütün budaqları açır və kursoru onun üzərinə qoyur; `selected_node` kursorun
altındakı düyündür. Budaq bağlı ikən `[+]`, açıq ikən `[-]` göstərir.

### Uşaq elementləri soruşulanda oxumaq

Uşaq elementləri əvəzinə `loader` verilmiş düyün onları budağı ilk dəfə açılanda oxuyur; `/`-da köklənmiş qovluq
ağacı bütün diski oxumaqdan belə qaçır. `probe` hamısını oxumadan `[+]` üçün "heç varmı?" sualına cavab verir; o
olmadıqda loader-i olan düyün açılıb boş olduğu aşkar olunana qədər `[+]` göstərir.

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

Oxumaları gözləyə bilən ağac üçün (server, ölü qoşulma nöqtəsi) görünüşdə `load_in_background` və
`probe_in_background`-u qurun: oxumalar axına gedir, budaq isə onlar gələnə qədər açıq və boş görünür. Düyünləri
görünüşdən xəbərsiz dəyişdirdikdən sonra (`node.forget()`, `node.set_children(...)`) `tree.refresh()`-i çağırın.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `root` | `None` | Ən üst `TreeNode`. Başqasını mənimsətmək onu yuxarıdan göstərir. |
| `collapsible` | `True` | Budaqların açılıb-bağlana bilib-bilməməsi (`[+]`, `[-]`); söndürüldükdə bütün ağac həmişə göstərilir. |
| `type_to_search` | `True` | Yazmağın sürətli axtarışa başlayıb-başlamadığı; söndürüldükdə yalnız Ctrl+S başladır. |
| `load_in_background` | `False` | Açılmış düyünün uşaq elementlərinin axında oxunub-oxunmadığı. |
| `probe_in_background` | `False` | Açılmamış düyünün probe-unun axında işləyib-işləmədiyi. |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md)-dəki kimi. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` proqramın ondan asdığı hər
şeyi `data`-da saxlayır; `names()` kökdən ona qədər adlar yoludur.

## Hadisələr və düymələr

| Düymə | Nə edir |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Siyahıdakı kimi hərəkət edir |
| Right | Budağı açır və onun ilk uşaq elementinə keçir |
| Left | Valideyn düyünə keçir |
| Backspace | Valideynin budağını bağlayır, kursor onun üzərinə keçir |
| Space, `+`, `-` | Kursorun altındakı budağı açır və ya bağlayır |
| `*` | Artıq oxunmuş bütün budaqları açır |
| Enter, cüt klik | `ChosenEvent(node)` göndərir (`on_chosen`, və ya valideyndə `on_<id>_chosen`) |
| Ctrl+S və ya yazmaq | Sürətli axtarış: belə başlayan növbəti ad; `/` uyğun gələn budağın içinə keçir, Esc onu bitirir |

Sətrin `[+]`-u üzərində klik onu açır.

## Həmçinin baxın

- [`TreeView` kitabxana arayışında](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
