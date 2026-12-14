<!-- source: c47ab470ac06 -->
# DockLayout

Дочерние элементы, прикреплённые к краям, и всё, что осталось посередине, заполнено. Каждый дочерний элемент
указывает, к какому краю, своей подсказкой стиля `dock`, а толщину -- своим `basis`. Сама компоновка ничего не
рисует; здесь она держит два списка и две строки текста в диалоге.

![Диалог со строкой, прикреплённой сверху, строкой снизу, списком слева и списком, заполняющим остальное](../../en/widgets/shots/dock-layout.svg)

## В разметке

Подсказки пишутся в блоке `style:` дочернего элемента. Краевые дочерние элементы отрезают свои полосы от того, что
осталось, в том порядке, в каком идут, так что первый `top` -- самый верхний, а `left` после него начинается ниже
него.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## На Python

Те же подсказки задаются через `merge_style` -- словарём или строкой объявлений:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Подсказки, читаемые с каждого дочернего элемента

| Подсказка | По умолчанию | Что это |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` или `none`. |
| `basis` | `0` | Толщина дочернего элемента у его края: строки для `top` и `bottom`, столбцы для `left` и `right`. |

- Каждый дочерний элемент `fill` получает **один и тот же** оставшийся прямоугольник, так что несколько таких -- это
  слои, и более поздний рисуется поверх более раннего; они размещаются после всех краевых, где бы ни стояли среди
  дочерних элементов.
- `none` не трогает геометрию дочернего элемента: для того, что плавает поверх остального.
- Скрытый дочерний элемент не получает полосы, и остальные занимают его место.

У компоновки нет собственных свойств.

## См. также

- [`DockLayout` в справочнике по библиотеке](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md#компоновки)
