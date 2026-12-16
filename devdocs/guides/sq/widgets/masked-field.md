<!-- source: 36b89890519f -->
# MaskedField

Një titull dhe një [MaskedLine](masked-line.md) njëri pranë tjetrit: shifra në vende të fiksuara, dhe asgjë tjetër.
Forma e [Field](field.md)-it, pa butonin e historikut.

![Një fushë me maskë në një kuti dialogu që mban një orë](../../en/widgets/shots/masked-field.svg)

## Në shënjim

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

## Në Python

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

`value` arrin te rreshti brenda (`field.entry.value`) në të dy drejtimet.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `value` | `""` | Teksti në rresht (pseudonim i `entry.value`). |
| `label_text` | `""` | Titulli, me një varg `~A~`. |
| `label_width` | `12` | Kolonat që zë titulli para se të fillojë rreshti. |
| `mask` | `""` | Forma: `9` vendi i një shifre, çdo gjë tjetër një shenjë e mirëfilltë. |
| `base` | `10` | Cilat shifra pranon një vend, nga `0` deri në `base - 1`. |
| `page_keys` | `True` | Nëse PgUp dhe PgDn e ndryshojnë rreshtin me hap dhjetë, apo i kalojnë jashtë. |
| `key` | `""` | Çfarë redakton fusha, sipas emrit, për një faqe që u jep vlerat fillestare fushave të saj dhe i mbledh ato. |

Pjesët e saj kanë id: `caption` (`Label`) dhe `entry` (`MaskedLine`).

## Tastet

Alt+shkronja e çon tastierën në rresht; çdo tast tjetër është i [MaskedLine](masked-line.md)-it.

## Shihni edhe

- [`MaskedField` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
