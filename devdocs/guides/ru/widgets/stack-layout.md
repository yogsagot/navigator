<!-- source: 420e7b47ef62 -->
# StackLayout

Все дочерние элементы на всю площадь, один поверх другого. Порядок дочерних элементов задаёт, как они складываются в
стопку: первый рисуется первым. Сама компоновка ничего не рисует. Показывайте по одному слою за раз, привязывая
`visible` остальных; здесь переключатели выбирают, какой список показывает стопка.

![Диалог с двумя переключателями над списком: стопка показывает список, выбранный первым переключателем](../../en/widgets/shots/stack-layout.svg)

## В разметке

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## На Python

`bind` — это то, во что компилируется строка разметки вроде `visible: view.value == 0`:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

Скрытый слой исключается из отрисовки и из порядка обхода, так что клавиатура попадает только в показанный.

## Свойства

У компоновки нет собственных свойств, а подсказки `basis` и `grow` её дочерних элементов игнорируются: слою не о чем
просить. Каждый видимый дочерний элемент получает весь прямоугольник компоновки.

## См. также

- [`StackLayout` в справочнике по библиотеке](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), который показывает по одной странице за раз под вкладками
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Реактивные значения](../04-reactive.md)
