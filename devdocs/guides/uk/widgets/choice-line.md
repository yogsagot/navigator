<!-- source: ff1567019586 -->
# ChoiceLine

Рядок, у який вибирають, а не вводять: його текст може походити лише з фіксованого списку, який розгортає кнопка `▐↓▌` поруч. Він виглядає і бере фокус так само, як [InputLine](input-line.md), тож помилитися під час введення неможливо. Більшість діалогів використовує його через [ChoiceField](choice-field.md), який додає надпис і кнопку.

![Рядок вибору зі значенням «root» і кнопкою розгортання](../../en/widgets/shots/choice-line.svg)

## У розмітці

Список належить кнопці — `History`, якому дано `choices` і який пов'язано з рядком:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## У Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` розгортає список із коду; `owner.value` — зроблений вибір.

## Властивості

`ChoiceLine` не додає жодної властивості до властивостей [InputLine](input-line.md): `value` — це текст, один із `choices` кнопки або те, чим його заповнено спочатку. Список — це `choices` пов'язаного `History`.

## Клавіші

| Клавіша | Що робить |
|---|---|
| Будь-яка клавіша, крім наведених нижче, зокрема Enter | Розгортає список; друкована клавіша ще й починає в ньому пошук, тож `ro` переводить на `root` |
| Tab, Shift+Tab, Esc, Alt+літера | Залишаються діалогу |
| Up, Down | Залишаються діалогу |

Клацання також розгортає список; вставлення відхиляється. У розгорнутому списку Enter або подвійне клацання бере пункт, а Esc залишає рядок без змін.

## Див. також

- [`ChoiceLine` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
