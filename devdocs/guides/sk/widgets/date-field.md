<!-- source: 9a294b3f4fbf -->
# DateField

Popis, riadok s dátumom a tlačidlo `▐↓▌`, ktoré rozbalí kalendár na výber dátumu: [Field](field.md), ktorého
tlačidlo histórie je [DateButton](date-button.md). Riadok je [MaskedLine](masked-line.md) s číslicami na miestach,
ktoré im určí `date_format`.

![Pole s dátumom 15-03-2026 v dialógovom okne](../../en/widgets/shots/date-field.svg)

## V značkovaní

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

Na rozdiel od [Field](field.md) nemá `DateField` vlastnú výšku: napíšte `height: 1`. `value` je text riadka v zápise
podľa `date_format`. Nastavte ho z Pythonu (`dialog.due.value = "15-03-2026"`) a rovnako ho aj prečítajte;
`datetime.datetime.strptime(value, format)` z neho urobí dátum.

## V Pythone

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

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `label_text` | `""` | Popis s jedným úsekom `~A~`. |
| `label_width` | `12` | Koľko stĺpcov zaberie popis, kým začne riadok. |
| `date_format` | `"%d-%m-%Y"` | Ako riadok zapisuje dátum, direktívami `strftime`. |
| `value` | `""` | Text v riadku (alias pre `value` jeho `MaskedLine`). |

Jeho potomkovia majú identifikátory: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) a
`picker` ([DateButton](date-button.md)).

## Klávesy

| Kláves | Čo robí |
|---|---|
| číslice | Prepisujú miesta, ktoré im určí formát |
| Up, Down | Posunú dátum podľa miesta pod textovým kurzorom: o deň alebo desať, mesiac alebo desať, rok až po tisíc |
| Alt+Down | Rozbalí kalendár |
| Alt+písmeno | Označené písmeno popisu presunie fokus na riadok |

Posun prenáša ako kalendár: `31-10-2026` plus jeden deň je `01-11-2026`.

## Pozri tiež

- [`DateField` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
