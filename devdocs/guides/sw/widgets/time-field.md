<!-- source: 2238d4e7a151 -->
# TimeField

Maelezo, mstari unaoshikilia muda na kitufe cha `▐↓▌` kinachokunjua uso wa saa wa kuchagulia muda: [Field](field.md) ambayo kitufe chake cha historia ni [TimeButton](time-button.md). Mstari ni [MaskedLine](masked-line.md) yenye tarakimu katika nafasi ambazo `time_format` inazipa.

![Sehemu ya muda inayoshikilia 09:30:00 katika kisanduku cha mazungumzo](../../en/widgets/shots/time-field.svg)

## Katika markup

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

Kama [DateField](date-field.md), `TimeField` haina urefu wake yenyewe: andika `height: 1`. `value` ni maandishi ya mstari katika tahajia ya `time_format`; iweke sehemu ikishajengwa.

Muundo wa saa 12 (`%I:%M %p`) husomwa na kuandikwa kwa `am`/`pm`; muundo usio na `%S` huacha sekunde nje ya uso wa saa pia.

## Katika Python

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

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `label_text` | `""` | Maelezo, yenye mfuatano mmoja wa `~A~`. |
| `label_width` | `12` | Safu wima ngapi maelezo huchukua kabla mstari haujaanza. |
| `time_format` | `"%H:%M:%S"` | Jinsi mstari unavyoandika muda, kwa maagizo ya `strftime`. |
| `value` | `""` | Maandishi katika mstari (jina mbadala (alias) la `value` ya `MaskedLine` yake). |

Watoto wake wana id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) na `picker` ([TimeButton](time-button.md)).

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| tarakimu | Huandikwa juu ya nafasi ambazo muundo unazipa |
| Up, Down | Hubadilisha muda kwa hatua ya nafasi iliyo chini ya kishale cha kuandika, ikizunguka siku |
| Alt+Down | Hukunjua uso wa saa |
| Alt+herufi | Herufi iliyowekwa alama ya maelezo hulenga mstari |

Hatua hubeba kama saa inavyofanya: `23:59:30` na dakika moja ni `00:00:30`.

## Tazama pia

- [`TimeField` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
