<!-- source: 5cc31465d886 -->
# ChoiceField

Подпись, [ChoiceLine](choice-line.md) и кнопка `▐↓▌`, раскрывающая варианты выбора, в одной строке: [Field](field.md),
значение которого может быть только одним из фиксированного списка. Только разметка: `HorizontalLayout` из трёх
элементов.

![Два поля выбора в диалоге: владелец «root» и группа «staff»](../../en/widgets/shots/choice-field.svg)

## В разметке

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## На Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` и `choices` — псевдонимы свойств строки и кнопки, так что вызывающему коду не нужно лезть внутрь:
`dialog.owner.value`. Псевдоним достигает своей цели только после того, как поле построило дочерние элементы, поэтому
задавайте их после создания поля, а не как именованные аргументы конструктора.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `label_text` | `""` | Подпись с одной буквой `~A~`, переводящей фокус в строку. |
| `label_width` | `12` | Сколько столбцов подпись занимает перед строкой. |
| `value` | `""` | Текст в строке: один из `choices` или то, чем её заполнили. |
| `choices` | `[]` | Что раскрывает кнопка. |
| `key` | `""` | Что поле редактирует, по имени, для страницы, которая заполняет и собирает свои поля. |

Высота поля — одна строка; не пишите под ним `height: 1`. Дочерние элементы — `caption`, `entry` и `history`.

## Клавиши

Как у [ChoiceLine](choice-line.md): любая клавиша, кроме Tab, Shift+Tab, Esc, Up, Down и Alt+буква, раскрывает список,
а печатаемая ещё и ищет в нём. Alt с буквой подписи переводит клавиатуру в строку.

## См. также

- [`ChoiceField` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
