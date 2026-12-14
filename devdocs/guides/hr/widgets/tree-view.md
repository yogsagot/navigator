<!-- source: e94529c5565f -->
# TreeView

Stablo imenovanih čvorova s granama koje se otvaraju i zatvaraju: `TTreeView` DOS Navigatora. To je
[ListViewer](list-viewer.md) čiji su redci prikazani čvorovi, pa ima popisov okvir, pokazivač, traku za pomicanje i
kotačić; čvorovi su obični objekti `TreeNode`, nikad widgeti, a grana može pročitati svoju djecu kad se prvi put
otvori.

![Stablo direktorija projekta, s otvorenim „widgets“ i pokazivačem na „dialog“](../../en/widgets/shots/tree-view.svg)

## U označavanju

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

Samo se stablo predaje iz Pythona: `root` u označavanju znači korijen dokumenta, pa redak ne može imenovati to
svojstvo. Zadajte ga u ručno pisanoj polovici, nakon `super().__init__()`, ili iz onoga tko otvara dijaloški okvir
(`dialog.tree.root = TreeNode(...)`). Enter na čvoru odašilje `ChosenEvent`, koji stiže do Python polovice kao
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## U Pythonu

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

`select(node)` otvara svaku granu iznad čvora i stavlja pokazivač na njega; `selected_node` je čvor pod
pokazivačem. Grana prikazuje `[+]` dok je zatvorena i `[-]` dok je otvorena.

### Čitanje djece na zahtjev

Čvor kojemu je umjesto djece dan `loader` čita ih kad se njegova grana prvi put otvori, i tako stablo direktorija s
korijenom u `/` izbjegava čitanje cijelog diska. `probe` odgovara na „ima li ih?“ za `[+]` bez čitanja svih; bez
njega čvor s učitavačem prikazuje `[+]` dok se ne otvori i ne pokaže praznim.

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

Za stablo čija čitanja mogu čekati (poslužitelj, mrtvo montiranje) postavite `load_in_background` i
`probe_in_background` na pogledu: čitanja idu na nit, a grana se prikazuje otvorena i prazna dok ne stignu. Nakon što
promijenite čvorove iza leđa pogleda (`node.forget()`, `node.set_children(...)`), pozovite `tree.refresh()`.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `root` | `None` | Gornji `TreeNode`. Dodjela drugoga prikazuje ga od vrha. |
| `collapsible` | `True` | Otvaraju li se i zatvaraju grane (`[+]`, `[-]`); isključeno, cijelo je stablo uvijek prikazano. |
| `type_to_search` | `True` | Pokreće li tipkanje brzo pretraživanje; isključeno, pokreće ga samo Ctrl+S. |
| `load_in_background` | `False` | Čitaju li se djeca otvorenog čvora na niti. |
| `probe_in_background` | `False` | Izvodi li se provjera (probe) neotvorenog čvora na niti. |
| `framed`, `cursor`, `page_keys`, `error` | | Kao kod [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` čuva u `data` što god program
na njega objesi; `names()` je putanja imena od korijena do njega.

## Događaji i tipke

| Tipka | Što radi |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Pomiču, kao u popisu |
| Right | Otvara granu i prelazi na njezino prvo dijete |
| Left | Prelazi na roditeljski čvor |
| Backspace | Zatvara roditeljevu granu, pokazivač na nju |
| Space, `+`, `-` | Otvara ili zatvara granu pod pokazivačem |
| `*` | Otvara svaku već pročitanu granu |
| Enter, dvoklik | Odašilje `ChosenEvent(node)` (`on_chosen` ili `on_<id>_chosen` na roditelju) |
| Ctrl+S ili tipkanje | Brzo pretraživanje: sljedeće ime koje tako počinje; `/` ulazi u pronađenu granu, Esc ga završava |

Klik na `[+]` retka otvara ga.

## Vidi također

- [`TreeView` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
