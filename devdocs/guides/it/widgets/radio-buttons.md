<!-- source: 6d035ea79436 -->
# RadioButtons

Una colonna di scelte di cui ne è presa esattamente una: il `TRadioButtons` di Turbo Vision. Il suo `value` è
l'indice di quella presa. È un [Cluster](cluster.md), come le [CheckBoxes](check-boxes.md).

![Tre pulsanti di opzione in una finestra di dialogo, con il secondo selezionato](../../en/widgets/shots/radio-buttons.svg)

## Nel markup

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

Leggi la risposta come indice o come didascalia:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `items` | `[]` | Le didascalie, ciascuna con una lettera `~A~` facoltativa. |
| `value` | `0` | L'indice della voce presa. |
| `sel` | `0` | La voce su cui si trova la tastiera; qui spostarla prende anche la voce. |
| `enable_mask` | `-1` | Le voci che si possono prendere, un bit ciascuna; un bit azzerato rende la voce grigia. |
| `tooltips` | `[]` | Il tooltip di ogni voce, allineato con `items`. |
| `choice` | | La didascalia presa, senza il segno `~` (sola lettura). |

Le righe in più rispetto a quante ne contiene `height` continuano in un'altra colonna.

## Tasti

| Tasto | Cosa fa |
|---|---|
| Up, Down, Home, End | Spostamento, prendendo la voce raggiunta |
| Left, Right | La colonna successiva, quando ce ne sono diverse |
| Space | Prende la voce |
| Alt+lettera, lettera | Prende la voce la cui didascalia evidenzia quella lettera |

Un clic prende la voce sotto il puntatore.

## Vedi anche

- [`RadioButtons` nel riferimento della libreria](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
