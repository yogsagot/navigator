<!-- source: 2238d4e7a151 -->
# TimeField

Popisek, řádek s časem a tlačítko `▐↓▌`, které rozbalí ciferník k jeho výběru: [Field](field.md), jehož tlačítko
historie je [TimeButton](time-button.md). Řádek je [MaskedLine](masked-line.md) s číslicemi na místech, která jim
dává `time_format`.

![Pole času s hodnotou 09:30:00 v dialogovém okně](../../en/widgets/shots/time-field.svg)

## Ve značkování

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

Stejně jako [DateField](date-field.md) nemá `TimeField` vlastní výšku: napište `height: 1`. `value` je text řádku v
zápisu podle `time_format`; nastavte jej, až je pole sestavené.

Dvanáctihodinový formát (`%I:%M %p`) se čte a zapisuje s `am`/`pm`; formát bez `%S` vynechá sekundy i z ciferníku.

## V Pythonu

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

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `label_text` | `""` | Popisek s jedním úsekem `~A~`. |
| `label_width` | `12` | Kolik sloupců popisek zabere, než začne řádek. |
| `time_format` | `"%H:%M:%S"` | Jak řádek zapisuje čas, ve směrnicích `strftime`. |
| `value` | `""` | Text v řádku (alias `value` jeho `MaskedLine`). |

Jeho potomci mají id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) a `picker`
([TimeButton](time-button.md)).

## Klávesy

| Klávesa | Co dělá |
|---|---|
| číslice | Píší se přes místa, která jim formát dává |
| Up, Down | Posune čas o jednotku místa pod textovým kurzorem, dokola přes celý den |
| Alt+Down | Rozbalí ciferník |
| Alt+písmeno | Označené písmeno popisku přesune fokus na řádek |

Posun přenáší jako hodiny: `23:59:30` a minuta dá `00:00:30`.

## Viz také

- [`TimeField` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
