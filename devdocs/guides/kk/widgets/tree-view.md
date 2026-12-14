<!-- source: e94529c5565f -->
# TreeView

Тармақтары ашылып-жабылатын, аттары бар түйіндер ағашы: DOS Navigator-дың `TTreeView`-і. Бұл -- жолдары көрсетіліп тұрған түйіндер болатын [ListViewer](list-viewer.md), сондықтан онда тізімнің жақтауы, меңзері, айналдыру жолағы және дөңгелегі бар; түйіндер -- қарапайым `TreeNode` нысандары, ешқашан виджеттер емес, ал тармақ өзінің еншілес түйіндерін ол алғаш ашылғанда оқи алады.

![Жобаның каталогтар ағашы: «widgets» ашық, меңзер «dialog» үстінде](../../en/widgets/shots/tree-view.svg)

## Белгілеуде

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

Ағаштың өзі Python-нан беріледі: белгілеуде `root` құжаттың түбірін білдіреді, сондықтан жол бұл қасиетті атай алмайды. Оны қолмен жазылған жартысында, `super().__init__()` кейін, немесе диалог терезесін ашатын код арқылы беріңіз (`dialog.tree.root = TreeNode(...)`). Түйінде Enter басу `ChosenEvent` жібереді, ол Python жартысына `on_tree_chosen` ретінде жетеді:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python-да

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

`select(node)` түйіннің үстіндегі әр тармақты ашады және меңзерді соған қояды; `selected_node` -- меңзердің астындағы түйін. Тармақ жабық кезде `[+]`, ашық кезде `[-]` көрсетеді.

### Еншілес түйіндерді сұралғанда оқу

Еншілес түйіндерінің орнына `loader` берілген түйін оларды өз тармағы алғаш ашылғанда оқиды; `/` түбірлі каталогтар ағашы бүкіл дискіні оқымауы осылай жасалады. `probe` бәрін оқымай-ақ `[+]` үшін «оның еншілес түйіндері бар ма?» деген сұраққа жауап береді; ол болмаса, жүктеушісі бар түйін ашылып, бос екені анықталғанша `[+]` көрсетеді.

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

Оқуы күттіруі мүмкін ағаш үшін (сервер, жауап бермейтін тіркеме) көріністе `load_in_background` және `probe_in_background` орнатыңыз: оқулар ағынға (thread) жіберіледі, ал олар келгенше тармақ ашық және бос болып көрсетіледі. Көріністің білуінсіз түйіндерді өзгерткеннен кейін (`node.forget()`, `node.set_children(...)`) `tree.refresh()` шақырыңыз.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `root` | `None` | Ең жоғарғы `TreeNode`. Басқасын меншіктеу оны басынан бастап көрсетеді. |
| `collapsible` | `True` | Тармақтар ашылып-жабыла ма (`[+]`, `[-]`); өшірулі болса, бүкіл ағаш әрқашан көрсетіледі. |
| `type_to_search` | `True` | Теру жылдам іздеуді бастай ма; өшірулі болса, тек Ctrl+S бастайды. |
| `load_in_background` | `False` | Ашылған түйіннің еншілес түйіндері ағында оқыла ма. |
| `probe_in_background` | `False` | Ашылмаған түйіннің `probe` функциясы ағында орындала ма. |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md)-дегідей. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` бағдарлама оған ілетін кез келген нәрсені `data` ішінде сақтайды; `names()` -- түбірден оған дейінгі аттар жолы.

## Оқиғалар мен пернелер

| Перне | Не істейді |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Тізімдегідей жылжиды |
| Right | Тармақты ашып, оның бірінші еншілес түйініне өтеді |
| Left | Ата-ана түйінге өтеді |
| Backspace | Ата-ана тармағын жабады, меңзер соның үстіне келеді |
| Space, `+`, `-` | Меңзердің астындағы тармақты ашады немесе жабады |
| `*` | Әлдеқашан оқылған әр тармақты ашады |
| Enter, қос шерту | `ChosenEvent(node)` жібереді (`on_chosen` немесе ата-ана виджеттегі `on_<id>_chosen`) |
| Ctrl+S немесе теру | Жылдам іздеу: осылай басталатын келесі атау; `/` сәйкес келген тармақтың ішіне кіреді, Esc іздеуді аяқтайды |

Жолдың `[+]` белгісін шерту оны ашады.

## Сондай-ақ қараңыз

- [`TreeView` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
