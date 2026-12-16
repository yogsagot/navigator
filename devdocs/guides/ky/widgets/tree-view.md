<!-- source: e94529c5565f -->
# TreeView

Ачылып-жабылуучу бутактары бар, аталган түйүндөрдүн дарагы: DOS Navigator'дун `TTreeView`'у. Бул саптары көрүнүп
турган түйүндөр болгон [ListViewer](list-viewer.md), ошондуктан анда тизменин рамкасы, курсору, жылдыруу тилкеси жана
чычкандын дөңгөлөгү бар; түйүндөр жөнөкөй `TreeNode` объекттери, эч качан виджеттер эмес, жана бутак өзүнүн балдарын
биринчи жолу ачылганда окуй алат.

![Долбоордун каталогдорунун дарагы: «widgets» ачык, курсор «dialog» үстүндө](../../en/widgets/shots/tree-view.svg)

## Белгилөөдө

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

Дарактын өзү Python'дон берилет: белгилөөдө `root` документтин тамырын билдирет, ошондуктан сап бул касиетти атай
албайт. Аны кол менен жазылган жарымда, `super().__init__()`'тен кийин, же диалогду ачкан тараптан бериңиз
(`dialog.tree.root = TreeNode(...)`). Түйүндөгү Enter `ChosenEvent` жөнөтөт, ал Python жарымына `on_tree_chosen` болуп
жетет:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python'до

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

`select(node)` түйүндүн үстүндөгү ар бир бутакты ачат жана курсорду ага коёт; `selected_node` — курсордун астындагы
түйүн. Бутак жабык турганда `[+]`, ачык турганда `[-]` көрсөтөт.

### Балдарды суралганда окуу

Балдарынын ордуна `loader` берилген түйүн аларды бутагы биринчи жолу ачылганда окуйт; `/` тамырлуу каталогдор дарагы
бүт дискти окуудан ушинтип кутулат. `probe` `[+]` үчүн «анда бирөө барбы?» деген суроого баарын окубай жооп берет;
ал жок болсо, loader'и бар түйүн ачылып, бош экени аныкталганга чейин `[+]` көрсөтөт.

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

Окуулары күтө турган дарак үчүн (сервер, өлүк монтаждоо) көрүнүштө `load_in_background` жана `probe_in_background`
коюңуз: окуулар агымга өтөт, ал эми бутак алар келгенге чейин ачык жана бош көрүнөт. Көрүнүштүн аркасынан түйүндөрдү
өзгөрткөндөн кийин (`node.forget()`, `node.set_children(...)`) `tree.refresh()`'ти чакырыңыз.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `root` | `None` | Эң жогорку `TreeNode`. Башкасын ыйгаруу аны башынан көрсөтөт. |
| `collapsible` | `True` | Бутактар ачылып-жабылабы (`[+]`, `[-]`); өчүк болсо, бүт дарак дайыма көрсөтүлөт. |
| `type_to_search` | `True` | Терүү тез издөөнү баштайбы; өчүк болсо, аны Ctrl+S гана баштайт. |
| `load_in_background` | `False` | Ачылган түйүндүн балдары агымда окулабы. |
| `probe_in_background` | `False` | Ачыла элек түйүндүн probe'у агымда иштейби. |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md)'дикиндей. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` программа ага илген нерсени
`data`'да сактайт; `names()` — тамырдан ага чейинки аттардын жолу.

## Окуялар жана баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Тизмедегидей жылуу |
| Right | Бутакты ачуу жана анын биринчи баласына өтүү |
| Left | Ата түйүнгө өтүү |
| Backspace | Ата түйүндүн бутагын жабуу, курсор ага өтөт |
| Space, `+`, `-` | Курсордун астындагы бутакты ачуу же жабуу |
| `*` | Мурунтан окулган ар бир бутакты ачуу |
| Enter, кош чыкылдатуу | `ChosenEvent(node)` жөнөтүү (`on_chosen`, же атасында `on_<id>_chosen`) |
| Ctrl+S, же терүү | Тез издөө: ушундай башталган кийинки ат; `/` дал келген бутакка кирет, Esc аны бүтүрөт |

Саптын `[+]`'ун чыкылдатуу аны ачат.

## Ошондой эле караңыз

- [`TreeView` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
