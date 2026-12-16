<!-- source: 36b89890519f -->
# MaskedField

Натпис и [MaskedLine](masked-line.md) еден до друг: цифри на фиксни места и ништо друго. Обликот на [Field](field.md), без копчето за историја.

![Поле со маска во дијалог, што содржи време](../../en/widgets/shots/masked-field.svg)

## Во јазикот за означување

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

## Во Python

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

`value` стига до линијата внатре (`field.entry.value`) во двата правци.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `value` | `""` | Текстот во линијата (алијас на `entry.value`). |
| `label_text` | `""` | Натписот, со една секвенца `~A~`. |
| `label_width` | `12` | Колоните што ги зафаќа натписот пред да почне линијата. |
| `mask` | `""` | Обликот: `9` е место за цифра, сè друго е буквален знак. |
| `base` | `10` | Кои цифри ги прима едно место, од `0` до `base - 1`. |
| `page_keys` | `True` | Дали PgUp и PgDn ја менуваат линијата за десет, или ги пренесуваат нанадвор. |
| `key` | `""` | Што уредува полето, по име, за страница што ги пополнува и собира своите полиња. |

Неговите делови имаат идентификатори: `caption` (`Label`) и `entry` (`MaskedLine`).

## Тастери

Alt+буква ја става тастатурата во линијата; секој друг тастер е на [MaskedLine](masked-line.md).

## Видете исто така

- [`MaskedField` во референцата за библиотеката](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
