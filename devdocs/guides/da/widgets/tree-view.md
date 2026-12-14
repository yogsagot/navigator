<!-- source: e94529c5565f -->
# TreeView

Et træ af navngivne knuder med grene, der åbnes og lukkes: DOS Navigators `TTreeView`. Det er en
[ListViewer](list-viewer.md), hvis rækker er de knuder, der vises, så det har listens ramme, markør, rullebjælke og
musehjul; knuderne er almindelige `TreeNode`-objekter, aldrig widgets, og en gren kan læse sine børn første gang, den
åbnes.

![Et træ over et projekts mapper, med "widgets" åben og markøren på "dialog"](../../en/widgets/shots/tree-view.svg)

## I markup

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

Selve træet gives fra Python: `root` betyder dokumentets rod i markup, så en linje kan ikke navngive egenskaben. Giv
det i den håndskrevne halvdel efter `super().__init__()`, eller fra den, der åbner dialogboksen
(`dialog.tree.root = TreeNode(...)`). Enter på en knude udsender `ChosenEvent`, som når Python-halvdelen som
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

`select(node)` åbner hver gren over en knude og sætter markøren på den; `selected_node` er knuden under markøren. En
gren viser `[+]`, mens den er lukket, og `[-]`, mens den er åben.

### At læse børnene, når der spørges

En knude, der får en `loader` i stedet for sine børn, læser dem første gang, dens gren åbnes, og sådan undgår et
mappetræ med rod i `/` at læse hele disken. En `probe` svarer på "har den nogen?" for `[+]` uden at læse dem alle; uden
en viser en knude med en loader `[+]`, indtil den åbnes og viser sig at være tom.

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

Til et træ, hvis læsninger kan komme til at vente (en server, en død montering), sætter du `load_in_background` og
`probe_in_background` på visningen: læsningerne går til en tråd, og en gren vises åben og tom, indtil de er færdige.
Når du har ændret knuderne bag visningens ryg (`node.forget()`, `node.set_children(...)`), kalder du `tree.refresh()`.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `root` | `None` | Den øverste `TreeNode`. Tildeles en anden, vises den fra toppen. |
| `collapsible` | `True` | Om grene åbnes og lukkes (`[+]`, `[-]`); slået fra vises hele træet altid. |
| `type_to_search` | `True` | Om tastning starter hurtigsøgningen; slået fra gør kun Ctrl+S det. |
| `load_in_background` | `False` | Om en åbnet knudes børn læses i en tråd. |
| `probe_in_background` | `False` | Om en uåbnet knudes probe kører i en tråd. |
| `framed`, `cursor`, `page_keys`, `error` | | Som [ListViewer](list-viewer.md)s. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` gemmer det, programmet hænger
på den, i `data`; `names()` er stien af navne fra roden ned til den.

## Hændelser og taster

| Tast | Hvad den gør |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Flyt, som i en liste |
| Right | Åbn grenen og gå til dens første barn |
| Left | Gå til forælderknuden |
| Backspace | Luk forælderens gren, med markøren på den |
| Space, `+`, `-` | Åbn eller luk grenen under markøren |
| `*` | Åbn hver gren, der allerede er læst |
| Enter, et dobbeltklik | Udsend `ChosenEvent(node)` (`on_chosen`, eller `on_<id>_chosen` på forælderen) |
| Ctrl+S, eller tastning | Hurtigsøgningen: det næste navn, der begynder sådan; `/` går ind i den fundne gren, Esc afslutter den |

Et klik på en rækkes `[+]` åbner den.

## Se også

- [`TreeView` i biblioteksreferencen](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
