<!-- source: 6d035ea79436 -->
# RadioButtons

Safu wima ya machaguo ambayo hasa moja huchukuliwa: `TRadioButtons` ya Turbo Vision. `value` yake ni faharasa ya lile lililochukuliwa. Ni [Cluster](cluster.md), kama [CheckBoxes](check-boxes.md) zilivyo.

![Vitufe vitatu vya redio katika kisanduku cha mazungumzo, cha pili kimechukuliwa](../../en/widgets/shots/radio-buttons.svg)

## Katika markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Katika Python

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Soma jibu kama faharasa au kama maelezo yake:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `items` | `[]` | Maelezo, kila moja likiwa na herufi ya `~A~` ya hiari. |
| `value` | `0` | Faharasa ya kipengee kilichochukuliwa. |
| `sel` | `0` | Kipengee ambacho kibodi iko juu yake; hapa kukisogeza huchukua kipengee pia. |
| `enable_mask` | `-1` | Vipengee vinavyoweza kuchukuliwa, biti moja kila kimoja; biti iliyofutwa hufanya kipengee kuwa kijivu. |
| `tooltips` | `[]` | Kidokezo cha kila kipengee, sambamba na `items`. |
| `choice` | | Maelezo yaliyochukuliwa, bila alama yake ya `~` (ya kusoma tu). |

Safu nyingi kuliko `height` inavyoshikilia huendelea katika safu wima nyingine.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Up, Down, Home, End | Husogea, na kuchukua kipengee kilichosogezewa |
| Left, Right | Safu wima inayofuata, zikiwa kadhaa |
| Space | Huchukua kipengee |
| Alt+herufi, herufi | Huchukua kipengee ambacho maelezo yake yanaiwekea alama |

Kubofya huchukua kipengee kilicho chini ya kielekezi cha kipanya.

## Tazama pia

- [`RadioButtons` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
