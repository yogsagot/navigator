<!-- source: 6d035ea79436 -->
# RadioButtons

Unha columna de opcións das que se escolle exactamente unha: o `TRadioButtons` de Turbo Vision. O seu `value` é o
índice da escollida. É un [Cluster](cluster.md), igual que [CheckBoxes](check-boxes.md).

![Tres botóns de opción nunha caixa de diálogo, co segundo escollido](../../en/widgets/shots/radio-buttons.svg)

## En marcado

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

Lea a resposta como índice ou como o seu rótulo:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `items` | `[]` | Os rótulos, cada un cunha letra `~A~` opcional. |
| `value` | `0` | O índice do elemento escollido. |
| `sel` | `0` | O elemento no que está o teclado; aquí, movelo escolle tamén o elemento. |
| `enable_mask` | `-1` | Os elementos que se poden escoller, un bit por elemento; un bit a cero pon o elemento en gris. |
| `tooltips` | `[]` | A axuda emerxente de cada elemento, á par de `items`. |
| `choice` | | O rótulo escollido, sen a súa marca `~` (só lectura). |

As filas que non caben en `height` continúan noutra columna.

## Teclas

| Tecla | Que fai |
|---|---|
| Up, Down, Home, End | Moverse e escoller o elemento ao que se chega |
| Left, Right | A columna seguinte, cando hai varias |
| Space | Escoller o elemento |
| Alt+letra, letra | Escoller o elemento cuxo rótulo a marca |

Un clic escolle o elemento baixo o punteiro.

## Vexa tamén

- [`RadioButtons` na referencia da biblioteca](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
