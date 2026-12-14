<!-- source: e94529c5565f -->
# TreeView

Elnevezett csomópontok fája, ágakkal, amelyek kinyílnak és bezárulnak: a DOS Navigator `TTreeView` osztálya. Ez egy
[ListViewer](list-viewer.md), amelynek sorai a látható csomópontok, így megvan benne a lista kerete, kurzora,
görgetősávja és görgője; a csomópontok egyszerű `TreeNode` objektumok, soha nem widgetek, és egy ág az első
kinyitásakor is beolvashatja a gyermekeit.

![Egy projekt könyvtárainak fája, a „widgets” nyitva, a kurzor a „dialog” elemen](../../en/widgets/shots/tree-view.svg)

## A jelölőnyelvben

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

Magát a fát Pythonból adják át: a jelölésben a `root` a dokumentum gyökerét jelenti, így egy sor nem nevezheti meg a
tulajdonságot. Adja meg a kézzel írt felében, a `super().__init__()` után, vagy abból, aki a párbeszédablakot
megnyitja (`dialog.tree.root = TreeNode(...)`). Az Enter egy csomóponton `ChosenEvent` eseményt bocsát ki, amely
`on_tree_chosen` néven jut el a Python-félhez:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Pythonban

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

A `select(node)` minden ágat kinyit egy csomópont fölött, és ráállítja a kurzort; a `selected_node` a kurzor alatti
csomópont. Egy ág zárva `[+]`, nyitva `[-]` jelet mutat.

### A gyermekek kiolvasása kérésre

Az a csomópont, amely a gyermekei helyett `loader` értéket kap, az ága első kinyitásakor olvassa be őket; így kerüli
el egy `/` gyökerű könyvtárfa, hogy az egész lemezt beolvassa. Egy `probe` a `[+]` jelhez megválaszolja, hogy
„van-e egyáltalán?”, anélkül hogy mindet beolvasná; enélkül egy betöltővel rendelkező csomópont addig mutat `[+]`
jelet, amíg ki nem nyitják és üresnek nem bizonyul.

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

Olyan fához, amelynek beolvasásai várakozhatnak (egy szerver, egy halott csatolási pont), állítsa be a nézeten a
`load_in_background` és a `probe_in_background` értéket: a beolvasások egy szálra kerülnek, és egy ág nyitottnak és
üresnek látszik, amíg meg nem érkeznek. Ha a nézet háta mögött módosítja a csomópontokat (`node.forget()`,
`node.set_children(...)`), hívja meg a `tree.refresh()` metódust.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `root` | `None` | A legfelső `TreeNode`. Egy másik hozzárendelése azt mutatja a tetejétől. |
| `collapsible` | `True` | Kinyílnak és bezárulnak-e az ágak (`[+]`, `[-]`); kikapcsolva mindig az egész fa látszik. |
| `type_to_search` | `True` | A gépelés elindítja-e a gyorskeresést; kikapcsolva csak a Ctrl+S indítja. |
| `load_in_background` | `False` | Egy kinyitott csomópont gyermekei szálon olvasódnak-e be. |
| `probe_in_background` | `False` | Egy ki nem nyitott csomópont próbája szálon fut-e. |
| `framed`, `cursor`, `page_keys`, `error` | | Ahogy a [ListViewer](list-viewer.md) esetében. |

A `TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` a `data` értékben tartja
azt, amit a program ráakaszt; a `names()` a nevek útvonala a gyökértől lefelé hozzá.

## Események és billentyűk

| Billentyű | Mit csinál |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Mozgás, mint egy listában |
| Right | Kinyitja az ágat, és az első gyermekére lép |
| Left | A szülőcsomópontra lép |
| Backspace | Bezárja a szülő ágát, a kurzor rá kerül |
| Space, `+`, `-` | Kinyitja vagy bezárja a kurzor alatti ágat |
| `*` | Kinyit minden már beolvasott ágat |
| Enter, dupla kattintás | `ChosenEvent(node)` eseményt bocsát ki (`on_chosen`, vagy a szülőn `on_<id>_chosen`) |
| Ctrl+S, vagy gépelés | A gyorskeresés: a következő név, amely így kezdődik; a `/` belép az egyező ágba, az Esc befejezi |

Egy sor `[+]` jelére kattintva kinyílik.

## Lásd még

- [`TreeView` a könyvtári referenciában](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
