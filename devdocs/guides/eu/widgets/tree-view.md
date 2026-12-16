<!-- source: e94529c5565f -->
# TreeView

Izendun nodoen zuhaitz bat, ireki eta ixten diren adarrekin: DOS Navigator-en `TTreeView`. [ListViewer](list-viewer.md) bat da, haren errenkadak ikusgai dauden nodoak direla; beraz, zerrendaren markoa, kurtsorea, korritze-barra eta sagu-gurpila ditu. Nodoak `TreeNode` objektu arruntak dira, inoiz ez widgetak, eta adar batek bere haurrak lehen aldiz irekitzen denean irakur ditzake.

![Proiektu baten direktorioen zuhaitza, «widgets» irekita eta kurtsorea «dialog» gainean](../../en/widgets/shots/tree-view.svg)

## Markaketan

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

Zuhaitza bera Pythonetik ematen da: markaketan `root` dokumentuaren erroa da, beraz lerro batek ezin du propietatea izendatu. Eman eskuz idatzitako erdian, `super().__init__()` ondoren, edo elkarrizketa-koadroa irekitzen duenetik (`dialog.tree.root = TreeNode(...)`). Nodo batean Enter sakatzeak `ChosenEvent` igortzen du, Python erdira `on_tree_chosen` gisa iristen dena:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Pythonen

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

`select(node)` metodoak nodo baten gaineko adar guztiak irekitzen ditu eta kurtsorea haren gainean jartzen du; `selected_node` kurtsorearen azpiko nodoa da. Adar batek `[+]` erakusten du itxita dagoen bitartean eta `[-]` irekita dagoen bitartean.

### Haurrak eskatzen direnean irakurtzea

Bere haurren ordez `loader` bat duen nodo batek haiek irakurtzen ditu bere adarra lehen aldiz irekitzen denean; horrela saihesten du `/` erroa duen direktorio-zuhaitz batek disko osoa irakurtzea. `probe` batek «ba al du haurrik?» galderari erantzuten dio `[+]` erakusteko, guztiak irakurri gabe; hura gabe, loader bat duen nodo batek `[+]` erakusten du ireki eta hutsik dagoela aurkitu arte.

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

Irakurketek itxaron behar izan dezaketen zuhaitz baterako (zerbitzari bat, muntaketa hil bat), ezarri `load_in_background` eta `probe_in_background` ikuspegian: irakurketak hari batera doaz, eta adar bat irekita eta hutsik erakusten da haiek iritsi arte. Ikuspegiaren atzetik nodoak aldatu ondoren (`node.forget()`, `node.set_children(...)`), deitu `tree.refresh()`.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `root` | `None` | Goiko `TreeNode` nodoa. Beste bat esleitzeak goitik erakusten du. |
| `collapsible` | `True` | Adarrak irekitzen eta ixten diren (`[+]`, `[-]`); desaktibatuta, zuhaitz osoa erakusten da beti. |
| `type_to_search` | `True` | Idazteak bilaketa azkarra hasten duen; desaktibatuta, Ctrl+S teklak bakarrik. |
| `load_in_background` | `False` | Irekitako nodo baten haurrak hari batean irakurtzen diren. |
| `probe_in_background` | `False` | Ireki gabeko nodo baten probe hari batean exekutatzen den. |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md) klasearenak bezala. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` klaseak programak hari eransten diona `data` barruan gordetzen du; `names()` errotik hartaraino doan izenen bidea da.

## Gertaerak eta teklak

| Tekla | Zer egiten duen |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Mugitzen da, zerrenda batean bezala |
| Right | Adarra irekitzen du eta haren lehen haurrera joaten da |
| Left | Nodo gurasora joaten da |
| Backspace | Gurasoaren adarra ixten du, kurtsorea haren gainean jarriz |
| Space, `+`, `-` | Kurtsorearen azpiko adarra irekitzen edo ixten du |
| `*` | Dagoeneko irakurritako adar guztiak irekitzen ditu |
| Enter, klik bikoitza | `ChosenEvent(node)` igortzen du (`on_chosen`, edo gurasoan `on_<id>_chosen`) |
| Ctrl+S, edo idaztea | Bilaketa azkarra: horrela hasten den hurrengo izena; `/` teklak bat datorren adarrean sartzen da, Esc teklak amaitzen du |

Errenkada baten `[+]` gaineko klik batek irekitzen du.

## Ikusi hauek ere

- [`TreeView` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
