<!-- source: e94529c5565f -->
# TreeView

Ένα δέντρο από κόμβους με όνομα, με κλάδους που ανοίγουν και κλείνουν: το `TTreeView` του DOS Navigator. Είναι ένα
[ListViewer](list-viewer.md) του οποίου οι γραμμές είναι οι ορατοί κόμβοι, οπότε έχει το περίγραμμα, τον δρομέα, τη
γραμμή κύλισης και τη ροδέλα της λίστας· οι κόμβοι είναι απλά αντικείμενα `TreeNode`, ποτέ widget, και ένας κλάδος
μπορεί να διαβάσει τα παιδιά του την πρώτη φορά που ανοίγει.

![Ένα δέντρο με τους καταλόγους ενός έργου, με το «widgets» ανοιχτό και τον δρομέα στο «dialog»](../../en/widgets/shots/tree-view.svg)

## Σε σήμανση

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

Το ίδιο το δέντρο δίνεται από την Python: στη σήμανση το `root` σημαίνει τη ρίζα του εγγράφου, οπότε μια γραμμή δεν
μπορεί να ονομάσει την ιδιότητα. Δώστε το στο μισό γραμμένο με το χέρι, μετά το `super().__init__()`, ή από όποιον
ανοίγει τον διάλογο (`dialog.tree.root = TreeNode(...)`). Το Enter σε έναν κόμβο εκπέμπει ένα `ChosenEvent`, που
φτάνει στο μισό της Python ως `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Σε Python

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

Το `select(node)` ανοίγει κάθε κλάδο πάνω από έναν κόμβο και βάζει τον δρομέα πάνω του· το `selected_node` είναι ο
κόμβος κάτω από τον δρομέα. Ένας κλάδος δείχνει `[+]` όσο είναι κλειστός και `[-]` όσο είναι ανοιχτός.

### Ανάγνωση των παιδιών όταν ζητηθούν

Ένας κόμβος που παίρνει έναν `loader` αντί για τα παιδιά του τα διαβάζει την πρώτη φορά που ανοίγει ο κλάδος του·
έτσι ένα δέντρο καταλόγων με ρίζα το `/` αποφεύγει να διαβάσει ολόκληρο τον δίσκο. Ένα `probe` απαντά στο «έχει
καθόλου;» για το `[+]` χωρίς να τα διαβάσει όλα· χωρίς αυτό, ένας κόμβος με loader δείχνει `[+]` μέχρι να ανοίξει
και να βρεθεί άδειος.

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

Για ένα δέντρο του οποίου οι αναγνώσεις μπορεί να καθυστερήσουν (ένας διακομιστής, ένα νεκρό σημείο προσάρτησης),
ορίστε τα `load_in_background` και `probe_in_background` στην προβολή: οι αναγνώσεις πηγαίνουν σε ένα νήμα, και ένας
κλάδος εμφανίζεται ανοιχτός και άδειος μέχρι να φτάσουν. Αφού αλλάξετε τους κόμβους πίσω από την πλάτη της προβολής
(`node.forget()`, `node.set_children(...)`), καλέστε το `tree.refresh()`.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `root` | `None` | Ο πάνω `TreeNode`. Η ανάθεση άλλου τον δείχνει από την αρχή. |
| `collapsible` | `True` | Αν οι κλάδοι ανοίγουν και κλείνουν (`[+]`, `[-]`)· όταν είναι ανενεργό, εμφανίζεται πάντα ολόκληρο το δέντρο. |
| `type_to_search` | `True` | Αν η πληκτρολόγηση ξεκινά τη γρήγορη αναζήτηση· όταν είναι ανενεργό, την ξεκινά μόνο το Ctrl+S. |
| `load_in_background` | `False` | Αν τα παιδιά ενός κόμβου που ανοίγει διαβάζονται σε νήμα. |
| `probe_in_background` | `False` | Αν το probe ενός κόμβου που δεν έχει ανοίξει εκτελείται σε νήμα. |
| `framed`, `cursor`, `page_keys`, `error` | | Όπως στο [ListViewer](list-viewer.md). |

Το `TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` κρατά στο `data` ό,τι του
κρεμάει το πρόγραμμα· το `names()` είναι η διαδρομή ονομάτων από τη ρίζα ως αυτόν.

## Συμβάντα και πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Μετακίνηση, όπως σε μια λίστα |
| Right | Ανοίγει τον κλάδο και πηγαίνει στο πρώτο παιδί του |
| Left | Πηγαίνει στον γονικό κόμβο |
| Backspace | Κλείνει τον κλάδο του γονέα, με τον δρομέα πάνω του |
| Space, `+`, `-` | Ανοίγει ή κλείνει τον κλάδο κάτω από τον δρομέα |
| `*` | Ανοίγει κάθε κλάδο που έχει ήδη διαβαστεί |
| Enter, διπλό κλικ | Εκπέμπει `ChosenEvent(node)` (`on_chosen`, ή `on_<id>_chosen` στον γονέα) |
| Ctrl+S ή πληκτρολόγηση | Η γρήγορη αναζήτηση: το επόμενο όνομα που αρχίζει έτσι· το `/` μπαίνει στον κλάδο που ταίριαξε, το Esc την τερματίζει |

Ένα κλικ στο `[+]` μιας γραμμής την ανοίγει.

## Δείτε επίσης

- [`TreeView` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
