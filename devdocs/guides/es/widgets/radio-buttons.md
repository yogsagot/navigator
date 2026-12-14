<!-- source: 6d035ea79436 -->
# RadioButtons

Una columna de opciones de las que se toma exactamente una: el `TRadioButtons` de Turbo Vision. Su `value` es el
índice de la tomada. Es un [Cluster](cluster.md), como lo son [CheckBoxes](check-boxes.md).

![Tres botones de opción en un cuadro de diálogo, con el segundo tomado](../../en/widgets/shots/radio-buttons.svg)

## En el marcado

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

La respuesta se lee como índice o como su rótulo:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `items` | `[]` | Los rótulos, cada uno con una letra `~A~` opcional. |
| `value` | `0` | El índice del elemento tomado. |
| `sel` | `0` | El elemento en el que está el teclado; aquí moverlo también toma el elemento. |
| `enable_mask` | `-1` | Los elementos que se pueden tomar, un bit cada uno; un bit a cero pone el elemento en gris. |
| `tooltips` | `[]` | El tooltip de cada elemento, al paso de `items`. |
| `choice` | | El rótulo tomado, sin su marca `~` (solo lectura). |

Las filas que no caben en `height` continúan en otra columna.

## Teclas

| Tecla | Qué hace |
|---|---|
| Up, Down, Home, End | Moverse, y tomar el elemento al que se llega |
| Left, Right | La columna siguiente, cuando hay varias |
| Space | Tomar el elemento |
| Alt+letra, letra | Tomar el elemento cuyo rótulo la marca |

Un clic toma el elemento bajo el puntero.

## Véase también

- [`RadioButtons` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
