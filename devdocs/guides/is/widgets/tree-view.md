<!-- source: e94529c5565f -->
# TreeView

Tré nafngreindra hnúta með greinum sem opnast og lokast: `TTreeView` úr DOS Navigator. Það er
[ListViewer](list-viewer.md) þar sem raðirnar eru hnútarnir sem sjást, svo að það hefur ramma, bendil, skrunstiku og
músarhjól listans; hnútarnir eru venjulegir `TreeNode` hlutir, aldrei viðmótshlutar, og grein getur lesið börn sín í
fyrsta sinn sem hún er opnuð.

![Tré af möppum verkefnis, „widgets“ opin og bendillinn á „dialog“](../../en/widgets/shots/tree-view.svg)

## Í ívafi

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

Tréð sjálft er afhent úr Python: `root` merkir rót skjalsins í ívafi, svo að lína getur ekki nefnt eiginleikann.
Gefðu það í handskrifaða helmingnum, á eftir `super().__init__()`, eða frá þeim sem opnar svargluggann
(`dialog.tree.root = TreeNode(...)`). Enter á hnút sendir `ChosenEvent`, sem berst Python-helmingnum sem
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Í Python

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

`select(node)` opnar hverja grein fyrir ofan hnút og setur bendilinn á hann; `selected_node` er hnúturinn undir
bendlinum. Grein sýnir `[+]` meðan hún er lokuð og `[-]` meðan hún er opin.

### Börnin lesin þegar um er beðið

Hnútur sem fær `loader` í stað barna sinna les þau í fyrsta sinn sem grein hans er opnuð, og þannig kemst möpputré
með rót í `/` hjá því að lesa allan diskinn. `probe` svarar „á hann einhver?“ fyrir `[+]` án þess að lesa þau öll;
án hennar sýnir hnútur með `loader` `[+]` þar til hann er opnaður og reynist tómur.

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

Fyrir tré þar sem lestur getur þurft að bíða (þjónn, dauð tenging) skaltu setja `load_in_background` og
`probe_in_background` á sýnina: lesturinn fer á þráð, og grein sýnist opin og tóm þar til hann skilar sér. Eftir að
hafa breytt hnútunum á bak við sýnina (`node.forget()`, `node.set_children(...)`) skaltu kalla á `tree.refresh()`.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `root` | `None` | Efsti `TreeNode`. Sé öðrum hnút úthlutað er hann sýndur ofan frá. |
| `collapsible` | `True` | Hvort greinar opnast og lokast (`[+]`, `[-]`); af er allt tréð alltaf sýnt. |
| `type_to_search` | `True` | Hvort innsláttur byrjar hraðleitina; af gerir aðeins Ctrl+S það. |
| `load_in_background` | `False` | Hvort börn opnaðs hnúts eru lesin á þræði. |
| `probe_in_background` | `False` | Hvort `probe` óopnaðs hnúts keyrir á þræði. |
| `framed`, `cursor`, `page_keys`, `error` | | Eins og hjá [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` geymir í `data` hvað sem
forritið hengir á hann; `names()` er slóð nafnanna frá rótinni niður að honum.

## Atburðir og lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Færa, eins og í lista |
| Right | Opna greinina og fara á fyrsta barn hennar |
| Left | Fara á foreldrahnútinn |
| Backspace | Loka grein foreldrisins, bendillinn á hann |
| Space, `+`, `-` | Opna eða loka greininni undir bendlinum |
| `*` | Opna hverja grein sem þegar hefur verið lesin |
| Enter, tvísmellur | Senda `ChosenEvent(node)` (`on_chosen`, eða `on_<id>_chosen` á foreldrinu) |
| Ctrl+S, eða innsláttur | Hraðleitin: næsta nafn sem byrjar þannig; `/` fer inn í greinina sem passaði, Esc lýkur henni |

Smellur á `[+]` í röð opnar greinina.

## Sjá einnig

- [`TreeView` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
