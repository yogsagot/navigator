<!-- source: 5cc31465d886 -->
# ChoiceField

Надпис, [ChoiceLine](choice-line.md) і кнопка `▐↓▌`, що розгортає варіанти вибору, в одному рядку: [Field](field.md), значенням якого може бути лише один елемент фіксованого списку. Лише розмітка, `HorizontalLayout` із трьох віджетів.

![Два поля вибору в діалозі: власник "root" і група "staff"](../../en/widgets/shots/choice-field.svg)

## У розмітці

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

## У Python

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

`value` і `choices` — псевдоніми властивостей рядка й кнопки, тож код, що викликає, ніколи не лізе всередину: `dialog.owner.value`. Псевдонім досягає своєї цілі лише тоді, коли поле вже побудувало дочірні віджети, тому задавайте їх після створення поля, а не як ключові аргументи конструктора.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `label_text` | `""` | Надпис з однією літерою `~A~`, яка переводить фокус на рядок. |
| `label_width` | `12` | Кількість колонок, які займає надпис перед рядком. |
| `value` | `""` | Текст у рядку: один із `choices` або те, чим його заповнено спочатку. |
| `choices` | `[]` | Що розгортає кнопка. |
| `key` | `""` | Що поле редагує, за назвою, для сторінки, яка заповнює й збирає свої поля. |

Висота поля — один рядок; не пишіть під ним `height: 1`. Дочірні віджети — `caption`, `entry` і `history`.

## Клавіші

Як у [ChoiceLine](choice-line.md): будь-яка клавіша, крім Tab, Shift+Tab, Esc, Up, Down та Alt+літери, розгортає список, а друкована ще й шукає в ньому. Alt і літера надпису переводять клавіатуру на рядок.

## Див. також

- [`ChoiceField` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
