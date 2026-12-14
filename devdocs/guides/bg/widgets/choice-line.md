<!-- source: ff1567019586 -->
# ChoiceLine

Ред, в който се избира, а не се пише: текстът му може да дойде само от фиксиран списък, който бутонът `▐↓▌` до него
разгъва. Изглежда и приема фокуса като [InputLine](input-line.md), така че печатна грешка е невъзможна. Повечето
диалогови прозорци го използват чрез [ChoiceField](choice-field.md), който добавя надписа и бутона.

![Ред за избор, съдържащ „root“, с бутона за разгъване на списъка](../../en/widgets/shots/choice-line.svg)

## В маркирането

Списъкът принадлежи на бутона: `History`, на който са дадени `choices` и който е свързан с реда:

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

## В Python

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

`owner.drop()` разгъва списъка от кода; `owner.value` е изборът.

## Свойства

`ChoiceLine` не добавя свойство към тези на [InputLine](input-line.md): `value` е текстът, един от `choices` на бутона
или стойността, с която е бил зададен първоначално. Списъкът е `choices` на свързания `History`.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Всеки клавиш освен изброените по-долу, включително Enter | Разгъва списъка; печатим клавиш започва и търсене в него, така че `ro` стига до `root` |
| Tab, Shift+Tab, Esc, Alt+буква | Оставени на диалоговия прозорец |
| Up, Down | Оставени на диалоговия прозорец |

Щракване също разгъва списъка; поставяне от клипборда се отказва. В разгънатия списък Enter или двойно щракване взема
елемента, а Esc оставя реда такъв, какъвто беше.

## Вижте също

- [`ChoiceLine` в справочника на библиотеката](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
