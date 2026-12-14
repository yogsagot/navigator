<!-- source: 6d035ea79436 -->
# RadioButtons

Una columna d'opcions de les quals se'n selecciona exactament una: el `TRadioButtons` de Turbo Vision. El seu `value` és
l'índex de l'opció seleccionada. Un [Cluster](cluster.md), com ho són les [CheckBoxes](check-boxes.md).

![Tres botons d'opció en un quadre de diàleg, amb el segon seleccionat](../../en/widgets/shots/radio-buttons.svg)

## En marcatge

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

## En Python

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

Llegiu la resposta com a índex o com el seu rètol:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `items` | `[]` | Els rètols, cadascun amb una lletra `~A~` opcional. |
| `value` | `0` | L'índex de l'element seleccionat. |
| `sel` | `0` | L'element on és el teclat; aquí moure'l també selecciona l'element. |
| `enable_mask` | `-1` | Els elements que es poden seleccionar, un bit per element; un bit a zero posa l'element en gris. |
| `tooltips` | `[]` | La indicació emergent de cada element, al mateix pas que `items`. |
| `choice` | | El rètol seleccionat, sense la seva marca `~` (només lectura). |

Les files que no hi caben en `height` continuen en una altra columna.

## Tecles

| Tecla | Què fa |
|---|---|
| Up, Down, Home, End | Es mou, i selecciona l'element on arriba |
| Left, Right | La columna següent, quan n'hi ha diverses |
| Space | Selecciona l'element |
| Alt+lletra, lletra | Selecciona l'element el rètol del qual la marca |

Un clic selecciona l'element que hi ha sota el punter del ratolí.

## Vegeu també

- [`RadioButtons` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
