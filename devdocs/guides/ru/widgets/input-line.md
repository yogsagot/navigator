<!-- source: c5da391243bf -->
# InputLine

Одна строка редактируемого текста с кареткой: `TInputLine` из Turbo Vision. Обычно она стоит в диалоге, часто внутри
[Field](field.md), который добавляет надпись и кнопку истории.

![Строка ввода в диалоге, содержащая «readme.txt»](../../en/widgets/shots/input-line.svg)

## В разметке

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` задаётся начальным значением, а не привязывается: виджет присваивает его при каждом нажатии клавиши. Задайте
начальный текст из Python (`dialog.new_name.value = "readme.txt"`) или именованным аргументом конструктора.

## На Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Читайте текст обратно в `accept()` или после того, как диалог ответил: `name.value`.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `value` | `""` | Текст. Задаётся начальным значением, не привязывается. |
| `max_length` | `0` | Самый длинный текст, который строка принимает; `0` -- без ограничения. |
| `password` | `False` | Показывает каждый символ как `*` и ничего из него не копирует. |

## Клавиши

| Клавиша | Что делает |
|---|---|
| Left, Right, Home, End | Перемещают каретку; Ctrl+Left/Right -- по словам; с Shift -- выделяют |
| Backspace, Delete | Удаляют символ или выделение |
| Ctrl+Insert, Ctrl+C | Копируют выделение |
| Shift+Insert, Ctrl+V | Вставляют |
| Down | Раскрывает историю, если она есть у строки |

Нажатие кнопки мыши ставит каретку под указатель, перетаскивание выделяет, а двойной щелчок выделяет слово.

## См. также

- [`InputLine` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
