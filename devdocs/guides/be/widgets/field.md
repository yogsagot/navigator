<!-- source: 42c4982f6bf9 -->
# Field

Подпіс і радок, які ён называе, побач, з неабавязковай кнопкай `▐↓▌`, якая разгортвае радкі, уведзеныя раней:
[Label](label.md), [InputLine](input-line.md) і кнопка [History](history-list.md) у адным радзе. Так большасць
дыялогаў просіць адзін радок тэксту.

![Два палі ў дыялогу, першае з кнопкай гісторыі](../../en/widgets/shots/field.svg)

## У разметцы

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

Поле мае вышыню ў адзін радок; не пішыце `height: 1`. Радкі, уведзеныя ў палі з адным і тым жа `history_id`,
прапануюць усе гэтыя палі; *OK* запісвае радок, *Скасаваць* — не.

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

`value` у абодва бакі даходзіць да радка ўнутры (`field.entry.value`); чытайце яго з `accept()`.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `value` | `""` | Тэкст у радку (псеўданім `entry.value`). |
| `label_text` | `""` | Подпіс з адным фрагментам `~A~`. |
| `label_width` | `12` | Колькі слупкоў займае подпіс да пачатку радка. |
| `history_id` | `""` | Гісторыя, у якую радок запамінае; калі яна названая, паказваецца кнопка `▐↓▌`, якая займае тры слупкі. |
| `choices` | `[]` | Фіксаваны спіс, які кнопка разгортвае замест гісторыі. |
| `key` | `""` | Што поле рэдагуе, па імені, для старонкі, якая задае і збірае значэнні сваіх палёў. |

Яго часткі маюць ідэнтыфікатары: `caption` (`Label`), `entry` (`InputLine`) і `history` (кнопка).

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Alt+літара | Перадае клавіятуру радку; літара — тая, якую вылучае подпіс |
| Down | Разгортвае гісторыю або варыянты выбару |

Усе астатнія клавішы — клавішы [InputLine](input-line.md).

## Глядзіце таксама

- [`Field` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
