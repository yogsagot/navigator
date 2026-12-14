<!-- source: e94529c5565f -->
# TreeView

Et tre av navngitte noder med grener som åpnes og lukkes: DOS Navigators `TTreeView`. Det er en
[ListViewer](list-viewer.md) der radene er nodene som vises, så det har listens ramme, markør, rullefelt og
musehjul; nodene er vanlige `TreeNode`-objekter, aldri widgeter, og en gren kan lese barna sine første gang den
åpnes.

![Et tre av et prosjekts mapper, med "widgets" åpen og markøren på "dialog"](../../en/widgets/shots/tree-view.svg)

## I markering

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

Selve treet gis inn fra Python: `root` betyr dokumentets rot i markering, så en linje kan ikke navngi egenskapen. Gi
det i den håndskrevne halvdelen, etter `super().__init__()`, eller fra den som åpner dialogboksen
(`dialog.tree.root = TreeNode(...)`). Enter på en node sender `ChosenEvent`, som når Python-halvdelen som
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

`select(node)` åpner hver gren over en node og setter markøren på den; `selected_node` er noden under markøren. En
gren viser `[+]` mens den er lukket og `[-]` mens den er åpen.

### Lese barna når de blir spurt

En node som får en `loader` i stedet for barna sine, leser dem første gang grenen åpnes, og slik unngår et
katalogtre med rot i `/` å lese hele disken. En `probe` svarer på «har den noen?» for `[+]` uten å lese alle; uten
en viser en node med en loader `[+]` til den åpnes og viser seg å være tom.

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

For et tre der lesingen kan måtte vente (en server, et dødt monteringspunkt), sett `load_in_background` og
`probe_in_background` på visningen: lesingen går til en tråd, og en gren vises åpen og tom til resultatet kommer.
Etter at du har endret nodene bak visningens rygg (`node.forget()`, `node.set_children(...)`), kall
`tree.refresh()`.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `root` | `None` | Øverste `TreeNode`. Å tilordne en annen viser den fra toppen. |
| `collapsible` | `True` | Om grener åpnes og lukkes (`[+]`, `[-]`); av, vises hele treet alltid. |
| `type_to_search` | `True` | Om skriving starter hurtigsøket; av, gjør bare Ctrl+S det. |
| `load_in_background` | `False` | Om barna til en åpnet node leses på en tråd. |
| `probe_in_background` | `False` | Om proben til en uåpnet node kjører på en tråd. |
| `framed`, `cursor`, `page_keys`, `error` | | Som hos [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` holder det programmet henger
på den, i `data`; `names()` er stien av navn fra roten ned til den.

## Hendelser og taster

| Tast | Hva den gjør |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Flytter, som i en liste |
| Right | Åpner grenen og går til det første barnet |
| Left | Går til foreldrenoden |
| Backspace | Lukker foreldrenodens gren, med markøren på den |
| Space, `+`, `-` | Åpner eller lukker grenen under markøren |
| `*` | Åpner hver gren som allerede er lest |
| Enter, et dobbeltklikk | Sender `ChosenEvent(node)` (`on_chosen`, eller `on_<id>_chosen` på forelderen) |
| Ctrl+S, eller skriving | Hurtigsøket: det neste navnet som begynner slik; `/` går inn i grenen som passet, Esc avslutter det |

Et klikk på en rads `[+]` åpner den.

## Se også

- [`TreeView` i bibliotekreferansen](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
