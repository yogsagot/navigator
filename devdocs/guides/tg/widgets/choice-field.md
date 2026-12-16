<!-- source: 5cc31465d886 -->
# ChoiceField

Навиштаҷот, [ChoiceLine](choice-line.md) ва тугмаи `▐↓▌`, ки интихобҳои онро ба поён мекушояд, дар як сатр:
[Field](field.md)-е, ки қиматаш танҳо яке аз рӯйхати собит буда метавонад. Танҳо нишонагузорӣ: `HorizontalLayout`-и
се виҷет.

![Ду майдони интихоб дар равзанаи гуфтугӯ: Owner «root» ва Group «staff»](../../en/widgets/shots/choice-field.svg)

## Дар нишонагузорӣ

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

## Дар Python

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

`value` ва `choices` тахаллусҳои хосиятҳои сатр ва тугма мебошанд, бинобар ин даъваткунанда ҳеҷ гоҳ ба дарун
намерасад: `dialog.owner.value`. Тахаллус танҳо пас аз он ба ҳадафаш мерасад, ки майдон фарзандонашро сохтааст,
бинобар ин онҳоро пас аз сохтан таъин кунед, на ҳамчун аргументҳои калидии конструктор.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `label_text` | `""` | Навиштаҷот, бо як ҳарфи `~A~`, ки ба сатр фокус медиҳад. |
| `label_width` | `12` | Сутунҳое, ки навиштаҷот пеш аз сатр мегирад. |
| `value` | `""` | Матни сатр: яке аз `choices` ё қимати аввалае, ки ба он дода шуда буд. |
| `choices` | `[]` | Он чи тугма ба поён мекушояд. |
| `key` | `""` | Он чи таҳрир мекунад, бо ном, барои саҳифае, ки ба майдонҳояш қимати аввала медиҳад ва онҳоро ҷамъ мекунад. |

Он як сатр баланд аст; дар зери он `height: 1` нанависед. Фарзандонаш `caption`, `entry` ва `history` мебошанд.

## Тугмаҳо

Мисли тугмаҳои [ChoiceLine](choice-line.md): ҳар тугма ба ҷуз Tab, Shift+Tab, Esc, Up, Down ва Alt+ҳарф рӯйхатро ба
поён мекушояд, ва тугмаи чопшаванда дар он ҷустуҷӯ мекунад. Alt ва ҳарфи навиштаҷот клавиатураро ба сатр мегузоранд.

## Инчунин нигаред

- [`ChoiceField` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
