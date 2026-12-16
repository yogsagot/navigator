<!-- source: 36b89890519f -->
# MaskedField

Аталыш жана [MaskedLine](masked-line.md) катар-катар: белгиленген орундардагы цифралар, башка эч нерсе. [Field](field.md) виджетинин түзүлүшү, тарых баскычы жок.

![Диалогдогу убакыт кармаган маскалуу талаа](../../en/widgets/shots/masked-field.svg)

## Белгилөөдө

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

## Python'до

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

`value` ичиндеги сапка (`field.entry.value`) эки багытта тең жетет.

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `value` | `""` | Саптагы текст (`entry.value` маанисинин псевдоними). |
| `label_text` | `""` | Бир `~A~` бөлүгү бар аталыш. |
| `label_width` | `12` | Сап башталганга чейин аталыш ээлеген мамычалар. |
| `mask` | `""` | Түзүлүшү: `9` -- цифранын орду, калганынын баары -- турган бойдон белги. |
| `base` | `10` | Орун кайсы цифраларды кабыл алат, `0` баштап `base - 1` чейин. |
| `page_keys` | `True` | PgUp жана PgDn сапты онго өзгөртөбү же сыртка өткөрүп береби. |
| `key` | `""` | Талаа эмнени түзөтөрү, аты боюнча, өз талааларын толтуруп жана чогулткан барак үчүн. |

Анын бөлүктөрүнүн id'лери бар: `caption` (`Label`) жана `entry` (`MaskedLine`).

## Баскычтар

Alt+тамга клавиатураны сапка коёт; калган ар бир баскыч [MaskedLine](masked-line.md) виджетиники.

## Ошондой эле караңыз

- [`MaskedField` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
