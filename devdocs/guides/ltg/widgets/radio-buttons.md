<!-- source: 6d035ea79436 -->
# RadioButtons

Izvieļu stuobs, nu kurom pajimta ir tīši vīna: Turbo Vision `TRadioButtons`. Juo `value` ir pajimtuos izvielis indekss. [Cluster](cluster.md), taipat kai [CheckBoxes](check-boxes.md).

![Treis izlūsis pogys dialogā, pajimta ūtruo](../../en/widgets/shots/radio-buttons.svg)

## Īzeimēšonā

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

## Python kodā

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

Nūlasit atbiļdi kai indeksu voi kai juo parakstu:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `items` | `[]` | Paraksti, kotrs ar naoblygātu burtu `~A~`. |
| `value` | `0` | Pajimtuo elementa indekss. |
| `sel` | `0` | Elements, iz kura ir tastatura; te, juo puorvītojūt, elements teik ari pajimts. |
| `enable_mask` | `-1` | Elementi, kurus var pajimt, pa bitam kotram; nūteireits bits padora elementu palāku. |
| `tooltips` | `[]` | Kotra elementa padūms, saskaņā ar `items`. |
| `choice` | | Pajimtais paraksts bez zeimis `~` (viņ laseišonai). |

Rindys, kas naīteilpst `height`, turpynojās cytā kolonā.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Up, Down, Home, End | Puorsavītuot i pajimt elementu, iz kuru puorsavītuoja |
| Left, Right | Nuokamuo kolona, kod jūs ir vairuokys |
| Space | Pajimt elementu |
| Alt+burts, burts | Pajimt elementu, kura parakstā itys burts ir atzeimāts |

Klikšķs pajem elementu zam pelis ruodeituoja.

## Verīs ari

- [`RadioButtons` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
