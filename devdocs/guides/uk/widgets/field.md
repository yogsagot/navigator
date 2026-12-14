<!-- source: 42c4982f6bf9 -->
# Field

Надпис і рядок, який він називає, поруч, із необов'язковою кнопкою `▐↓▌`, що розгортає рядки, введені раніше:
[Label](label.md), [InputLine](input-line.md) і кнопка [History](history-list.md) в один ряд. Саме так більшість
діалогів запитує один рядок тексту.

![Два поля в діалозі, перше з кнопкою історії](../../en/widgets/shots/field.svg)

## У розмітці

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

Поле має висоту в один рядок; не пишіть `height: 1`. Рядки, введені в поля з однаковим `history_id`, пропонують усі
ці поля; OK записує рядок, Cancel -- ні.

## У Python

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

`value` в обидва боки сягає рядка всередині (`field.entry.value`); читайте його з `accept()`.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `value` | `""` | Текст у рядку (псевдонім `entry.value`). |
| `label_text` | `""` | Надпис з однією ділянкою `~A~`. |
| `label_width` | `12` | Скільки стовпців займає надпис перед початком рядка. |
| `history_id` | `""` | Історія, у яку рядок запам'ятовує введене; якщо її названо, з'являється кнопка `▐↓▌`, яка займає три стовпці. |
| `choices` | `[]` | Фіксований список, який кнопка розгортає замість історії. |
| `key` | `""` | Що редагує поле, за назвою, для сторінки, яка заповнює й збирає свої поля. |

Його частини мають ідентифікатори: `caption` (`Label`), `entry` (`InputLine`) і `history` (кнопка).

## Клавіші

| Клавіша | Що робить |
|---|---|
| Alt+літера | Переводить клавіатуру в рядок; літера -- та, яку позначає надпис |
| Down | Розгортає історію або варіанти вибору |

Усі інші клавіші належать [InputLine](input-line.md).

## Див. також

- [`Field` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
