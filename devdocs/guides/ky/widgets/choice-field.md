<!-- source: 5cc31465d886 -->
# ChoiceField

Бир саптагы аталыш, [ChoiceLine](choice-line.md) жана анын тандоолорун ачылма тизме кылып ачкан `▐↓▌` баскычы: мааниси туруктуу тизменин бирөө гана боло алган [Field](field.md). Жалаң белгилөө менен жазылган, үч баладан турган `HorizontalLayout`.

![Диалогдогу эки тандоо талаасы: ээси «root» жана тобу «staff»](../../en/widgets/shots/choice-field.svg)

## Белгилөөдө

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

## Python'до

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

`value` жана `choices` саптын жана баскычтын касиеттеринин псевдонимдери, ошондуктан чакыруучу ичине кирбейт: `dialog.owner.value`. Псевдоним өз максатына талаа балдарын курган соң гана жетет, ошондуктан аларды конструктордун ачкыч сөз аргументтери катары эмес, талааны түзгөндөн кийин бериңиз.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `label_text` | `""` | Аталыш; анда сапка фокус берүүчү бир `~A~` тамгасы бар. |
| `label_width` | `12` | Аталыш саптын алдында ээлеген мамычалар. |
| `value` | `""` | Саптагы текст: `choices` тизмесинин бирөө же ага алгач берилген маани. |
| `choices` | `[]` | Баскыч ачкан тизме. |
| `key` | `""` | Ал эмнени түзөтөрү, аты менен: талааларына маани берип, аларды чогулткан барак үчүн. |

Анын бийиктиги бир сап; анын астына `height: 1` жазбаңыз. Балдары: `caption`, `entry` жана `history`.

## Баскычтар

[ChoiceLine](choice-line.md) сыяктуу: Tab, Shift+Tab, Esc, Up, Down жана Alt+тамгадан башка ар бир баскыч тизмени ачат, басылып чыгуучу белги аны издейт. Alt жана аталыштын тамгасы клавиатураны сапка өткөрөт.

## Ошондой эле караңыз

- [`ChoiceField` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
