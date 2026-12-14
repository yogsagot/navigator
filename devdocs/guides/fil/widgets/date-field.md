<!-- source: 9a294b3f4fbf -->
# DateField

Caption, linyang may hawak na petsa at ang button na `▐↓▌` na nagbababa ng kalendaryong mapagpipilian ng petsa: isang
[Field](field.md) na ang button ng kasaysayan ay isang [DateButton](date-button.md). Ang linya ay isang
[MaskedLine](masked-line.md) na may mga digit sa mga puwestong ibinibigay ng `date_format`.

![Date field na may hawak na 15-03-2026 sa isang dialog box](../../en/widgets/shots/date-field.svg)

## Sa markup

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

Hindi tulad ng [Field](field.md), walang sariling taas ang `DateField`: isulat ang `height: 1`. Ang `value` ay ang
teksto ng linya, sa pagbaybay ng `date_format`. Bigyan ito ng panimulang value mula sa Python
(`dialog.due.value = "15-03-2026"`) at basahin ito pabalik sa parehong paraan; ginagawa itong petsa ng
`datetime.datetime.strptime(value, format)`.

## Sa Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `label_text` | `""` | Ang caption, may isang `~A~` na bahagi. |
| `label_width` | `12` | Ilang column ang kinukuha ng caption bago magsimula ang linya. |
| `date_format` | `"%d-%m-%Y"` | Kung paano binabaybay ng linya ang petsa, sa mga directive ng `strftime`. |
| `value` | `""` | Ang teksto sa linya (alias ng `value` ng `MaskedLine` nito). |

May mga id ang mga child nito: `caption` (ang [Label](label.md)), `entry` (ang [MaskedLine](masked-line.md)) at
`picker` (ang [DateButton](date-button.md)).

## Mga key

| Key | Ginagawa nito |
|---|---|
| mga digit | Tina-type sa mga puwestong ibinibigay ng format |
| Up, Down | Inihahakbang ang petsa ayon sa puwesto sa ilalim ng cursor ng teksto: isang araw o sampu, isang buwan o sampu, isang taon hanggang isang libo |
| Alt+Down | Ibinababa ang kalendaryo |
| Alt+titik | Binibigyan ng focus ng markadong titik ng caption ang linya |

Nagdadala ang paghakbang gaya ng sa kalendaryo: ang `31-10-2026` dagdagan ng isang araw ay `01-11-2026`.

## Tingnan din

- [`DateField` sa sanggunian ng library](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
