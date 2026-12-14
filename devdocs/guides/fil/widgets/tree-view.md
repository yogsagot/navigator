<!-- source: e94529c5565f -->
# TreeView

Isang puno ng mga node na may pangalan, na may mga sangang bumubukas at sumasara: ang `TTreeView` ng DOS Navigator.
Isa itong [ListViewer](list-viewer.md) na ang mga hilera ay ang mga nakikitang node, kaya nasa kanya ang frame,
cursor, scroll bar at wheel ng mouse ng listahan; ang mga node ay mga simpleng object na `TreeNode`, hindi kailanman
mga widget, at maaaring basahin ng isang sanga ang mga child nito sa unang pagbukas nito.

![Isang puno ng mga direktoryo ng isang proyekto, bukas ang "widgets" at nasa "dialog" ang cursor](../../en/widgets/shots/tree-view.svg)

## Sa markup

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

Ang puno mismo ay ibinibigay mula sa Python: ang `root` sa markup ay nangangahulugang root ng dokumento, kaya hindi
mapapangalanan ng isang linya ang property. Ibigay ito sa kalahating sinulat ng kamay, pagkatapos ng
`super().__init__()`, o mula sa sinumang nagbubukas ng dialog box (`dialog.tree.root = TreeNode(...)`). Ang Enter sa
isang node ay nag-e-emit ng `ChosenEvent`, na umaabot sa kalahating Python bilang `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Sa Python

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

Binubuksan ng `select(node)` ang bawat sanga sa itaas ng isang node at inilalagay ang cursor dito; ang
`selected_node` ang node sa ilalim ng cursor. Nagpapakita ang sanga ng `[+]` habang sarado at `[-]` habang bukas.

### Pagbasa ng mga child kapag hiningi

Ang node na binigyan ng `loader` sa halip na ng mga child nito ay binabasa ang mga iyon sa unang pagbukas ng sanga
nito, na siyang paraan para maiwasan ng puno ng mga direktoryo na nag-uugat sa `/` ang pagbasa ng buong disk. Sinasagot
ng isang `probe` ang "mayroon ba itong anuman?" para sa `[+]` nang hindi binabasa ang lahat; kung wala nito, ang node
na may loader ay nagpapakita ng `[+]` hanggang mabuksan ito at matagpuang walang laman.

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

Para sa punong maaaring maghintay ang mga pagbasa (isang server, isang patay na mount), itakda ang
`load_in_background` at `probe_in_background` sa view: napupunta sa isang thread ang mga pagbasa, at nagpapakita ang
sanga bilang bukas at walang laman hanggang dumating ang mga iyon. Pagkatapos baguhin ang mga node nang hindi alam ng
view (`node.forget()`, `node.set_children(...)`), tawagin ang `tree.refresh()`.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `root` | `None` | Ang pinakamataas na `TreeNode`. Kapag nag-assign ng iba, ipinapakita ito mula sa itaas. |
| `collapsible` | `True` | Kung bumubukas at sumasara ang mga sanga (`[+]`, `[-]`); kapag naka-off, laging ipinapakita ang buong puno. |
| `type_to_search` | `True` | Kung sinisimulan ng pagtipa ang mabilis na paghahanap; kapag naka-off, Ctrl+S lamang ang gumagawa nito. |
| `load_in_background` | `False` | Kung binabasa sa isang thread ang mga child ng binuksang node. |
| `probe_in_background` | `False` | Kung tumatakbo sa isang thread ang probe ng hindi pa nabubuksang node. |
| `framed`, `cursor`, `page_keys`, `error` | | Gaya ng sa [ListViewer](list-viewer.md). |

Iniingatan ng `TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` sa `data` ang
anumang isinasabit dito ng programa; ang `names()` ay ang path ng mga pangalan mula sa root pababa rito.

## Mga event at key

| Key | Ginagawa nito |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Gumalaw, gaya sa isang listahan |
| Right | Buksan ang sanga at pumunta sa unang child nito |
| Left | Pumunta sa parent node |
| Backspace | Isara ang sanga ng parent, ang cursor papunta rito |
| Space, `+`, `-` | Buksan o isara ang sanga sa ilalim ng cursor |
| `*` | Buksan ang bawat sangang nabasa na |
| Enter, pag-double-click | I-emit ang `ChosenEvent(node)` (`on_chosen`, o `on_<id>_chosen` sa parent) |
| Ctrl+S, o pagtipa | Ang mabilis na paghahanap: ang susunod na pangalang nagsisimula nang ganoon; pumapasok ang `/` sa sangang tumugma, tinatapos ito ng Esc |

Binubuksan ito ng pag-click sa `[+]` ng isang hilera.

## Tingnan din

- [`TreeView` sa sanggunian ng library](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
