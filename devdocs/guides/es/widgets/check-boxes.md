<!-- source: ab11515117ab -->
# CheckBoxes

Una columna de casillas independientes de activar y desactivar: el `TCheckBoxes` de Turbo Vision. Su `value` es un
solo número, un bit por elemento, así que tres casillas con la primera y la última marcadas se leen `0b101`. Es un
[Cluster](cluster.md), como lo son los [RadioButtons](radio-buttons.md).

![Tres casillas en un cuadro de diálogo, la primera y la última marcadas, la del medio en estado mixto](../../en/widgets/shots/check-boxes.svg)

## En el marcado

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Las marcas iniciales se dan desde Python, como un número: `dialog.options.value = 0b101`.

## En Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Se leen de vuelta por bit o por título:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` muestra una casilla como `[?]`, ni activada ni desactivada: un solo cuadro de diálogo sobre varias cosas que
no coinciden. Ese bit está desactivado en `value`. Una pulsación lo pasa a activado; un bit que esté en `tristate`
puede volver de nuevo a `[?]`.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `items` | `[]` | Los títulos, cada uno con una letra `~A~` opcional. |
| `value` | `0` | Las casillas marcadas, el bit *i* para el elemento *i*. |
| `mixed` | `0` | Las casillas que se muestran como `[?]`. |
| `tristate` | `0` | Las casillas que una pulsación puede devolver a `[?]`. |
| `sel` | `0` | El elemento en el que está el teclado; moverlo no marca nada. |
| `enable_mask` | `-1` | Los elementos que se pueden cambiar, un bit cada uno; un bit a cero pone el elemento en gris. |
| `tooltips` | `[]` | El tooltip de cada elemento, en paralelo con `items`. |
| `checked` | | Los títulos marcados, sin sus marcas `~` (solo lectura). |

Las filas que no caben en `height` continúan en otra columna. Las marcas siguen el `--marks` de la aplicación
(`[X]`, `[■]`...), o la propiedad de estilo `look`.

## Teclas

| Tecla | Qué hace |
|---|---|
| Up, Down, Home, End | Se mueven entre los elementos |
| Left, Right | La columna siguiente, cuando hay varias |
| Space | Marca o desmarca el elemento |
| Alt+letra, letra | Marca o desmarca el elemento cuyo título la lleva marcada |

Un clic marca el elemento que está bajo el puntero.

## Véase también

- [`CheckBoxes` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
