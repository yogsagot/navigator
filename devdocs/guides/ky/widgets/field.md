<!-- source: 42c4982f6bf9 -->
# Field

Аталыш жана ал атаган сап катар-катар, мурда терилген саптарды ачкан кошумча `▐↓▌` баскычы менен: бир катардагы [Label](label.md), [InputLine](input-line.md) жана [History](history-list.md) баскычы. Диалогдордун көбү бир сап текстти ушундай сурашат.

![Диалогдогу эки талаа, биринчисинде тарых баскычы бар](../../en/widgets/shots/field.svg)

## Белгилөөдө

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

Талаа бир сап бийиктикте; `height: 1` деп жазбаңыз. Бир `history_id` талааларына терилген саптарды алардын баары сунуштайт; OK сапты жазып калат, Cancel жазбайт.

## Python'до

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

`value` ичиндеги сапка (`field.entry.value`) эки багытта тең жетет; аны `accept()` ичинен окуңуз.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `value` | `""` | Саптагы текст (`entry.value` маанисинин псевдоними). |
| `label_text` | `""` | Бир `~A~` бөлүгү бар аталыш. |
| `label_width` | `12` | Сап башталганга чейин аталыш ээлеген мамычалар. |
| `history_id` | `""` | Сап эстеп калган тарых; аны атоо үч мамыча ээлеген `▐↓▌` баскычын көрсөтөт. |
| `choices` | `[]` | Баскыч тарыхтын ордуна ача турган туруктуу тизме. |
| `key` | `""` | Талаа эмнени түзөтөрү, аты боюнча, өз талааларын толтуруп жана чогулткан барак үчүн. |

Анын бөлүктөрүнүн id'лери бар: `caption` (`Label`), `entry` (`InputLine`) жана `history` (баскыч).

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Alt+тамга | Клавиатураны сапка коёт; тамга -- аталыш белгилеген тамга |
| Down | Тарыхты же тандоолорду ачат |

Калган ар бир баскыч [InputLine](input-line.md) виджетиники.

## Ошондой эле караңыз

- [`Field` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
