<!-- source: 6d035ea79436 -->
# RadioButtons

Een kolom keuzes waarvan er precies één wordt genomen: de `TRadioButtons` van Turbo Vision. Zijn `value` is de index
van de genomen keuze. Een [Cluster](cluster.md), zoals [CheckBoxes](check-boxes.md).

![Drie keuzerondjes in een dialoogvenster, het tweede gekozen](../../en/widgets/shots/radio-buttons.svg)

## In opmaak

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

## In Python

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

Lees het antwoord als index of als zijn opschrift:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `items` | `[]` | De opschriften, elk met een optionele `~A~`-letter. |
| `value` | `0` | De index van het gekozen item. |
| `sel` | `0` | Het item waarop het toetsenbord staat; hier kiest het verplaatsen ervan het item ook. |
| `enable_mask` | `-1` | De items die gekozen kunnen worden, een bit per item; een gewist bit maakt het item grijs. |
| `tooltips` | `[]` | De tooltip van elk item, in de pas met `items`. |
| `choice` | | Het gekozen opschrift, zonder zijn `~`-markering (alleen-lezen). |

Meer rijen dan `height` bevat gaan verder in een volgende kolom.

## Toetsen

| Toets | Wat het doet |
|---|---|
| Up, Down, Home, End | Bewegen, en het item kiezen waarnaar bewogen wordt |
| Left, Right | De volgende kolom, als er meerdere zijn |
| Space | Kiest het item |
| Alt+letter, letter | Kiest het item waarvan het opschrift die letter markeert |

Een klik kiest het item onder de aanwijzer.

## Zie ook

- [`RadioButtons` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
