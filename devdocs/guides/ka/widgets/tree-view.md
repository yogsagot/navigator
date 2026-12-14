<!-- source: e94529c5565f -->
# TreeView

დასახელებული კვანძების ხე ტოტებით, რომლებიც იხსნება და იხურება: DOS Navigator-ის `TTreeView`. ის არის
[ListViewer](list-viewer.md), რომლის სტრიქონებიც ხილული კვანძებია, ამიტომ მას სიის ჩარჩო, კურსორი, გადახვევის ზოლი
და მაუსის ბორბალი აქვს; კვანძები ჩვეულებრივი `TreeNode` ობიექტებია, არასოდეს ვიჯეტები, და ტოტს შეუძლია თავისი
შვილები პირველი გახსნისას წაიკითხოს.

![პროექტის დირექტორიების ხე: „widgets“ გახსნილია, კურსორი „dialog“-ზეა](../../en/widgets/shots/tree-view.svg)

## მარკირებაში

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

თავად ხე Python-იდან გადაეცემა: მარკირებაში `root` დოკუმენტის ძირს ნიშნავს, ამიტომ სტრიქონი ამ თვისებას ვერ
დაასახელებს. მიეცით ის ხელით დაწერილ ნახევარში, `super().__init__()`-ის შემდეგ, ან იმისგან, ვინც დიალოგს ხსნის
(`dialog.tree.root = TreeNode(...)`). კვანძზე Enter აგზავნის მოვლენას `ChosenEvent`, რომელიც Python-ის ნახევარს
`on_tree_chosen`-ის სახით აღწევს:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python-ში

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

`select(node)` კვანძის ზემოთ ყველა ტოტს ხსნის და კურსორს მასზე აყენებს; `selected_node` კურსორის ქვეშ მყოფი კვანძია.
ტოტი დახურულისას `[+]`-ს აჩვენებს, გახსნილისას კი `[-]`-ს.

### შვილების წაკითხვა მოთხოვნისას

კვანძი, რომელსაც შვილების ნაცვლად `loader` აქვს მიცემული, მათ თავისი ტოტის პირველი გახსნისას კითხულობს: ასე
არიდებს თავს `/`-ზე დაფუძნებული დირექტორიების ხე მთელი დისკის წაკითხვას. `probe` პასუხობს კითხვას „აქვს კი
რამე?“ `[+]`-ისთვის, ყველას წაკითხვის გარეშე; მის გარეშე loader-იანი კვანძი `[+]`-ს აჩვენებს, სანამ არ გაიხსნება
და ცარიელი არ აღმოჩნდება.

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

ხისთვის, რომლის წაკითხვამაც შეიძლება დაიცადოს (სერვერი, მკვდარი მიმაგრების წერტილი), ხედზე დააყენეთ
`load_in_background` და `probe_in_background`: წაკითხვები ნაკადზე გადადის, ტოტი კი გახსნილი და ცარიელი ჩანს, სანამ
ისინი არ დასრულდება. ხედისთვის შეუმჩნევლად კვანძების შეცვლის შემდეგ (`node.forget()`, `node.set_children(...)`)
გამოიძახეთ `tree.refresh()`.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `root` | `None` | ზედა `TreeNode`. სხვის მინიჭება მას თავიდან აჩვენებს. |
| `collapsible` | `True` | იხსნება და იხურება თუ არა ტოტები (`[+]`, `[-]`); გამორთულისას მთელი ხე ყოველთვის ჩანს. |
| `type_to_search` | `True` | იწყებს თუ არა აკრეფა სწრაფ ძებნას; გამორთულისას მხოლოდ Ctrl+S იწყებს. |
| `load_in_background` | `False` | იკითხება თუ არა გახსნილი კვანძის შვილები ნაკადზე. |
| `probe_in_background` | `False` | სრულდება თუ არა გაუხსნელი კვანძის probe ნაკადზე. |
| `framed`, `cursor`, `page_keys`, `error` | | როგორც [ListViewer](list-viewer.md)-ისა. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` ინახავს `data`-ში იმას,
რასაც პროგრამა მას ჩამოკიდებს; `names()` სახელების ბილიკია ძირიდან მასამდე.

## მოვლენები და ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | გადაადგილება, როგორც სიაში |
| Right | ტოტის გახსნა და მის პირველ შვილზე გადასვლა |
| Left | მშობელ კვანძზე გადასვლა |
| Backspace | მშობლის ტოტის დახურვა, კურსორი მასზე გადადის |
| Space, `+`, `-` | კურსორის ქვეშ მყოფი ტოტის გახსნა ან დახურვა |
| `*` | უკვე წაკითხული ყველა ტოტის გახსნა |
| Enter, ორმაგი დაწკაპუნება | აგზავნის `ChosenEvent(node)`-ს (`on_chosen`, ან `on_<id>_chosen` მშობელზე) |
| Ctrl+S, ან აკრეფა | სწრაფი ძებნა: შემდეგი სახელი, რომელიც ასე იწყება; `/` ნაპოვნ ტოტში შედის, Esc ძებნას ამთავრებს |

სტრიქონის `[+]`-ზე დაწკაპუნება მას ხსნის.

## იხილეთ აგრეთვე

- [`TreeView` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
