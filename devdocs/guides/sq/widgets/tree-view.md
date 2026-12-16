<!-- source: e94529c5565f -->
# TreeView

Një pemë nyjesh me emër, me degë që hapen dhe mbyllen: `TTreeView` i DOS Navigator. Është një
[ListViewer](list-viewer.md) rreshtat e të cilit janë nyjet e shfaqura, kështu që ka kornizën, kursorin, shiritin e
lëvizjes dhe rrotën e miut të listës; nyjet janë objekte të thjeshta `TreeNode`, kurrë widget-e, dhe një degë mund
t'i lexojë fëmijët e saj herën e parë që hapet.

![Një pemë e dosjeve të një projekti, me «widgets» të hapur dhe kursorin te «dialog»](../../en/widgets/shots/tree-view.svg)

## Në shënjim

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

Vetë pema jepet nga Python: `root` në shënjim do të thotë rrënja e dokumentit, kështu që një rresht nuk mund ta
emërtojë vetinë. Jepeni në gjysmën e shkruar me dorë, pas `super().__init__()`, ose nga kushdo që e hap kutinë e
dialogut (`dialog.tree.root = TreeNode(...)`). Enter mbi një nyje lëshon `ChosenEvent`, i cili arrin te gjysma Python
si `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Në Python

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

`select(node)` hap çdo degë mbi një nyje dhe vendos kursorin mbi të; `selected_node` është nyja nën kursor. Një degë
tregon `[+]` kur është e mbyllur dhe `[-]` kur është e hapur.

### Leximi i fëmijëve kur kërkohen

Një nyje që merr një `loader` në vend të fëmijëve të saj i lexon ata herën e parë që hapet dega e saj, dhe kështu një
pemë dosjesh me rrënjë te `/` shmang leximin e të gjithë diskut. Një `probe` i përgjigjet pyetjes «a ka ndonjë?» për
`[+]` pa i lexuar të gjithë; pa të, një nyje me `loader` tregon `[+]` derisa të hapet dhe të gjendet bosh.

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

Për një pemë leximet e së cilës mund të presin (një server, një montim i vdekur), vendosni `load_in_background` dhe
`probe_in_background` te pamja: leximet shkojnë në një fill, dhe një degë shfaqet e hapur dhe bosh derisa ato të
mbërrijnë. Pasi të keni ndryshuar nyjet pa dijeninë e pamjes (`node.forget()`, `node.set_children(...)`), thirrni
`tree.refresh()`.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `root` | `None` | `TreeNode` i sipërm. Caktimi i një tjetri e tregon atë nga maja. |
| `collapsible` | `True` | Nëse degët hapen dhe mbyllen (`[+]`, `[-]`); kur është fikur, e gjithë pema tregohet gjithmonë. |
| `type_to_search` | `True` | Nëse shkrimi nis kërkimin e shpejtë; kur është fikur, e nis vetëm Ctrl+S. |
| `load_in_background` | `False` | Nëse fëmijët e një nyjeje të hapur lexohen në një fill. |
| `probe_in_background` | `False` | Nëse `probe` i një nyjeje të pahapur ekzekutohet në një fill. |
| `framed`, `cursor`, `page_keys`, `error` | | Si ato të [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` mban në `data` çfarëdo që
programi i var; `names()` është shtegu i emrave nga rrënja deri te ajo.

## Ngjarjet dhe tastet

| Tasti | Çfarë bën |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Lëvizin, si në një listë |
| Right | Hap degën dhe shkon te fëmija i saj i parë |
| Left | Shkon te nyja prind |
| Backspace | Mbyll degën e prindit, me kursorin mbi të |
| Space, `+`, `-` | Hap ose mbyll degën nën kursor |
| `*` | Hap çdo degë të lexuar tashmë |
| Enter, një klikim i dyfishtë | Lëshon `ChosenEvent(node)` (`on_chosen`, ose `on_<id>_chosen` te prindi) |
| Ctrl+S, ose shkrimi | Kërkimi i shpejtë: emri pasardhës që fillon kështu; `/` hyn në degën e gjetur, Esc e përfundon |

Një klikim mbi `[+]` të një rreshti e hap atë.

## Shihni edhe

- [`TreeView` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
