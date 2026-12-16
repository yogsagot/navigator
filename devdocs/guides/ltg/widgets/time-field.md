<!-- source: 2238d4e7a151 -->
# TimeField

Paraksts, rinda ar laiku i poga `▐↓▌`, kas izmat pulksteņa ciparneicu, nu kuruos laiku izavielēt: [Field](field.md), kura vāsturis poga ir [TimeButton](time-button.md). Rinda ir [MaskedLine](masked-line.md) ar cipariem tymuos vītuos, kuruos jim dūd `time_format`.

![Laika lauks ar 09:30:00 dialogā](../../en/widgets/shots/time-field.svg)

## Īzeimēšonā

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

Taipat kai [DateField](date-field.md), `TimeField` nav sova augstuma: rokstit `height: 1`. `value` ir rindys teksts tymā pīraksteibā, kū nūsoka `time_format`; īstatit jū, kod lauks jau ir izveiduots.

12 stuņžu formats (`%I:%M %p`) teik laseits i raksteits ar `am`/`pm`; formats bez `%S` atstuoj sekundis ari uorpus ciparneicys.

## Python kodā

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

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `label_text` | `""` | Paraksts ar vīnu `~A~` fragmentu. |
| `label_width` | `12` | Cik kolonu aizjem paraksts, pyrma suocās rinda. |
| `time_format` | `"%H:%M:%S"` | Kai rinda pīroksta laiku, `strftime` direktivuos. |
| `value` | `""` | Teksts rindā (juos `MaskedLine` eipašeibys `value` aliass). |

Juo bārnim ir id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) i `picker` ([TimeButton](time-button.md)).

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| cipari | Teik raksteiti tymuos vītuos, kuruos jim dūd formats |
| Up, Down | Maina laiku par vīnu vīnesteibu tymā vītā, kur ir teksta kursors, apgrīžūtīs puori dīnys golam |
| Alt+Down | Izmest pulksteņa ciparneicu |
| Alt+burts | Paraksta atzeimātais burts nūdūd fokusu rindai |

Solī puornasums nūteik kai pulkstenī: `23:59:30` i vīna minute ir `00:00:30`.

## Verīs ari

- [`TimeField` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
