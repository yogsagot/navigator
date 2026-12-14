<!-- source: e94529c5565f -->
# TreeView

Дерево именованных узлов с ветвями, которые раскрываются и сворачиваются: `TTreeView` из DOS Navigator. Это
[ListViewer](list-viewer.md), строки которого — показанные узлы, поэтому у него есть рамка, курсор, полоса прокрутки и
колесо списка; узлы — простые объекты `TreeNode`, а не виджеты, и ветвь может прочитать свои дочерние узлы, когда её
раскрывают впервые.

![Дерево каталогов проекта: «widgets» раскрыт, курсор на «dialog»](../../en/widgets/shots/tree-view.svg)

## В разметке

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

Само дерево передаётся из Python: `root` в разметке означает корень документа, поэтому строка разметки не может
назвать это свойство. Задайте его в написанной вручную половине, после `super().__init__()`, или там, где открывают
диалог (`dialog.tree.root = TreeNode(...)`). Enter на узле выпускает `ChosenEvent`, которое доходит до половины на
Python как `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## На Python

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

`select(node)` раскрывает все ветви над узлом и ставит на него курсор; `selected_node` — узел под курсором. Ветвь
показывает `[+]`, пока свёрнута, и `[-]`, пока раскрыта.

### Чтение дочерних узлов по запросу

Узел, которому вместо дочерних узлов дан `loader`, читает их, когда его ветвь раскрывают впервые; так дерево
каталогов с корнем в `/` избегает чтения всего диска. `probe` отвечает на вопрос «есть ли они?» для `[+]`, не читая
их все; без него узел с загрузчиком показывает `[+]`, пока его не раскроют и не обнаружат, что он пуст.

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

Для дерева, чтения которого могут ждать (сервер, мёртвая точка монтирования), установите у представления
`load_in_background` и `probe_in_background`: чтения уходят в поток, а ветвь показывается раскрытой и пустой, пока
они не завершатся. После изменения узлов в обход представления (`node.forget()`, `node.set_children(...)`) вызовите
`tree.refresh()`.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `root` | `None` | Верхний `TreeNode`. Если присвоить другой, он показывается с самого верха. |
| `collapsible` | `True` | Раскрываются ли и сворачиваются ветви (`[+]`, `[-]`); если выключено, всё дерево показывается всегда. |
| `type_to_search` | `True` | Начинает ли ввод текста быстрый поиск; если выключено, его начинает только Ctrl+S. |
| `load_in_background` | `False` | Читаются ли дочерние узлы раскрытого узла в потоке. |
| `probe_in_background` | `False` | Выполняется ли проба нераскрытого узла в потоке. |
| `framed`, `cursor`, `page_keys`, `error` | | Как у [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` хранит в `data` всё, что
программа к нему прикрепляет; `names()` — путь из имён от корня до узла.

## События и клавиши

| Клавиша | Что делает |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Перемещение, как в списке |
| Right | Раскрыть ветвь и перейти к её первому дочернему узлу |
| Left | Перейти к родительскому узлу |
| Backspace | Свернуть ветвь родителя, курсор переходит на него |
| Space, `+`, `-` | Раскрыть или свернуть ветвь под курсором |
| `*` | Раскрыть все уже прочитанные ветви |
| Enter, двойной щелчок | Выпустить `ChosenEvent(node)` (`on_chosen` или `on_<id>_chosen` у родителя) |
| Ctrl+S или ввод текста | Быстрый поиск: следующее имя, которое так начинается; `/` входит в найденную ветвь, Esc завершает поиск |

Щелчок по `[+]` строки раскрывает её.

## См. также

- [`TreeView` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
