<!-- source: e94529c5565f -->
# TreeView

Pavadintų mazgų medis, kurio šakos atsiveria ir užsiveria: DOS Navigator `TTreeView`. Tai
[ListViewer](list-viewer.md), kurio eilutės yra rodomi mazgai, todėl jis turi sąrašo rėmelį, žymeklį, slinkties
juostą ir ratuką; mazgai yra paprasti `TreeNode` objektai, niekada ne valdikliai, o šaka gali nuskaityti savo vaikus
tą kartą, kai ji pirmą kartą atveriama.

![Projekto katalogų medis: „widgets“ atvertas, žymeklis ties „dialog“](../../en/widgets/shots/tree-view.svg)

## Žymėjime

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

Patį medį pateikia Python: žymėjime `root` reiškia dokumento šakninį elementą, todėl eilutė negali įvardyti šios
savybės. Nurodykite jį ranka rašytoje pusėje po `super().__init__()` arba ten, kur dialogo langas atveriamas
(`dialog.tree.root = TreeNode(...)`). Enter ant mazgo siunčia `ChosenEvent`, kuris Python pusę pasiekia kaip
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python kalba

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

`select(node)` atveria visas šakas virš mazgo ir perkelia žymeklį ant jo; `selected_node` yra mazgas po žymekliu.
Užverta šaka rodo `[+]`, atverta – `[-]`.

### Vaikų nuskaitymas paprašius

Mazgas, kuriam vietoj vaikų duotas `loader`, juos nuskaito, kai jo šaka pirmą kartą atveriama: taip nuo `/`
prasidedantis katalogų medis išvengia viso disko nuskaitymo. `probe` atsako į klausimą „ar jų yra?“ dėl `[+]`, jų
visų nenuskaitydamas; be jo mazgas su `loader` rodo `[+]`, kol yra atveriamas ir randamas tuščias.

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

Medžiui, kurio nuskaitymas gali užtrukti (serveris, neatsakantis prijungimo taškas), nustatykite rodinyje
`load_in_background` ir `probe_in_background`: nuskaitymai atliekami gijoje, o šaka rodoma atverta ir tuščia, kol
jie baigiasi. Pakeitę mazgus rodiniui nežinant (`node.forget()`, `node.set_children(...)`), iškvieskite
`tree.refresh()`.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `root` | `None` | Viršutinis `TreeNode`. Priskyrus kitą, jis rodomas nuo viršaus. |
| `collapsible` | `True` | Ar šakos atsiveria ir užsiveria (`[+]`, `[-]`); išjungus visas medis rodomas visada. |
| `type_to_search` | `True` | Ar rašymas pradeda greitąją paiešką; išjungus ją pradeda tik Ctrl+S. |
| `load_in_background` | `False` | Ar atverto mazgo vaikai nuskaitomi gijoje. |
| `probe_in_background` | `False` | Ar neatverto mazgo `probe` vykdomas gijoje. |
| `framed`, `cursor`, `page_keys`, `error` | | Kaip [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` laiko `data` viską, ką
programa prie jo prikabina; `names()` yra pavadinimų kelias nuo šaknies iki jo.

## Įvykiai ir klavišai

| Klavišas | Ką jis daro |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Juda kaip sąraše |
| Right | Atveria šaką ir pereina prie jos pirmojo vaiko |
| Left | Pereina prie tėvinio mazgo |
| Backspace | Užveria tėvinio mazgo šaką ir perkelia žymeklį ant jo |
| Space, `+`, `-` | Atveria arba užveria šaką po žymekliu |
| `*` | Atveria visas jau nuskaitytas šakas |
| Enter, dvigubas spustelėjimas | Siunčia `ChosenEvent(node)` (`on_chosen` arba tėviniame valdiklyje `on_<id>_chosen`) |
| Ctrl+S arba rašymas | Greitoji paieška: kitas taip prasidedantis pavadinimas; `/` įeina į rastą šaką, Esc ją baigia |

Spustelėjus eilutės `[+]`, šaka atveriama.

## Taip pat žr.

- [`TreeView` bibliotekos žinyne](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
