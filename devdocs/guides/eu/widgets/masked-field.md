<!-- source: 36b89890519f -->
# MaskedField

Etiketa bat eta [MaskedLine](masked-line.md) bat, bata bestearen ondoan: digituak toki finkoetan, eta beste ezer ez.
[Field](field.md) widgetaren itxura, historia-botoirik gabe.

![Ordu bat duen maskaradun eremu bat elkarrizketa-koadro batean](../../en/widgets/shots/masked-field.svg)

## Markaketan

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

## Pythonen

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

`value` propietateak barruko lerrora iristen da (`field.entry.value`) bi noranzkoetan.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `value` | `""` | Lerroko testua (`entry.value` propietatearen aliasa). |
| `label_text` | `""` | Etiketa, `~A~` zati batekin. |
| `label_width` | `12` | Etiketak lerroa hasi aurretik hartzen dituen zutabeak. |
| `mask` | `""` | Forma: `9` digitu baten tokia, beste edozer literal bat. |
| `base` | `10` | Toki batek zein digitu hartzen dituen, `0` eta `base - 1` artean. |
| `page_keys` | `True` | PgUp eta PgDn teklek lerroa hamarnaka aldatzen duten, edo kanpora pasatzen diren. |
| `key` | `""` | Eremuak zer editatzen duen, izenez, bere eremuei hasierako balioak eman eta haiek biltzen dituen orri baterako. |

Haren zatiek id-ak dituzte: `caption` (`Label` widgeta) eta `entry` (`MaskedLine` widgeta).

## Teklak

Alt+letra teklak teklatua lerroan jartzen du; gainerako tekla guztiak [MaskedLine](masked-line.md) widgetarenak dira.

## Ikusi hauek ere

- [`MaskedField` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
