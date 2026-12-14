<!-- source: 2238d4e7a151 -->
# TimeField

Antraštė, eilutė su laiku ir mygtukas `▐↓▌`, išskleidžiantis laikrodžio ciferblatą laikui pasirinkti:
[Field](field.md), kurio istorijos mygtukas yra [TimeButton](time-button.md). Eilutė yra
[MaskedLine](masked-line.md) su skaitmenimis tose vietose, kurias jiems skiria `time_format`.

![Laiko laukas su 09:30:00 dialogo lange](../../en/widgets/shots/time-field.svg)

## Žymėjime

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

Kaip ir [DateField](date-field.md), `TimeField` neturi savo aukščio: parašykite `height: 1`. `value` yra eilutės
tekstas taip, kaip jį rašo `time_format`; nustatykite jį, kai laukas jau sukurtas.

12 valandų formatas (`%I:%M %p`) skaitomas ir rašomas su `am`/`pm`; formatas be `%S` ir ciferblate sekundžių
nerodo.

## Python kalba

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

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `label_text` | `""` | Antraštė su viena `~A~` atkarpa. |
| `label_width` | `12` | Kiek stulpelių užima antraštė, prieš prasidedant eilutei. |
| `time_format` | `"%H:%M:%S"` | Kaip eilutė rašo laiką, `strftime` direktyvomis. |
| `value` | `""` | Tekstas eilutėje (jos `MaskedLine` `value` pseudonimas). |

Jo vaikai turi id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ir `picker`
([TimeButton](time-button.md)).

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| skaitmenys | Įrašomi ant vietų, kurias jiems skiria formatas |
| Up, Down | Keičia laiką per vienetą vietoje po teksto žymekliu, pereidamas per paros ribą ratu |
| Alt+Down | Išskleidžia laikrodžio ciferblatą |
| Alt+raidė | Pažymėta antraštės raidė sufokusuoja eilutę |

Keičiant perkeliama kaip laikrodyje: `23:59:30` plius minutė yra `00:00:30`.

## Taip pat žr.

- [`TimeField` bibliotekos žinyne](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
