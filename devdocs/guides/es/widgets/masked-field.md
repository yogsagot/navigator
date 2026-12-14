<!-- source: 36b89890519f -->
# MaskedField

Un título y un [MaskedLine](masked-line.md) uno al lado del otro: dígitos en lugares fijos, y nada más. La forma de
un [Field](field.md), sin el botón de historial.

![Un campo con máscara en un cuadro de diálogo, con una hora](../../en/widgets/shots/masked-field.svg)

## En el marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## En Python

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` llega a la línea de dentro (`field.entry.value`) en ambos sentidos.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `value` | `""` | El texto de la línea (un alias de `entry.value`). |
| `label_text` | `""` | El título, con un tramo `~A~`. |
| `label_width` | `12` | Las columnas que ocupa el título antes de que empiece la línea. |
| `mask` | `""` | La forma: `9` es el lugar de un dígito; cualquier otra cosa, un literal. |
| `base` | `10` | Qué dígitos admite un lugar, de `0` a `base - 1`. |
| `page_keys` | `True` | Si PgUp y PgDn cambian la línea de diez en diez, o pasan hacia fuera. |
| `key` | `""` | Lo que edita el campo, por nombre, para una página que inicializa y recoge sus campos. |

Sus partes tienen id: `caption` (el `Label`) y `entry` (el `MaskedLine`).

## Teclas

Alt+letra pone el teclado en la línea; todas las demás teclas son las del [MaskedLine](masked-line.md).

## Véase también

- [`MaskedField` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
