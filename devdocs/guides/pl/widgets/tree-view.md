<!-- source: e94529c5565f -->
# TreeView

Drzewo nazwanych węzłów z gałęziami, które się otwierają i zamykają: `TTreeView` z DOS Navigatora. To
[ListViewer](list-viewer.md), którego wiersze to widoczne węzły, więc ma ramkę, kursor, pasek przewijania i obsługę
kółka myszy listy; węzły to zwykłe obiekty `TreeNode`, nigdy widżety, a gałąź może odczytać swoje dzieci przy
pierwszym otwarciu.

![Drzewo katalogów projektu, z otwartym „widgets” i kursorem na „dialog”](../../en/widgets/shots/tree-view.svg)

## W znacznikach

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

Samo drzewo przekazuje się z Pythona: `root` oznacza w znacznikach korzeń dokumentu, więc wiersz nie może nazwać tej
właściwości. Podaje się je w ręcznie pisanej połowie, po `super().__init__()`, albo z miejsca, które otwiera okno
dialogowe (`dialog.tree.root = TreeNode(...)`). Enter na węźle emituje `ChosenEvent`, które dociera do połowy w
Pythonie jako `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## W Pythonie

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

`select(node)` otwiera każdą gałąź nad węzłem i stawia na nim kursor; `selected_node` to węzeł pod kursorem. Gałąź
pokazuje `[+]`, gdy jest zamknięta, i `[-]`, gdy jest otwarta.

### Odczytywanie dzieci na żądanie

Węzeł, któremu zamiast dzieci podano `loader`, odczytuje je przy pierwszym otwarciu swojej gałęzi; tak drzewo
katalogów zakorzenione w `/` unika czytania całego dysku. `probe` odpowiada na pytanie „czy ma jakieś?” na potrzeby
`[+]`, bez odczytywania wszystkich; bez niego węzeł z `loader` pokazuje `[+]`, dopóki nie zostanie otwarty i okaże
się pusty.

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

Dla drzewa, którego odczyty mogą czekać (serwer, martwy punkt montowania), ustawia się na widoku `load_in_background`
i `probe_in_background`: odczyty idą do wątku, a gałąź jest pokazywana jako otwarta i pusta, dopóki nie dotrą. Po
zmianie węzłów za plecami widoku (`node.forget()`, `node.set_children(...)`) należy wywołać `tree.refresh()`.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `root` | `None` | Górny `TreeNode`. Przypisanie innego pokazuje go od góry. |
| `collapsible` | `True` | Czy gałęzie się otwierają i zamykają (`[+]`, `[-]`); wyłączone: całe drzewo jest zawsze pokazane. |
| `type_to_search` | `True` | Czy pisanie rozpoczyna szybkie wyszukiwanie; wyłączone: tylko Ctrl+S. |
| `load_in_background` | `False` | Czy dzieci otwartego węzła są odczytywane w wątku. |
| `probe_in_background` | `False` | Czy `probe` nieotwartego węzła działa w wątku. |
| `framed`, `cursor`, `page_keys`, `error` | | Jak w [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` trzyma w `data` to, co program
do niego podczepi; `names()` to ścieżka nazw od korzenia w dół do niego.

## Zdarzenia i klawisze

| Klawisz | Co robi |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Przesuwa, jak na liście |
| Right | Otwiera gałąź i przechodzi do jej pierwszego dziecka |
| Left | Przechodzi do węzła nadrzędnego |
| Backspace | Zamyka gałąź rodzica, kursor przechodzi na niego |
| Space, `+`, `-` | Otwiera lub zamyka gałąź pod kursorem |
| `*` | Otwiera każdą już odczytaną gałąź |
| Enter, dwuklik | Emituje `ChosenEvent(node)` (`on_chosen` albo `on_<id>_chosen` na rodzicu) |
| Ctrl+S lub pisanie | Szybkie wyszukiwanie: następna nazwa, która tak się zaczyna; `/` wchodzi do dopasowanej gałęzi, Esc je kończy |

Kliknięcie na `[+]` wiersza otwiera go.

## Zobacz też

- [`TreeView` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
