<!-- source: 9a294b3f4fbf -->
# DateField

Un rètol, una línia que conté una data i el botó `▐↓▌` que desplega un calendari per triar-ne una: un
[Field](field.md) el botó d'historial del qual és un [DateButton](date-button.md). La línia és una
[MaskedLine](masked-line.md) amb dígits als llocs que els assigna `date_format`.

![Un camp de data que conté 15-03-2026 en un diàleg](../../en/widgets/shots/date-field.svg)

## En marcatge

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

A diferència d'un [Field](field.md), un `DateField` no té alçada pròpia: escriviu `height: 1`. `value` és el text de
la línia, escrit com indica `date_format`. Inicialitzeu-lo des de Python (`dialog.due.value = "15-03-2026"`) i
llegiu-lo de la mateixa manera; `datetime.datetime.strptime(value, format)` el converteix en una data.

## En Python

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

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `label_text` | `""` | El rètol, amb un sol tram `~A~`. |
| `label_width` | `12` | Quantes columnes ocupa el rètol abans que comenci la línia. |
| `date_format` | `"%d-%m-%Y"` | Com escriu la línia una data, amb les directives de `strftime`. |
| `value` | `""` | El text de la línia (un àlies del `value` de la seva `MaskedLine`). |

Els seus fills tenen identificadors: `caption` (el [Label](label.md)), `entry` (la [MaskedLine](masked-line.md)) i
`picker` (el [DateButton](date-button.md)).

## Tecles

| Tecla | Què fa |
|---|---|
| dígits | S'escriuen damunt dels llocs que els dona el format |
| Up, Down | Fan avançar o retrocedir la data segons la posició sota el cursor de text: un dia o deu, un mes o deu, un any fins a mil |
| Alt+Down | Desplega el calendari |
| Alt+lletra | La lletra marcada del rètol dona el focus a la línia |

El pas es propaga com en un calendari: `31-10-2026` més un dia és `01-11-2026`.

## Vegeu també

- [`DateField` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
