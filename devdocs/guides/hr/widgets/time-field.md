<!-- source: 2238d4e7a151 -->
# TimeField

Natpis, redak s vremenom i gumb `▐↓▌` koji spušta brojčanik sata za odabir vremena: [Field](field.md) čiji je gumb
povijesti [TimeButton](time-button.md). Redak je [MaskedLine](masked-line.md) sa znamenkama na mjestima koja im daje
`time_format`.

![Polje vremena s vrijednošću 09:30:00 u dijaloškom okviru](../../en/widgets/shots/time-field.svg)

## U označavanju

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

Kao ni [DateField](date-field.md), ni `TimeField` nema vlastitu visinu: napišite `height: 1`. `value` je tekst retka
zapisan onako kako ga piše `time_format`; postavite ga kad je polje izgrađeno.

Format od 12 sati (`%I:%M %p`) čita se i piše s `am`/`pm`; format bez `%S` izostavlja sekunde i s brojčanika.

## U Pythonu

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

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `label_text` | `""` | Natpis, s jednim nizom `~A~`. |
| `label_width` | `12` | Koliko stupaca zauzima natpis prije početka retka. |
| `time_format` | `"%H:%M:%S"` | Kako redak zapisuje vrijeme, direktivama funkcije `strftime`. |
| `value` | `""` | Tekst u retku (alias za `value` njegova `MaskedLine`). |

Njegova djeca imaju id-ove: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) i `picker`
([TimeButton](time-button.md)).

## Tipke

| Tipka | Što radi |
|---|---|
| znamenke | Upisuju se preko mjesta koja im daje format |
| Up, Down | Mijenja vrijeme za jedinicu mjesta pod pokazivačem teksta, kružno kroz dan |
| Alt+Down | Spušta brojčanik sata |
| Alt+slovo | Označeno slovo natpisa daje fokus retku |

Koraci se prenose kao na satu: `23:59:30` i jedna minuta daju `00:00:30`.

## Vidi također

- [`TimeField` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
