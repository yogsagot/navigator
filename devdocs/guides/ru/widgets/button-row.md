<!-- source: ae6b7e0dd26f -->
# ButtonRow

Собственный ряд кнопок диалога: все кнопки одной ширины, через две клетки, по центру. Это
[HorizontalLayout](horizontal-layout.md), который расставляет кнопки, которые диалогу иначе пришлось бы
расставлять вручную.

![Диалог с собственным рядом из трёх кнопок: Заменить, Пропуск и Отмена](../../en/widgets/shots/button-row.svg)

## В разметке

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` убирает собственные кнопки диалога OK и Отмена; вместо них `buttons_row` перечисляет эти, так что
в порядке обхода по Tab они идут последними, как шли бы собственные кнопки диалога.

## На Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `button_width` | `11` | Сколько клеток получает каждая кнопка (девять на лицевую часть и метки, одна на тень, одна на зазор); `0` задаёт каждой размер по её надписи. |
| `spacing` | `2` | Клетки между двумя кнопками. |
| `justify` | `"center"` | Где стоит ряд; ничто не растягивается, поэтому кнопки остаются по центру. |

Ряд высотой в две строки, если не указано иное. Собственные `basis` (и `grow`) дочернего элемента в его `style:`
важнее, чем `button_width`, а скрытая кнопка уступает своё место, чтобы остальные оставались по центру.

## См. также

- [`ButtonRow` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
