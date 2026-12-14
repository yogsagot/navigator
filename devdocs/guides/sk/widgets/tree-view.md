<!-- source: e94529c5565f -->
# TreeView

Strom pomenovaných uzlov s vetvami, ktoré sa otvárajú a zatvárajú: `TTreeView` DOS Navigatora. Je to
[ListViewer](list-viewer.md), ktorého riadky sú zobrazené uzly, takže má rám, kurzor, posuvník a koliesko zoznamu;
uzly sú obyčajné objekty `TreeNode`, nikdy nie widgety, a vetva môže načítať svojich potomkov, až keď sa prvýkrát
otvorí.

![Strom adresárov projektu s otvorenou vetvou „widgets“ a kurzorom na „dialog“](../../en/widgets/shots/tree-view.svg)

## V značkovaní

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

Samotný strom sa odovzdáva z Pythonu: `root` v značkovaní znamená koreň dokumentu, takže riadok nemôže pomenovať
túto vlastnosť. Zadajte ju v ručne písanej polovici po `super().__init__()` alebo z miesta, ktoré dialógové okno
otvára (`dialog.tree.root = TreeNode(...)`). Enter na uzle vyšle `ChosenEvent`, ktorá sa do polovice v Pythone
dostane ako `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## V Pythone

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

`select(node)` otvorí všetky vetvy nad uzlom a nastaví naň kurzor; `selected_node` je uzol pod kurzorom. Vetva
zobrazuje `[+]`, kým je zatvorená, a `[-]`, kým je otvorená.

### Načítanie potomkov na požiadanie

Uzol, ktorý namiesto potomkov dostane `loader`, ich načíta, až keď sa jeho vetva prvýkrát otvorí; takto sa strom
adresárov s koreňom `/` vyhne čítaniu celého disku. `probe` odpovedá na otázku „má nejakých?“ pre `[+]` bez toho,
aby ich všetky načítal; bez neho uzol s loaderom zobrazuje `[+]`, kým sa neotvorí a nezistí sa, že je prázdny.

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

Pre strom, ktorého čítanie môže čakať (server, mŕtve pripojenie), nastavte na pohľade `load_in_background` a
`probe_in_background`: čítanie prejde do vlákna a vetva sa zobrazuje otvorená a prázdna, kým výsledky neprídu. Po
zmene uzlov mimo pohľadu (`node.forget()`, `node.set_children(...)`) zavolajte `tree.refresh()`.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `root` | `None` | Vrchný `TreeNode`. Priradenie iného ho zobrazí od začiatku. |
| `collapsible` | `True` | Či sa vetvy otvárajú a zatvárajú (`[+]`, `[-]`); ak je vypnuté, celý strom je vždy zobrazený. |
| `type_to_search` | `True` | Či písanie spustí rýchle hľadanie; ak je vypnuté, spustí ho len Ctrl+S. |
| `load_in_background` | `False` | Či sa potomkovia otvoreného uzla čítajú vo vlákne. |
| `probe_in_background` | `False` | Či sa `probe` neotvoreného uzla spúšťa vo vlákne. |
| `framed`, `cursor`, `page_keys`, `error` | | Ako pri [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` uchováva v `data` čokoľvek,
čo naň program zavesí; `names()` je cesta názvov od koreňa až k nemu.

## Udalosti a klávesy

| Kláves | Čo robí |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Presun, ako v zozname |
| Right | Otvorí vetvu a prejde na jej prvého potomka |
| Left | Prejde na rodičovský uzol |
| Backspace | Zatvorí vetvu rodiča, kurzor prejde naň |
| Space, `+`, `-` | Otvorí alebo zatvorí vetvu pod kurzorom |
| `*` | Otvorí všetky už načítané vetvy |
| Enter, dvojité kliknutie | Vyšle `ChosenEvent(node)` (`on_chosen` alebo `on_<id>_chosen` na rodičovi) |
| Ctrl+S alebo písanie | Rýchle hľadanie: ďalší názov, ktorý sa tak začína; `/` vstúpi do nájdenej vetvy, Esc ho ukončí |

Kliknutie na `[+]` riadka ho otvorí.

## Pozri tiež

- [`TreeView` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
