<!-- source: e94529c5565f -->
# TreeView

Ett träd av namngivna noder med grenar som öppnas och stängs: DOS Navigators `TTreeView`. Den är en
[ListViewer](list-viewer.md) vars rader är de noder som visas, så den har listans ram, markör, rullningslist och
mushjul; noderna är vanliga `TreeNode`-objekt, aldrig widgetar, och en gren kan läsa sina barn första gången den
öppnas.

![Ett träd med ett projekts kataloger, med ”widgets” öppen och markören på ”dialog”](../../en/widgets/shots/tree-view.svg)

## I märkspråket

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

Själva trädet lämnas in från Python: `root` betyder dokumentets rot i märkspråket, så en rad kan inte namnge
egenskapen. Ge det i den handskrivna halvan, efter `super().__init__()`, eller från den som öppnar dialogrutan
(`dialog.tree.root = TreeNode(...)`). Enter på en nod skickar `ChosenEvent`, som når Python-halvan som
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## I Python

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

`select(node)` öppnar varje gren ovanför en nod och sätter markören på den; `selected_node` är noden under markören.
En gren visar `[+]` när den är stängd och `[-]` när den är öppen.

### Läsa barnen när de efterfrågas

En nod som får en `loader` i stället för sina barn läser dem första gången dess gren öppnas, vilket är hur ett
katalogträd med roten i `/` undviker att läsa hela disken. En `probe` svarar på ”har den några?” för `[+]` utan att
läsa alla; utan en sådan visar en nod med en loader `[+]` tills den öppnas och visar sig vara tom.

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

För ett träd vars läsningar kan behöva vänta (en server, en död montering), sätt `load_in_background` och
`probe_in_background` på vyn: läsningarna går till en tråd, och en gren visas öppen och tom tills de kommer fram.
Efter att ha ändrat noderna bakom vyns rygg (`node.forget()`, `node.set_children(...)`), anropa `tree.refresh()`.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `root` | `None` | Den översta `TreeNode`. Att tilldela en annan visar den från toppen. |
| `collapsible` | `True` | Om grenar öppnas och stängs (`[+]`, `[-]`); avstängt visas alltid hela trädet. |
| `type_to_search` | `True` | Om skrivande startar snabbsökningen; avstängt gör bara Ctrl+S det. |
| `load_in_background` | `False` | Om en öppnad nods barn läses på en tråd. |
| `probe_in_background` | `False` | Om en oöppnad nods probe körs på en tråd. |
| `framed`, `cursor`, `page_keys`, `error` | | Som i [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` behåller det som programmet
hänger på den i `data`; `names()` är sökvägen av namn från roten ned till den.

## Händelser och tangenter

| Tangent | Vad den gör |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Flyttar, som i en lista |
| Right | Öppnar grenen och går till dess första barn |
| Left | Går till föräldernoden |
| Backspace | Stänger förälderns gren, med markören på den |
| Space, `+`, `-` | Öppnar eller stänger grenen under markören |
| `*` | Öppnar varje gren som redan är läst |
| Enter, ett dubbelklick | Skickar `ChosenEvent(node)` (`on_chosen`, eller `on_<id>_chosen` på föräldern) |
| Ctrl+S, eller skrivande | Snabbsökningen: nästa namn som börjar så; `/` går in i den matchade grenen, Esc avslutar den |

Ett klick på en rads `[+]` öppnar den.

## Se även

- [`TreeView` i biblioteksreferensen](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
