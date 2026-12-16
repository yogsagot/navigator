<!-- source: 42c4982f6bf9 -->
# Field

Натпис и линијата што ја именува, една до друга, со незадолжително копче `▐↓▌` што ги спушта претходно внесените редови: [Label](label.md), [InputLine](input-line.md) и копче [History](history-list.md) во еден ред. Начинот на кој повеќето дијалози бараат еден ред текст.

![Две полиња во дијалог, првото со копче за историја](../../en/widgets/shots/field.svg)

## Во јазикот за означување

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

Полето е високо еден ред; не пишувајте `height: 1`. Редовите внесени во полиња со ист `history_id` ги нудат сите тие; OK го запишува редот, *Откажи* не.

## Во Python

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

`value` стига до линијата внатре (`field.entry.value`) во двата правци; читајте го од `accept()`.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `value` | `""` | Текстот во линијата (алијас на `entry.value`). |
| `label_text` | `""` | Натписот, со една секвенца `~A~`. |
| `label_width` | `12` | Колоните што ги зафаќа натписот пред да почне линијата. |
| `history_id` | `""` | Историјата во која линијата запомнува; ако се именува една, се прикажува копчето `▐↓▌`, кое зафаќа три колони. |
| `choices` | `[]` | Фиксна листа што копчето ја спушта наместо историја. |
| `key` | `""` | Што уредува полето, по име, за страница што ги пополнува и собира своите полиња. |

Неговите делови имаат идентификатори: `caption` (`Label`), `entry` (`InputLine`) и `history` (копчето).

## Тастери

| Тастер | Што прави |
|---|---|
| Alt+буква | Ја става тастатурата во линијата; буквата е онаа што ја означува натписот |
| Down | Ја спушта историјата или изборите |

Секој друг тастер е на [InputLine](input-line.md).

## Видете исто така

- [`Field` во референцата за библиотеката](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
