<!-- source: 9a294b3f4fbf -->
# DateField

Popisek, řádek s datem a tlačítko `▐↓▌`, které rozbalí kalendář k výběru data: [Field](field.md), jehož tlačítkem
historie je [DateButton](date-button.md). Řádek je [MaskedLine](masked-line.md) s číslicemi na místech, která jim
určuje `date_format`.

![Pole data s hodnotou 15-03-2026 v dialogovém okně](../../en/widgets/shots/date-field.svg)

## Ve značkování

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

Na rozdíl od [Field](field.md) nemá `DateField` vlastní výšku: napište `height: 1`. `value` je text řádku, zapsaný
tak, jak ho píše `date_format`. Nastavte ji z Pythonu (`dialog.due.value = "15-03-2026"`) a stejně ji přečtěte zpět;
`datetime.datetime.strptime(value, format)` z ní udělá datum.

## V Pythonu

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

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `label_text` | `""` | Popisek s jedním úsekem `~A~`. |
| `label_width` | `12` | Kolik sloupců zabere popisek, než začne řádek. |
| `date_format` | `"%d-%m-%Y"` | Jak řádek zapisuje datum, direktivami `strftime`. |
| `value` | `""` | Text v řádku (alias vlastnosti `value` jeho `MaskedLine`). |

Jeho potomci mají id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) a `picker`
([DateButton](date-button.md)).

## Klávesy

| Klávesa | Co dělá |
|---|---|
| číslice | Píší se přes místa, která jim formát určuje |
| Up, Down | Posunou datum o část pod textovým kurzorem: o den nebo deset, o měsíc nebo deset, o rok až po tisíc |
| Alt+Down | Rozbalí kalendář |
| Alt+písmeno | Označené písmeno popisku přesune fokus na řádek |

Posun přenáší jako kalendář: `31-10-2026` a jeden den dá `01-11-2026`.

## Viz také

- [`DateField` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
