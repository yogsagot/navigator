<!-- source: ff1567019586 -->
# ChoiceLine

Сатре, ки ба он интихоб мекунанд, на менависанд: матни он танҳо аз рӯйхати собит омада метавонад, ки тугмаи `▐↓▌`
дар паҳлӯяш онро ба поён мекушояд. Он мисли [InputLine](input-line.md) менамояд ва фокусро ҳамон тавр мегирад,
бинобар ин хатои чопӣ рух дода наметавонад. Аксари равзанаҳои гуфтугӯ онро тавассути [ChoiceField](choice-field.md)
истифода мебаранд, ки навиштаҷот ва тугмаро илова мекунад.

![Сатри интихоб бо «root» ва тугмаи кушодани рӯйхат](../../en/widgets/shots/choice-line.svg)

## Дар нишонагузорӣ

Рӯйхат ба тугма тааллуқ дорад: `History`, ки ба он `choices` дода шуда, ба сатр пайваст шудааст:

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

## Дар Python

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

`owner.drop()` рӯйхатро аз код мекушояд; `owner.value` интихоб аст.

## Хосиятҳо

`ChoiceLine` ба хосиятҳои [InputLine](input-line.md) ягон хосият илова намекунад: `value` матн аст, яке аз
`choices`-и тугма ё он чи бо он қимати аввала дода шуда буд. Рӯйхат `choices`-и `History`-и пайвастшуда аст.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Ҳар тугма ба ҷуз тугмаҳои зерин, аз ҷумла Enter | Рӯйхатро мекушояд; тугмаи чопшаванда ҷустуҷӯи онро низ оғоз мекунад, бинобар ин `ro` ба `root` мерасад |
| Tab, Shift+Tab, Esc, Alt+ҳарф | Ба равзанаи гуфтугӯ гузошта мешаванд |
| Up, Down | Ба равзанаи гуфтугӯ гузошта мешаванд |

Зер кардан низ рӯйхатро мекушояд; гузоштан аз буфер рад карда мешавад. Дар рӯйхати кушодашуда Enter ё ду бор зер
кардан бандро мегирад ва Esc сатрро ҳамон тавре ки буд мемонад.

## Инчунин нигаред

- [`ChoiceLine` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
