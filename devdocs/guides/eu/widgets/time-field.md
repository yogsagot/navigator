<!-- source: 2238d4e7a151 -->
# TimeField

Etiketa bat, ordu bat duen lerro bat eta ordua aukeratzeko erlojuaren aurpegia zabaltzen duen `▐↓▌` botoia:
[Field](field.md) bat, historia-botoia [TimeButton](time-button.md) bat duena. Lerroa [MaskedLine](masked-line.md) bat da,
digituak `time_format` formatuak ematen dizkien lekuetan dituela.

![09:30:00 ordua duen ordu-eremu bat elkarrizketa-koadro batean](../../en/widgets/shots/time-field.svg)

## Markaketan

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

[DateField](date-field.md) batek bezala, `TimeField` batek ez du bere altuerarik: idatzi `height: 1`. `value`
lerroaren testua da `time_format` formatuaren idazkeran; ezarri eremua eraiki ondoren.

12 orduko formatu bat (`%I:%M %p`) `am`/`pm` erabiliz irakurri eta idazten da; `%S` gabeko formatu batek segundoak
aurpegitik ere kanpo uzten ditu.

## Pythonen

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

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `label_text` | `""` | Etiketa, `~A~` zati batekin. |
| `label_width` | `12` | Etiketak lerroa hasi aurretik hartzen dituen zutabeak. |
| `time_format` | `"%H:%M:%S"` | Lerroak ordua nola idazten duen, `strftime` funtzioaren direktibekin. |
| `value` | `""` | Lerroko testua (bere `MaskedLine` lerroaren `value` balioaren aliasa). |

Bere haurrek id-ak dituzte: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) eta `picker`
([TimeButton](time-button.md)).

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| digituak | Formatuak ematen dizkien lekuen gainean idazten dira |
| Up, Down | Ordua urrats batez aldatu testu-kurtsorearen azpiko lekuaren arabera, egunaren muturretik bestera itzuliz |
| Alt+Down | Erlojuaren aurpegia zabaldu |
| Alt+letra | Etiketaren letra markatuak lerroari ematen dio fokua |

Urratsek erloju batek bezala eramaten dute: `23:59:30` gehi minutu bat `00:00:30` da.

## Ikusi hauek ere

- [`TimeField` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
