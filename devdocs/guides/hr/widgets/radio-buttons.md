<!-- source: 6d035ea79436 -->
# RadioButtons

Stupac izbora od kojih je odabran točno jedan: `TRadioButtons` iz Turbo Visiona. Njegov `value` je indeks odabranog.
To je [Cluster](cluster.md), kao i [CheckBoxes](check-boxes.md).

![Tri izborna gumba u dijaloškom okviru, odabran je drugi](../../en/widgets/shots/radio-buttons.svg)

## U označavanju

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

## U Pythonu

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

Odgovor čitajte kao indeks ili kao njegov natpis:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `items` | `[]` | Natpisi, svaki s neobaveznim slovom `~A~`. |
| `value` | `0` | Indeks odabrane stavke. |
| `sel` | `0` | Stavka na kojoj je tipkovnica; ovdje njezino pomicanje ujedno odabire stavku. |
| `enable_mask` | `-1` | Stavke koje se mogu odabrati, po jedan bit za svaku; obrisan bit zasivljuje stavku. |
| `tooltips` | `[]` | Savjet (tooltip) svake stavke, usklađen s `items`. |
| `choice` | | Odabrani natpis, bez oznake `~` (samo za čitanje). |

Redci kojih ima više nego što `height` prima nastavljaju se u drugom stupcu.

## Tipke

| Tipka | Što radi |
|---|---|
| Up, Down, Home, End | Pomicanje i odabir stavke na koju se pomaknulo |
| Left, Right | Sljedeći stupac, kad ih ima više |
| Space | Odabire stavku |
| Alt+slovo, slovo | Odabire stavku čiji ga natpis označava |

Klik odabire stavku pod pokazivačem miša.

## Vidi također

- [`RadioButtons` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
