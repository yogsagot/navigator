<!-- source: 42c4982f6bf9 -->
# Field

Навиштаҷот ва сатре, ки он ном мебарад, паҳлӯ ба паҳлӯ, бо тугмаи ихтиёрии `▐↓▌`, ки сатрҳои пештар чопшударо
мекушояд: [Label](label.md), [InputLine](input-line.md) ва тугмаи [History](history-list.md) дар як қатор. Роҳе, ки
аксари равзанаҳои гуфтугӯ бо он як сатри матн мепурсанд.

![Ду майдон дар равзанаи гуфтугӯ, аввалӣ бо тугмаи таърих](../../en/widgets/shots/field.svg)

## Дар нишонагузорӣ

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

Майдон як сатр баланд аст; `height: 1` нанависед. Сатрҳое, ки ба майдонҳои як `history_id` чоп шудаанд, ба ҳамаи онҳо
пешниҳод мешаванд; OK сатрро сабт мекунад, Бекор не.

## Дар Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` ба сатри дохилӣ (`field.entry.value`) ба ҳар ду самт мерасад; онро аз `accept()` хонед.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `value` | `""` | Матни сатр (тахаллуси `entry.value`). |
| `label_text` | `""` | Навиштаҷот, бо як пораи `~A~`. |
| `label_width` | `12` | Сутунҳое, ки навиштаҷот пеш аз оғози сатр мегирад. |
| `history_id` | `""` | Таърихе, ки сатр ба он сабт мекунад; номбар кардани он тугмаи `▐↓▌`-ро нишон медиҳад, ки се сутун мегирад. |
| `choices` | `[]` | Рӯйхати собите, ки тугма ба ҷои таърих мекушояд. |
| `key` | `""` | Майдон чиро таҳрир мекунад, аз рӯи ном, барои саҳифае, ки ба майдонҳояш қимати аввала медиҳад ва онҳоро ҷамъ мекунад. |

Қисмҳояш идентификатор (id) доранд: `caption` (`Label`), `entry` (`InputLine`) ва `history` (тугма).

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Alt+ҳарф | Клавиатураро ба сатр мегузорад; ҳарф ҳамонест, ки навиштаҷот ишора мекунад |
| Down | Таърих ё интихобҳоро мекушояд |

Ҳар тугмаи дигар аз они [InputLine](input-line.md) аст.

## Инчунин нигаред

- [`Field` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
