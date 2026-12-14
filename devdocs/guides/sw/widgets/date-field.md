<!-- source: 9a294b3f4fbf -->
# DateField

Maelezo, mstari unaoshikilia tarehe na kitufe cha `▐↓▌` kinachokunjua kalenda ya kuchagua tarehe: [Field](field.md) ambayo kitufe chake cha historia ni [DateButton](date-button.md). Mstari ni [MaskedLine](masked-line.md) yenye tarakimu katika nafasi ambazo `date_format` huzipa.

![Sehemu ya tarehe inayoshikilia 15-03-2026 katika kisanduku cha mazungumzo](../../en/widgets/shots/date-field.svg)

## Katika markup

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

Tofauti na [Field](field.md), `DateField` haina urefu wake yenyewe: andika `height: 1`. `value` ni maandishi ya mstari, katika uandishi wa `date_format`. Iweke kutoka Python (`dialog.due.value = "15-03-2026"`) na uisome kwa njia ileile; `datetime.datetime.strptime(value, format)` huigeuza kuwa tarehe.

## Katika Python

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

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `label_text` | `""` | Maelezo, yenye mfuatano mmoja wa `~A~`. |
| `label_width` | `12` | Safuwima ngapi maelezo huchukua kabla mstari haujaanza. |
| `date_format` | `"%d-%m-%Y"` | Jinsi mstari unavyoandika tarehe, kwa maagizo ya `strftime`. |
| `value` | `""` | Maandishi yaliyo katika mstari (jina mbadala la `value` ya `MaskedLine` yake). |

Watoto wake wana vitambulisho: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) na `picker` ([DateButton](date-button.md)).

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| tarakimu | Huandikwa juu ya nafasi ambazo muundo wa tarehe huzipa |
| Up, Down | Hubadilisha tarehe kwa hatua ya nafasi iliyo chini ya kishale cha kuandika: siku moja au kumi, mwezi mmoja au kumi, mwaka hadi elfu |
| Alt+Down | Hukunjua kalenda |
| Alt+herufi | Herufi yenye alama ya maelezo huelekeza lengo kwenye mstari |

Hatua huvuka mipaka kama kalenda ifanyavyo: `31-10-2026` pamoja na siku moja ni `01-11-2026`.

## Tazama pia

- [`DateField` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
