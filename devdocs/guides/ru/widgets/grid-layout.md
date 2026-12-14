<!-- source: 579f523063ca -->
# GridLayout

Потомки в равных ячейках, фиксированное число столбцов в ширину, заполняемых строка за строкой. Сама компоновка
ничего не рисует: она только размещает своих потомков, поэтому здесь она показана с цифровой клавиатурой из кнопок в
диалоге.

![Диалог с девятью кнопками в сетке три на три](../../en/widgets/shots/grid-layout.svg)

## В разметке

Потомки не получают `x`, `y` и размера: компоновка даёт каждому ячейку. Саму компоновку размещают, как любого другого
потомка диалога.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## На Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Потомок, добавленный позже (`keys.add(...)`) или скрытый (`button.visible = False`), заново раскладывает остальных:
скрытый потомок не получает ячейки.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `columns` | `1` | Сколько ячеек в строке. Строк столько, сколько нужно видимым потомкам. |
| `spacing` | `0` | Пустые ячейки между двумя столбцами и между двумя строками. |

Все столбцы одной ширины, все строки одной высоты; ячейки, оставшиеся от деления, достаются последним столбцам и
строкам. Объединения ячеек и размеров отдельных столбцов нет, а подсказки потомков `basis` и `grow` не учитываются.

## См. также

- [`GridLayout` в справочнике по библиотеке](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md#компоновки)
