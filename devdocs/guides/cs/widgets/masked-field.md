<!-- source: 36b89890519f -->
# MaskedField

Popisek a [MaskedLine](masked-line.md) vedle sebe: číslice na pevných místech a nic jiného. Tvar [Field](field.md),
bez tlačítka historie.

![Maskované pole s časem v dialogovém okně](../../en/widgets/shots/masked-field.svg)

## Ve značkování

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

## V Pythonu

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

`value` sahá oběma směry na řádek uvnitř (`field.entry.value`).

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `value` | `""` | Text v řádku (alias `entry.value`). |
| `label_text` | `""` | Popisek s jedním úsekem `~A~`. |
| `label_width` | `12` | Sloupce, které zabere popisek, než začne řádek. |
| `mask` | `""` | Tvar: `9` je místo pro číslici, cokoli jiného je doslovný znak. |
| `base` | `10` | Které číslice místo přijímá, `0` až `base - 1`. |
| `page_keys` | `True` | Zda PgUp a PgDn posouvají řádek o deset, nebo klávesu předají dál ven. |
| `key` | `""` | Co pole upravuje, podle jména, pro stránku, která svá pole naplní a zase posbírá. |

Jeho části mají id: `caption` (`Label`) a `entry` (`MaskedLine`).

## Klávesy

Alt+písmeno přesune klávesnici do řádku; všechny ostatní klávesy patří [MaskedLine](masked-line.md).

## Viz také

- [`MaskedField` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
