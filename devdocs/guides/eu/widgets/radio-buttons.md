<!-- source: 6d035ea79436 -->
# RadioButtons

Aukeren zutabe bat, zehazki bat aukeratuta duena: Turbo Vision-en `TRadioButtons`. Bere `value` aukeratutakoaren
indizea da. [Cluster](cluster.md) bat da, [CheckBoxes](check-boxes.md) bezala.

![Hiru aukera-botoi elkarrizketa-koadro batean, bigarrena aukeratuta](../../en/widgets/shots/radio-buttons.svg)

## Markaketan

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

## Pythonen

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

Irakurri erantzuna indize gisa edo bere etiketa gisa:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `items` | `[]` | Etiketak, bakoitza aukerako `~A~` letra batekin. |
| `value` | `0` | Aukeratutako elementuaren indizea. |
| `sel` | `0` | Teklatua dagoen elementua; hemen hura mugitzeak elementua aukeratu ere egiten du. |
| `enable_mask` | `-1` | Aukera daitezkeen elementuak, bit bat bakoitzeko; garbitutako bit batek elementua grisez jartzen du. |
| `tooltips` | `[]` | Elementu bakoitzaren aholkua, `items` zerrendarekin bat. |
| `choice` | | Aukeratutako etiketa, bere `~` marka gabe (irakurtzeko soilik). |

`height` propietateak hartzen duena baino errenkada gehiago beste zutabe batean jarraitzen dute.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Up, Down, Home, End | Mugitu, eta aukeratu helmugako elementua |
| Left, Right | Hurrengo zutabea, zenbait daudenean |
| Space | Aukeratu elementua |
| Alt+letra, letra | Aukeratu etiketak letra hori markatzen duen elementua |

Klik batek sagu-erakuslearen azpiko elementua aukeratzen du.

## Ikusi hauek ere

- [`RadioButtons` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
