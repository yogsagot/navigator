<!-- source: 5cc31465d886 -->
# ChoiceField

Натпис, [ChoiceLine](choice-line.md) и дугме `▐↓▌` које отвара списак њених избора, у једном реду:
[Field](field.md) чија вредност може бити само једна са сталног списка. Само означавање, `HorizontalLayout` од три
дела.

![Два поља избора у дијалогу, власник „root“ и група „staff“](../../en/widgets/shots/choice-field.svg)

## У означавању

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

## У Python-у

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

`value` и `choices` су алијаси својстава реда и дугмета, па позивалац никад не посеже унутра:
`dialog.owner.value`. Алијас стиже до свог циља тек када поље изгради своју децу, па их поставите после
конструисања, а не као именоване аргументе конструктора.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `label_text` | `""` | Натпис, са једним словом `~A~` које даје фокус реду. |
| `label_width` | `12` | Колоне које натпис заузима испред реда. |
| `value` | `""` | Текст у реду: један од `choices` или оно чиме је попуњен на почетку. |
| `choices` | `[]` | Оно што дугме отвара. |
| `key` | `""` | Оно што уређује, по имену, за страницу која попуњава и сакупља своја поља. |

Високо је један ред; не пишите `height: 1` испод њега. Деца су `caption`, `entry` и `history`.

## Тастери

Као код [ChoiceLine](choice-line.md): сваки тастер осим Tab, Shift+Tab, Esc, Up, Down и Alt+слово отвара списак, а
тастер са знаком га претражује. Alt и слово натписа стављају тастатуру у ред.

## Видети такође

- [`ChoiceField` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
