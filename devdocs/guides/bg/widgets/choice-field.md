<!-- source: 5cc31465d886 -->
# ChoiceField

Надпис, [ChoiceLine](choice-line.md) и бутонът `▐↓▌`, който разгъва избора ѝ, на един ред: [Field](field.md), чиято
стойност може да бъде само една от фиксиран списък. Само маркиране, `HorizontalLayout` от три уиджета.

![Две полета за избор в диалогов прозорец, собственик „root“ и група „staff“](../../en/widgets/shots/choice-field.svg)

## В маркирането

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

## В Python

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

`value` и `choices` са псевдоними на тези на реда и на бутона, така че извикващият никога не посяга навътре:
`dialog.owner.value`. Псевдонимът достига целта си едва след като полето е изградило дъщерните си уиджети, затова ги
задайте след като го създадете, а не като ключови аргументи на конструктора.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `label_text` | `""` | Надписът, с една буква `~A~`, която дава фокуса на реда. |
| `label_width` | `12` | Колоните, които надписът заема преди реда. |
| `value` | `""` | Текстът в реда: един от `choices` или онова, с което е зададен първоначално. |
| `choices` | `[]` | Какво разгъва бутонът. |
| `key` | `""` | Какво редактира, по име, за страница, която попълва и събира полетата си. |

Висок е един ред; не пишете `height: 1` под него. Дъщерните уиджети са `caption`, `entry` и `history`.

## Клавиши

Като тези на [ChoiceLine](choice-line.md): всеки клавиш освен Tab, Shift+Tab, Esc, Up, Down и Alt+буква разгъва
списъка, а печатаем клавиш търси в него. Alt и буквата на надписа поставят клавиатурата в реда.

## Вижте също

- [`ChoiceField` в справочника на библиотеката](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
