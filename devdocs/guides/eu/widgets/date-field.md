<!-- source: 9a294b3f4fbf -->
# DateField

Etiketa bat, data bat duen lerro bat eta data bat aukeratzeko egutegia zabaltzen duen `▐↓▌` botoia:
[Field](field.md) bat, zeinaren historia-botoia [DateButton](date-button.md) bat den. Lerroa [MaskedLine](masked-line.md) bat da, `date_format`
propietateak ematen dizkien tokietan digituak dituena.

![15-03-2026 data duen data-eremua elkarrizketa-koadro batean](../../en/widgets/shots/date-field.svg)

## Markaketan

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

[Field](field.md) batek ez bezala, `DateField` batek ez du bere altuerarik: idatzi `height: 1`. `value` lerroaren
testua da, `date_format` formatuak idazten duen moduan. Hasierako balioa Pythonetik eman
(`dialog.due.value = "15-03-2026"`) eta modu berean irakurri; `datetime.datetime.strptime(value, format)` funtzioak
data bihurtzen du.

## Pythonen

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

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `label_text` | `""` | Etiketa, `~A~` zati batekin. |
| `label_width` | `12` | Etiketak lerroa hasi aurretik hartzen dituen zutabeak. |
| `date_format` | `"%d-%m-%Y"` | Lerroak data nola idazten duen, `strftime` funtzioaren direktibekin. |
| `value` | `""` | Lerroko testua (bere `MaskedLine` widgetaren `value` propietatearen aliasa). |

Haurrek id-ak dituzte: `caption` ([Label](label.md) widgeta), `entry` ([MaskedLine](masked-line.md) widgeta) eta
`picker` ([DateButton](date-button.md) widgeta).

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| digituak | Formatuak ematen dizkien tokien gainean idazten dira |
| Up, Down | Data aldatzen dute testu-kurtsorearen azpiko zatiaren arabera: egun bat edo hamar, hilabete bat edo hamar, urte bat milara arte |
| Alt+Down | Egutegia zabaltzen du |
| Alt+letra | Etiketaren letra markatuak fokua lerroari ematen dio |

Aldaketak egutegi batek bezala eramaten du hurrengo zatira: `31-10-2026` gehi egun bat `01-11-2026` da.

## Ikusi hauek ere

- [`DateField` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
