<!-- source: 2238d4e7a151 -->
# TimeField

En tekst, en linje med et klokkeslæt og knappen `▐↓▌`, der folder en urskive ud at vælge et fra: et
[Field](field.md), hvis historikknap er en [TimeButton](time-button.md). Linjen er en
[MaskedLine](masked-line.md) med cifre på de pladser, `time_format` giver dem.

![Et tidsfelt med 09:30:00 i en dialogboks](../../en/widgets/shots/time-field.svg)

## I markup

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

Ligesom et [DateField](date-field.md) har et `TimeField` ingen højde af sig selv: skriv `height: 1`. `value` er
linjens tekst stavet efter `time_format`; sæt den, når feltet er bygget.

Et 12-timers format (`%I:%M %p`) læses og skrives med `am`/`pm`; et format uden `%S` udelader også sekunderne fra
urskiven.

## I Python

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

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `label_text` | `""` | Teksten, med ét `~A~`-afsnit. |
| `label_width` | `12` | Hvor mange kolonner teksten fylder, før linjen begynder. |
| `time_format` | `"%H:%M:%S"` | Hvordan linjen staver et klokkeslæt, med `strftime`s direktiver. |
| `value` | `""` | Teksten i linjen (et alias for dens `MaskedLine`s `value`). |

Dens børn har id'er: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) og `picker`
([TimeButton](time-button.md)).

## Taster

| Tast | Hvad den gør |
|---|---|
| cifre | Skrives over de pladser, formatet giver dem |
| Up, Down | Skift klokkeslættet med pladsen under caret, rundt om døgnet |
| Alt+Down | Fold urskiven ud |
| Alt+bogstav | Tekstens markerede bogstav giver linjen fokus |

Skift går videre, som et ur gør: `23:59:30` plus et minut er `00:00:30`.

## Se også

- [`TimeField` i biblioteksreferencen](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
