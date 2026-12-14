<!-- source: 5cc31465d886 -->
# ChoiceField

Бір жолда тақырып, [ChoiceLine](choice-line.md) және оның нұсқаларын ашатын `▐↓▌` батырмасы: мәні тұрақты тізімнің
біреуі ғана бола алатын [Field](field.md). Тек белгілеумен жазылған, үш виджеттен тұратын `HorizontalLayout`.

![Диалог терезесіндегі екі таңдау өрісі: иесі "root" және тобы "staff"](../../en/widgets/shots/choice-field.svg)

## Белгілеуде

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

## Python-да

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

`value` және `choices` -- жолдың және батырманың қасиеттерінің бүркеншік аттары (alias), сондықтан шақырушы ішке
кірмейді: `dialog.owner.value`. Бүркеншік ат өз нысанасына өріс еншілес виджеттерін құрғаннан кейін ғана жетеді,
сондықтан оларды конструктордың кілттік аргументтері ретінде емес, өрісті құрғаннан кейін орнатыңыз.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `label_text` | `""` | Жолға фокус беретін бір `~A~` әрпі бар тақырып. |
| `label_width` | `12` | Тақырыптың жолдың алдында алатын бағандары. |
| `value` | `""` | Жолдағы мәтін: `choices` ішіндегі біреуі немесе бастапқыда берілген мән. |
| `choices` | `[]` | Батырма ашатын тізім. |
| `key` | `""` | Өрістерін толтырып, жинайтын бет үшін -- ол нені өңдейтіні, атауымен. |

Оның биіктігі бір жол; оның астына `height: 1` жазбаңыз. Еншілес виджеттері -- `caption`, `entry` және `history`.

## Пернелер

[ChoiceLine](choice-line.md)-дағыдай: Tab, Shift+Tab, Esc, Up, Down және Alt+әріптен басқа кез келген перне тізімді
ашады, ал басылатын таңба оның ішінен іздейді. Alt және тақырыптың әрпі пернетақтаны жолға береді.

## Сондай-ақ қараңыз

- [`ChoiceField` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
