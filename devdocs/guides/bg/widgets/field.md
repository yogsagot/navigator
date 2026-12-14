<!-- source: 42c4982f6bf9 -->
# Field

Надпис и редът, който той назовава, един до друг, с незадължителен бутон `▐↓▌`, който разгъва въведените по-рано
редове: [Label](label.md), [InputLine](input-line.md) и бутон [History](history-list.md) в един ред. Така повечето
диалогови прозорци искат един ред текст.

![Две полета в диалогов прозорец, първото с бутон за история](../../en/widgets/shots/field.svg)

## В маркирането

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

Полето е високо един ред; не пишете `height: 1`. Редовете, въведени в полета с един и същ `history_id`, се предлагат
от всички тях; OK записва реда, Отказ — не.

## В Python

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

`value` стига до реда вътре (`field.entry.value`) и в двете посоки; прочетете го от `accept()`.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `value` | `""` | Текстът в реда (псевдоним на `entry.value`). |
| `label_text` | `""` | Надписът, с една поредица `~A~`. |
| `label_width` | `12` | Колоните, които заема надписът преди началото на реда. |
| `history_id` | `""` | Историята, в която редът запомня; ако е зададена, се показва бутонът `▐↓▌`, който заема три колони. |
| `choices` | `[]` | Фиксиран списък, който бутонът разгъва вместо история. |
| `key` | `""` | Какво редактира полето, по име, за страница, която задава началните стойности на полетата си и ги събира. |

Частите му имат идентификатори: `caption` (`Label`), `entry` (`InputLine`) и `history` (бутонът).

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Alt+буква | Премества клавиатурата в реда, като буквата е онази, която надписът отбелязва |
| Down | Разгъва историята или списъка за избор |

Всеки друг клавиш е на [InputLine](input-line.md).

## Вижте също

- [`Field` в справочника на библиотеката](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
