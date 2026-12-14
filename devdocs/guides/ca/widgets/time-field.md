<!-- source: 2238d4e7a151 -->
# TimeField

Un rètol, una línia que conté una hora i el botó `▐↓▌` que desplega una esfera de rellotge per triar-ne una: un
[Field](field.md) el botó d'historial del qual és un [TimeButton](time-button.md). La línia és una
[MaskedLine](masked-line.md) amb dígits als llocs que els dona `time_format`.

![Un camp d'hora que conté 09:30:00 en un quadre de diàleg](../../en/widgets/shots/time-field.svg)

## En marcatge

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

Com un [DateField](date-field.md), un `TimeField` no té alçada pròpia: escriviu `height: 1`. `value` és el text de la
línia en la grafia de `time_format`; assigneu-lo un cop construït el camp.

Un format de 12 hores (`%I:%M %p`) es llegeix i s'escriu amb `am`/`pm`; un format sense `%S` també deixa els segons
fora de l'esfera.

## En Python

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

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `label_text` | `""` | El rètol, amb un tram `~A~`. |
| `label_width` | `12` | Quantes columnes ocupa el rètol abans que comenci la línia. |
| `time_format` | `"%H:%M:%S"` | Com escriu una hora la línia, amb les directives de `strftime`. |
| `value` | `""` | El text de la línia (un àlies del `value` de la seva `MaskedLine`). |

Els seus fills tenen identificadors: `caption` (el [Label](label.md)), `entry` (la [MaskedLine](masked-line.md)) i
`picker` (el [TimeButton](time-button.md)).

## Tecles

| Tecla | Què fa |
|---|---|
| dígits | S'escriuen damunt dels llocs que els dona el format |
| Up, Down | Fa avançar o retrocedir l'hora per la posició sota el cursor de text, tornant a començar en acabar el dia |
| Alt+Down | Desplega l'esfera del rellotge |
| Alt+lletra | La lletra marcada del rètol dona el focus a la línia |

Els passos s'arrosseguen com en un rellotge: `23:59:30` més un minut és `00:00:30`.

## Vegeu també

- [`TimeField` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
