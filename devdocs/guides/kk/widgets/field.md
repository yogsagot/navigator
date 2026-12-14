<!-- source: 42c4982f6bf9 -->
# Field

Жазу және ол атайтын жол, қатар тұрған, бұрын терілген жолдарды ашатын қосымша `▐↓▌` батырмасымен: бір қатардағы
[Label](label.md), [InputLine](input-line.md) және [History](history-list.md) батырмасы. Диалог терезелерінің
көбісі бір жол мәтінді осылай сұрайды.

![Диалог терезесіндегі екі өріс, біріншісінде тарих батырмасы бар](../../en/widgets/shots/field.svg)

## Белгілеуде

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

Өрістің биіктігі бір жол; `height: 1` деп жазбаңыз. Бір `history_id`-і бар өрістерге терілген жолдарды олардың
барлығы ұсынады; OK жолды жазып қояды, Болдырмау жазбайды.

## Python-да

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

`value` ішіндегі жолға (`field.entry.value`) екі бағытта да жетеді; оны `accept()` ішінде оқыңыз.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `value` | `""` | Жолдағы мәтін (`entry.value`-дің бүркеншік аты). |
| `label_text` | `""` | Бір `~A~` тізбегі бар жазу. |
| `label_width` | `12` | Жол басталмас бұрын жазу алатын бағандар. |
| `history_id` | `""` | Жол есте сақтайтын тарих; оны атау `▐↓▌` батырмасын көрсетеді, ол үш баған алады. |
| `choices` | `[]` | Батырма тарихтың орнына ашатын тұрақты тізім. |
| `key` | `""` | Өрістің нені өңдейтіні, атауы бойынша, өз өрістерін толтыратын және жинайтын бет үшін. |

Оның бөліктерінің id-лері бар: `caption` (`Label`), `entry` (`InputLine`) және `history` (батырма).

## Пернелер

| Перне | Не істейді |
|---|---|
| Alt+әріп | Пернетақтаны жолға қояды; әріп -- жазу белгілейтін әріп |
| Down | Тарихты немесе таңдау тізімін ашады |

Қалған барлық пернелер [InputLine](input-line.md)-дікі.

## Сондай-ақ қараңыз

- [`Field` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
