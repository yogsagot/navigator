<!-- source: e94529c5565f -->
# TreeView

Strom pojmenovaných uzlů s větvemi, které se otevírají a zavírají: `TTreeView` z DOS Navigatoru. Je to
[ListViewer](list-viewer.md), jehož řádky jsou zobrazené uzly, takže má rámeček, kurzor, posuvník a kolečko myši
seznamu; uzly jsou obyčejné objekty `TreeNode`, nikdy widgety, a větev může své potomky načíst až při prvním
otevření.

![Strom adresářů projektu s otevřeným „widgets“ a kurzorem na „dialog“](../../en/widgets/shots/tree-view.svg)

## Ve značkování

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

Samotný strom se předává z Pythonu: `root` ve značkování znamená kořen dokumentu, takže řádek tuto vlastnost
pojmenovat nemůže. Zadejte ho v ručně psané polovině, po `super().__init__()`, nebo ho zadá ten, kdo dialogové okno
otevírá (`dialog.tree.root = TreeNode(...)`). Enter na uzlu vyšle `ChosenEvent`, který do pythonovské poloviny dojde
jako `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## V Pythonu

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

`select(node)` otevře každou větev nad uzlem a postaví na něj kurzor; `selected_node` je uzel pod kurzorem. Větev
ukazuje `[+]`, dokud je zavřená, a `[-]`, když je otevřená.

### Čtení potomků na požádání

Uzel, který místo potomků dostane `loader`, je načte až při prvním otevření své větve; tak se strom adresářů s
kořenem v `/` vyhne čtení celého disku. `probe` odpoví na otázku „má nějaké?“ pro `[+]`, aniž by je všechny četl;
bez něj ukazuje uzel s loaderem `[+]`, dokud se neotevře a nezjistí se, že je prázdný.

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

U stromu, jehož čtení může čekat (server, mrtvé připojení), nastavte na pohledu `load_in_background` a
`probe_in_background`: čtení poběží ve vlákně a větev se ukáže otevřená a prázdná, dokud nedorazí. Po změně uzlů za
zády pohledu (`node.forget()`, `node.set_children(...)`) zavolejte `tree.refresh()`.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `root` | `None` | Horní `TreeNode`. Přiřazení jiného ho zobrazí od začátku. |
| `collapsible` | `True` | Zda se větve otevírají a zavírají (`[+]`, `[-]`); vypnuto, je vždy zobrazen celý strom. |
| `type_to_search` | `True` | Zda psaní spustí rychlé hledání; vypnuto, spustí ho jen Ctrl+S. |
| `load_in_background` | `False` | Zda se potomci otevřeného uzlu čtou ve vlákně. |
| `probe_in_background` | `False` | Zda `probe` neotevřeného uzlu běží ve vlákně. |
| `framed`, `cursor`, `page_keys`, `error` | | Jako u [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` uchovává v `data` cokoli, co
na něj program pověsí; `names()` je cesta jmen od kořene až k němu.

## Události a klávesy

| Klávesa | Co dělá |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Pohyb jako v seznamu |
| Right | Otevře větev a přejde na jejího prvního potomka |
| Left | Přejde na rodičovský uzel |
| Backspace | Zavře větev rodiče a postaví na něj kurzor |
| Space, `+`, `-` | Otevře nebo zavře větev pod kurzorem |
| `*` | Otevře každou již načtenou větev |
| Enter, dvojklik | Vyšle `ChosenEvent(node)` (`on_chosen`, nebo `on_<id>_chosen` na rodiči) |
| Ctrl+S nebo psaní | Rychlé hledání: další jméno, které takto začíná; `/` vstoupí do nalezené větve, Esc hledání ukončí |

Kliknutí na `[+]` řádku ho otevře.

## Viz také

- [`TreeView` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
