<!-- source: 2238d4e7a151 -->
# TimeField

Isang caption, isang linyang may hawak na oras at ang button na `▐↓▌` na nagbababa ng mukha ng orasan para pumili
mula roon: isang [Field](field.md) na ang history button ay isang [TimeButton](time-button.md). Ang linya ay isang
[MaskedLine](masked-line.md) na may mga digit sa mga lugar na ibinibigay sa kanila ng `time_format`.

![Isang time field na may hawak na 09:30:00 sa isang dialog box](../../en/widgets/shots/time-field.svg)

## Sa markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Gaya ng [DateField](date-field.md), walang sariling taas ang `TimeField`: isulat ang `height: 1`. Ang `value` ay
ang teksto ng linya sa baybay ng `time_format`; itakda ito kapag nagawa na ang field.

Ang 12-oras na format (`%I:%M %p`) ay binabasa at isinusulat nang may `am`/`pm`; ang format na walang `%S` ay
nag-aalis din ng mga segundo sa mukha ng orasan.

## Sa Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `label_text` | `""` | Ang caption, na may isang run na `~A~`. |
| `label_width` | `12` | Ilang column ang kinukuha ng caption bago magsimula ang linya. |
| `time_format` | `"%H:%M:%S"` | Kung paano binabaybay ng linya ang oras, sa mga directive ng `strftime`. |
| `value` | `""` | Ang teksto sa linya (alias ng `value` ng `MaskedLine` nito). |

May mga id ang mga child nito: `caption` (ang [Label](label.md)), `entry` (ang [MaskedLine](masked-line.md)) at
`picker` (ang [TimeButton](time-button.md)).

## Mga key

| Key | Ginagawa nito |
|---|---|
| mga digit | Tina-type sa ibabaw ng mga lugar na ibinibigay sa kanila ng format |
| Up, Down | Ihakbang ang oras ayon sa lugar sa ilalim ng cursor ng teksto, umiikot sa loob ng araw |
| Alt+Down | Ibaba ang mukha ng orasan |
| Alt+titik | Ang minarkahang titik ng caption ay nagfo-focus sa linya |

Dinadala ng paghakbang ang sobra gaya ng orasan: ang `23:59:30` dagdag ang isang minuto ay `00:00:30`.

## Tingnan din

- [`TimeField` sa sanggunian ng library](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
