<!-- source: e94529c5565f -->
# TreeView

Nimeliste sõlmede puu, mille harud avanevad ja sulguvad: DOS Navigatori `TTreeView`. See on
[ListViewer](list-viewer.md), mille ridadeks on nähtavad sõlmed, nii et sellel on loendi raam, kursor, kerimisriba ja
hiireratas; sõlmed on tavalised `TreeNode`-objektid, mitte kunagi vidinad, ja haru võib oma lapsed lugeda esimesel
avamisel.

![Projekti kataloogide puu, kus „widgets“ on avatud ja kursor on real „dialog“](../../en/widgets/shots/tree-view.svg)

## Märgistuses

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

Puu ise antakse Pythonist: `root` tähendab märgistuses dokumendi juurt, seega ei saa rida seda omadust nimetada. Andke
see käsitsi kirjutatud pooles pärast `super().__init__()`-i või sellelt, kes dialoogiakna avab
(`dialog.tree.root = TreeNode(...)`). Enter sõlmel saadab sündmuse `ChosenEvent`, mis jõuab Pythoni poolde kui
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Pythonis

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

`select(node)` avab iga sõlme kohal oleva haru ja paneb kursori sellele; `selected_node` on kursori all olev sõlm.
Haru näitab suletuna `[+]` ja avatuna `[-]`.

### Laste lugemine küsimise peale

Sõlm, millele on laste asemel antud `loader`, loeb need oma haru esimesel avamisel; nii väldib juurega `/`
kataloogipuu kogu ketta lugemist. `probe` vastab `[+]` jaoks küsimusele „kas tal on lapsi?“ ilma neid kõiki lugemata;
ilma selleta näitab laadijaga sõlm `[+]`, kuni see avatakse ja leitakse tühi olevat.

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

Puu jaoks, mille lugemine võib oodata (server, surnud ühenduspunkt), seadke vaatele `load_in_background` ja
`probe_in_background`: lugemine läheb lõimele ja haru on avatud ja tühi, kuni tulemused saabuvad. Pärast sõlmede
muutmist vaate selja taga (`node.forget()`, `node.set_children(...)`) kutsuge välja `tree.refresh()`.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `root` | `None` | Ülemine `TreeNode`. Teise omistamine näitab seda ülevalt alates. |
| `collapsible` | `True` | Kas harud avanevad ja sulguvad (`[+]`, `[-]`); väljas olles on alati näha kogu puu. |
| `type_to_search` | `True` | Kas trükkimine alustab kiirotsingut; väljas olles teeb seda ainult Ctrl+S. |
| `load_in_background` | `False` | Kas avatud sõlme lapsed loetakse lõimes. |
| `probe_in_background` | `False` | Kas avamata sõlme laste kontroll käivitatakse lõimes. |
| `framed`, `cursor`, `page_keys`, `error` | | Nagu klassil [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` hoiab väljal `data` kõike, mida
programm sellele riputab; `names()` on nimede tee juurest selle sõlmeni.

## Sündmused ja klahvid

| Klahv | Mida see teeb |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Liigub, nagu loendis |
| Right | Avab haru ja läheb selle esimesele lapsele |
| Left | Läheb vanemsõlmele |
| Backspace | Sulgeb vanema haru, kursor liigub sellele |
| Space, `+`, `-` | Avab või sulgeb kursori all oleva haru |
| `*` | Avab kõik juba loetud harud |
| Enter, topeltklõps | Saadab sündmuse `ChosenEvent(node)` (`on_chosen` või vanemal `on_<id>_chosen`) |
| Ctrl+S või trükkimine | Kiirotsing: järgmine nimi, mis nii algab; `/` läheb leitud harusse, Esc lõpetab selle |

Klõps rea `[+]`-il avab selle.

## Vaata ka

- [`TreeView` teegi teatmikus](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
