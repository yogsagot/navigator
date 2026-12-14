<!-- source: 2238d4e7a151 -->
# TimeField

En tekst, en linje med et klokkeslett og knappen `▐↓▌` som folder ut en urskive å velge ett fra: et [Field](field.md) der historikknappen er en [TimeButton](time-button.md). Linjen er en [MaskedLine](masked-line.md) med sifre på plassene `time_format` gir dem.

![Et tidsfelt med 09:30:00 i en dialogboks](../../en/widgets/shots/time-field.svg)

## I markering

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

Som et [DateField](date-field.md) har et `TimeField` ingen egen høyde: skriv `height: 1`. `value` er linjens tekst stavet slik `time_format` angir; sett den når feltet er bygd.

Et 12-timersformat (`%I:%M %p`) leses og skrives med `am`/`pm`; et format uten `%S` utelater også sekundene fra urskiven.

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

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `label_text` | `""` | Teksten, med ett `~A~`-merke. |
| `label_width` | `12` | Hvor mange kolonner teksten tar før linjen begynner. |
| `time_format` | `"%H:%M:%S"` | Hvordan linjen staver et klokkeslett, med direktivene til `strftime`. |
| `value` | `""` | Teksten i linjen (et alias for `value` i dens `MaskedLine`). |

Barna har id-er: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) og `picker` ([TimeButton](time-button.md)).

## Taster

| Tast | Hva den gjør |
|---|---|
| sifre | Skrives over plassene formatet gir dem |
| Up, Down | Endre klokkeslettet trinnvis med plassen under skrivemerket, rundt døgnet |
| Alt+Down | Fold ut urskiven |
| Alt+bokstav | Tekstens markerte bokstav gir linjen fokus |

Trinnene går i mente slik en klokke gjør: `23:59:30` pluss ett minutt er `00:00:30`.

## Se også

- [`TimeField` i bibliotekreferansen](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
