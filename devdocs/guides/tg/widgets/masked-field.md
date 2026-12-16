<!-- source: 36b89890519f -->
# MaskedField

Навиштаҷот ва [MaskedLine](masked-line.md) паҳлӯ ба паҳлӯ: рақамҳо дар ҷойҳои собит ва дигар ҳеҷ чиз. Шакли
[Field](field.md), бе тугмаи таърих.

![Майдони ниқобдор дар равзанаи гуфтугӯ бо вақт](../../en/widgets/shots/masked-field.svg)

## Дар нишонагузорӣ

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

## Дар Python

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

`value` ба сатри дохилӣ (`field.entry.value`) ба ҳар ду самт мерасад.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `value` | `""` | Матни сатр (тахаллуси `entry.value`). |
| `label_text` | `""` | Навиштаҷот, бо як пораи `~A~`. |
| `label_width` | `12` | Сутунҳое, ки навиштаҷот пеш аз оғози сатр мегирад. |
| `mask` | `""` | Шакл: `9` ҷойи рақам, ҳар чизи дигар аломати айнан навишташаванда. |
| `base` | `10` | Ҷой кадом рақамҳоро мегирад, аз `0` то `base - 1`. |
| `page_keys` | `True` | Оё PgUp ва PgDn сатрро даҳ-даҳ қадам мезананд ё ба берун мегузаронанд. |
| `key` | `""` | Майдон чиро таҳрир мекунад, аз рӯи ном, барои саҳифае, ки ба майдонҳояш қимати аввала медиҳад ва онҳоро ҷамъ мекунад. |

Қисмҳояш идентификатор (id) доранд: `caption` (`Label`) ва `entry` (`MaskedLine`).

## Тугмаҳо

Alt+ҳарф клавиатураро ба сатр мегузорад; ҳар тугмаи дигар аз они [MaskedLine](masked-line.md) аст.

## Инчунин нигаред

- [`MaskedField` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
