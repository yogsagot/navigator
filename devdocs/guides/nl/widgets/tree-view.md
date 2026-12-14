<!-- source: e94529c5565f -->
# TreeView

Een boom van benoemde knooppunten met takken die open- en dichtgaan: `TTreeView` van DOS Navigator. Het is een [ListViewer](list-viewer.md) waarvan de rijen de getoonde knooppunten zijn, dus hij heeft het kader, de cursor, de schuifbalk en het muiswiel van de lijst; de knooppunten zijn gewone `TreeNode`-objecten, nooit widgets, en een tak kan zijn kinderen lezen wanneer hij voor het eerst wordt geopend.

![Een boom van de mappen van een project, met "widgets" open en de cursor op "dialog"](../../en/widgets/shots/tree-view.svg)

## In opmaak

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

De boom zelf wordt vanuit Python aangereikt: `root` betekent in opmaak de root van het document, dus een regel kan de eigenschap niet noemen. Geef hem in de handgeschreven helft, na `super().__init__()`, of vanuit wie het dialoogvenster opent (`dialog.tree.root = TreeNode(...)`). Enter op een knooppunt zendt `ChosenEvent` uit, die de Python-helft bereikt als `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## In Python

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

`select(node)` opent elke tak boven een knooppunt en zet de cursor erop; `selected_node` is het knooppunt onder de cursor. Een tak toont `[+]` zolang hij gesloten is en `[-]` zolang hij open is.

### De kinderen lezen wanneer erom gevraagd wordt

Een knooppunt dat een `loader` krijgt in plaats van zijn kinderen leest ze de eerste keer dat zijn tak wordt geopend; zo vermijdt een mappenboom met `/` als wortel dat de hele schijf wordt gelezen. Een `probe` beantwoordt "heeft het er een?" voor de `[+]` zonder ze allemaal te lezen; zonder probe toont een knooppunt met een loader `[+]` tot het wordt geopend en leeg blijkt.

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

Voor een boom waarvan het lezen kan moeten wachten (een server, een dode mount), zet u `load_in_background` en `probe_in_background` op de view: het lezen gaat naar een thread, en een tak toont zich open en leeg tot de resultaten binnen zijn. Roep na het wijzigen van de knooppunten buiten de view om (`node.forget()`, `node.set_children(...)`) `tree.refresh()` aan.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `root` | `None` | De bovenste `TreeNode`. Een andere toewijzen toont die vanaf boven. |
| `collapsible` | `True` | Of takken open- en dichtgaan (`[+]`, `[-]`); uit, dan wordt altijd de hele boom getoond. |
| `type_to_search` | `True` | Of typen het snel zoeken begint; uit, dan doet alleen Ctrl+S dat. |
| `load_in_background` | `False` | Of de kinderen van een geopend knooppunt op een thread worden gelezen. |
| `probe_in_background` | `False` | Of de probe van een niet-geopend knooppunt op een thread draait. |
| `framed`, `cursor`, `page_keys`, `error` | | Zoals die van [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` bewaart wat het programma eraan hangt in `data`; `names()` is het pad van namen van de root tot het knooppunt.

## Events en toetsen

| Toets | Wat het doet |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Verplaatst, zoals in een lijst |
| Right | Opent de tak en gaat naar het eerste kind |
| Left | Gaat naar het ouderknooppunt |
| Backspace | Sluit de tak van de ouder, met de cursor erop |
| Space, `+`, `-` | Opent of sluit de tak onder de cursor |
| `*` | Opent elke tak die al gelezen is |
| Enter, een dubbelklik | Zendt `ChosenEvent(node)` uit (`on_chosen`, of `on_<id>_chosen` op de ouder) |
| Ctrl+S, of typen | Snel zoeken: de volgende naam die zo begint; `/` gaat de gevonden tak in, Esc beëindigt het |

Een klik op de `[+]` van een rij opent die.

## Zie ook

- [`TreeView` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
