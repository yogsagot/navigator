<!-- source: c5561b764015 -->
# HorizontalLayout

Дочерние элементы рядом, слева направо, каждый высотой с компоновку. Компоновка сама вычисляет ширину каждого
дочернего элемента, поэтому они не принимают `x`, `width` или `anchors`: каждый просит место подсказками стиля `basis`
и `grow`. Сама компоновка ничего не рисует.

![Строка поиска: метка, строка ввода, занимающая остальное, и кнопка](../../en/widgets/shots/horizontal-layout.svg)

## В разметке

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Растяните диалог, и растёт только строка ввода. Дочерний элемент, который ничего не указывает, имеет `grow: 1` и
поровну делит оставшееся с соседями. Правило таблицы стилей задаёт это сразу для целого класса:
`Dialog Button { basis: 10; grow: 0 }`.

Каждый дочерний элемент высотой с компоновку. Ряд высотой в одну строку, поэтому кнопка `flat`: тени кнопки нужна
вторая строка.

## На Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Для уже созданного виджета `merge_style({"basis": 10, "grow": 0})` добавляет подсказки к тому, что у него есть.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `spacing` | `0` | Пустые ячейки между двумя видимыми дочерними элементами. |
| `justify` | `"start"` | `start`, `center` или `end`: где стоят дочерние элементы, когда ни один не растёт и они не заполняют строку. |

Каждый дочерний элемент несёт две подсказки стиля, которые читает компоновка:

| Подсказка | По умолчанию | Что это |
|---|---|---|
| `basis` | `0` | Ячейки, которые просит дочерний элемент; выделяются первыми, по порядку. |
| `grow` | `1` | Его вес в том, что остаётся после того как выделены все запрошенные ячейки; `0` оставляет его при запрошенном размере. |

Скрытый дочерний элемент не получает ни места, ни промежутка. Смена стиля или скрытие дочернего элемента заново
располагает остальные.

## См. также

- [`HorizontalLayout` в справочнике по библиотеке](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md#компоновки)
