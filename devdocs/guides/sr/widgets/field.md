<!-- source: 42c4982f6bf9 -->
# Field

Натпис и ред који он именује, један поред другог, са необавезним дугметом `▐↓▌` које отвара раније откуцане редове:
[Label](label.md), [InputLine](input-line.md) и дугме [History](history-list.md) у једном реду. Начин на који већина
дијалога тражи један ред текста.

![Два поља у дијалогу, прво са дугметом историје](../../en/widgets/shots/field.svg)

## У означавању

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

Поље је високо један ред; не пишите `height: 1`. Редове откуцане у поља са истим `history_id` нуде сва та поља; OK
бележи ред, Откажи не бележи.

## У Python-у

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

`value` досеже до реда унутра (`field.entry.value`) у оба смера; читајте га из `accept()`.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `value` | `""` | Текст у реду (алијас за `entry.value`). |
| `label_text` | `""` | Натпис, са једним низом `~A~`. |
| `label_width` | `12` | Колоне које натпис заузима пре него што ред почне. |
| `history_id` | `""` | Историја у коју ред памти; када се она наведе, приказује се дугме `▐↓▌`, које заузима три колоне. |
| `choices` | `[]` | Сталан списак који дугме отвара уместо историје. |
| `key` | `""` | Шта поље уређује, по имену, за страницу која поставља и прикупља вредности својих поља. |

Његови делови имају id-ове: `caption` (`Label`), `entry` (`InputLine`) и `history` (дугме).

## Тастери

| Тастер | Шта ради |
|---|---|
| Alt+слово | Ставља тастатуру у ред; слово је оно које натпис означава |
| Down | Отвара историју или изборе |

Сви остали тастери припадају [InputLine](input-line.md).

## Видети такође

- [`Field` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
