<!-- source: 36b89890519f -->
# MaskedField

Натпис и [MaskedLine](masked-line.md) један поред другог: цифре на сталним местима, и ништа друго. Облик као код
[Field](field.md), без дугмета историје.

![Поље са маском у дијалогу, које садржи време](../../en/widgets/shots/masked-field.svg)

## У означавању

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

## У Python-у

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

`value` досеже до реда унутра (`field.entry.value`) у оба смера.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `value` | `""` | Текст у реду (алијас за `entry.value`). |
| `label_text` | `""` | Натпис, са једним низом `~A~`. |
| `label_width` | `12` | Колоне које натпис заузима пре него што ред почне. |
| `mask` | `""` | Облик: `9` је место за цифру, све остало је дословни знак. |
| `base` | `10` | Које цифре место прихвата, од `0` до `base - 1`. |
| `page_keys` | `True` | Да ли PgUp и PgDn мењају ред за корак од десет или се прослеђују навише. |
| `key` | `""` | Шта поље уређује, по имену, за страницу која поставља и прикупља вредности својих поља. |

Његови делови имају id-ове: `caption` (`Label`) и `entry` (`MaskedLine`).

## Тастери

Alt+слово ставља тастатуру у ред; сви остали тастери припадају [MaskedLine](masked-line.md).

## Видети такође

- [`MaskedField` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
