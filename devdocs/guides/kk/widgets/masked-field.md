<!-- source: 36b89890519f -->
# MaskedField

Қатар тұрған жазу мен [MaskedLine](masked-line.md): тұрақты орындардағы цифрлар, басқа ештеңе жоқ.
[Field](field.md)-тің пішіні, тарих батырмасынсыз.

![Диалог терезесіндегі уақытты ұстайтын маскалы өріс](../../en/widgets/shots/masked-field.svg)

## Белгілеуде

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Python-да

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` ішіндегі жолға (`field.entry.value`) екі бағытта да жетеді.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `value` | `""` | Жолдағы мәтін (`entry.value`-дің бүркеншік аты). |
| `label_text` | `""` | Бір `~A~` тізбегі бар жазу. |
| `label_width` | `12` | Жол басталмас бұрын жазу алатын бағандар. |
| `mask` | `""` | Пішін: `9` -- цифрдың орны, қалғанының бәрі сол күйінде жазылатын таңба. |
| `base` | `10` | Орын қандай цифрларды қабылдайды, `0`-ден `base - 1`-ге дейін. |
| `page_keys` | `True` | PgUp және PgDn жолды онға қадамдай ма, әлде сыртқа өткізе ме. |
| `key` | `""` | Өрістің нені өңдейтіні, атауы бойынша, өз өрістерін толтыратын және жинайтын бет үшін. |

Оның бөліктерінің id-лері бар: `caption` (`Label`) және `entry` (`MaskedLine`).

## Пернелер

Alt+әріп пернетақтаны жолға қояды; қалған барлық пернелер [MaskedLine](masked-line.md)-дікі.

## Сондай-ақ қараңыз

- [`MaskedField` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
