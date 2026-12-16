<!-- source: 42c4982f6bf9 -->
# Field

Մակագրություն և նրա անվանած տողը՝ կողք կողքի, ընտրովի `▐↓▌` կոճակով, որը բացում է նախկինում մուտքագրված տողերը. [Label](label.md), [InputLine](input-line.md) և [History](history-list.md) կոճակ՝ մեկ շարքում։ Երկխոսության պատուհանների մեծ մասն այսպես է խնդրում տեքստի մեկ տող։

![Երկու դաշտ երկխոսության պատուհանում, առաջինը՝ պատմության կոճակով](../../en/widgets/shots/field.svg)

## Նշագրման մեջ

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

Դաշտը մեկ տող բարձրություն ունի. մի գրեք `height: 1`։ Միևնույն `history_id`-ով դաշտերում մուտքագրված տողերն առաջարկվում են դրանցից բոլորում. OK-ը գրանցում է տողը, Cancel-ը՝ ոչ։

## Python-ում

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

`value` հատկությունը երկու ուղղությամբ էլ հասնում է ներսի տողին (`field.entry.value`). կարդացեք այն `accept()`-ից։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `value` | `""` | Տողի տեքստը (`entry.value`-ի այլանունը)։ |
| `label_text` | `""` | Մակագրությունը՝ մեկ `~A~` հատվածով։ |
| `label_width` | `12` | Սյունակները, որոնք մակագրությունը զբաղեցնում է տողի սկսվելուց առաջ։ |
| `history_id` | `""` | Պատմությունը, որում տողը հիշում է. անուն տալը ցույց է տալիս `▐↓▌` կոճակը, որը զբաղեցնում է երեք սյունակ։ |
| `choices` | `[]` | Հաստատուն ցուցակ, որը կոճակը բացում է պատմության փոխարեն։ |
| `key` | `""` | Ինչ է խմբագրում դաշտը՝ անունով, այն էջի համար, որը լրացնում և հավաքում է իր դաշտերը։ |

Նրա մասերն ունեն id-ներ. `caption` (`Label`-ը), `entry` (`InputLine`-ը) և `history` (կոճակը)։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Alt+տառ | Ստեղնաշարը դնում է տողում. տառը այն է, որը նշում է մակագրությունը |
| Down | Բացում է պատմությունը կամ ընտրությունները |

Մնացած բոլոր ստեղները [InputLine](input-line.md)-ինն են։

## Տե՛ս նաև

- [`Field` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
