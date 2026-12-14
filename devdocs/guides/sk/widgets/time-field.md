<!-- source: 2238d4e7a151 -->
# TimeField

Popis, riadok s časom a tlačidlo `▐↓▌`, ktoré rozbalí ciferník na jeho výber: [Field](field.md), ktorého tlačidlo
histórie je [TimeButton](time-button.md). Riadok je [MaskedLine](masked-line.md) s číslicami na miestach, ktoré im
určuje `time_format`.

![Pole času s hodnotou 09:30:00 v dialógovom okne](../../en/widgets/shots/time-field.svg)

## V značkovaní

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

Podobne ako [DateField](date-field.md) nemá `TimeField` vlastnú výšku: napíšte `height: 1`. `value` je text riadku
v zápise podľa `time_format`; nastavte ho, až keď je pole vytvorené.

12-hodinový formát (`%I:%M %p`) sa číta a zapisuje s `am`/`pm`; formát bez `%S` vynechá sekundy aj z ciferníka.

## V Pythone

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

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `label_text` | `""` | Popis s jedným úsekom `~A~`. |
| `label_width` | `12` | Koľko stĺpcov zaberie popis pred začiatkom riadku. |
| `time_format` | `"%H:%M:%S"` | Ako riadok zapisuje čas, v direktívach `strftime`. |
| `value` | `""` | Text v riadku (alias `value` jeho `MaskedLine`). |

Jeho potomkovia majú id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) a `picker`
([TimeButton](time-button.md)).

## Klávesy

| Kláves | Čo robí |
|---|---|
| číslice | Prepisujú miesta, ktoré im formát určuje |
| Up, Down | Posunie čas o miesto pod textovým kurzorom, dokola cez deň |
| Alt+Down | Rozbalí ciferník |
| Alt+písmeno | Vyznačené písmeno popisu presunie fokus na riadok |

Posúvanie prenáša ako hodiny: `23:59:30` plus minúta je `00:00:30`.

## Pozri tiež

- [`TimeField` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
