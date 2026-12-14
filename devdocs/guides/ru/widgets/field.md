<!-- source: 42c4982f6bf9 -->
# Field

Надпись и строка, которую она называет, рядом, с необязательной кнопкой `▐↓▌`, которая раскрывает ранее введённые
строки: [Label](label.md), [InputLine](input-line.md) и кнопка [History](history-list.md) в один ряд. Так
большинство диалогов спрашивает одну строку текста.

![Два поля в диалоге, у первого есть кнопка истории](../../en/widgets/shots/field.svg)

## В разметке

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

Поле высотой в одну строку; не пишите `height: 1`. Строки, введённые в поля с одним `history_id`, предлагаются
всеми ими; OK запоминает строку, Отмена -- нет.

## На Python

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

`value` доходит до строки внутри (`field.entry.value`) в обе стороны; читайте его из `accept()`.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `value` | `""` | Текст в строке (псевдоним `entry.value`). |
| `label_text` | `""` | Надпись с одним фрагментом `~A~`. |
| `label_width` | `12` | Столбцы, которые занимает надпись до начала строки. |
| `history_id` | `""` | История, в которую строка запоминает; если её назвать, появляется кнопка `▐↓▌`, занимающая три столбца. |
| `choices` | `[]` | Фиксированный список, который кнопка раскрывает вместо истории. |
| `key` | `""` | Что поле редактирует, по имени, для страницы, которая заполняет и собирает свои поля. |

У его частей есть id: `caption` (`Label`), `entry` (`InputLine`) и `history` (кнопка).

## Клавиши

| Клавиша | Что делает |
|---|---|
| Alt+буква | Переводит клавиатуру в строку; буква -- та, что отмечена в надписи |
| Down | Раскрывает историю или варианты |

Все остальные клавиши -- те же, что у [InputLine](input-line.md).

## См. также

- [`Field` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
