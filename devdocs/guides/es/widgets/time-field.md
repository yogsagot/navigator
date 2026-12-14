<!-- source: 2238d4e7a151 -->
# TimeField

Un rótulo, una línea que contiene una hora y el botón `▐↓▌` que despliega una esfera de reloj en la que elegirla: un
[Field](field.md) cuyo botón de historial es un [TimeButton](time-button.md). La línea es un
[MaskedLine](masked-line.md) con dígitos en los lugares que les da `time_format`.

![Un campo de hora con 09:30:00 en un cuadro de diálogo](../../en/widgets/shots/time-field.svg)

## En el marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Igual que un [DateField](date-field.md), un `TimeField` no tiene altura propia: escriba `height: 1`. `value` es el
texto de la línea escrito según `time_format`; asígnelo una vez construido el campo.

Un formato de 12 horas (`%I:%M %p`) se lee y se escribe con `am`/`pm`; un formato sin `%S` deja también los segundos
fuera de la esfera.

## En Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `label_text` | `""` | El rótulo, con un tramo `~A~`. |
| `label_width` | `12` | Cuántas columnas ocupa el rótulo antes de que empiece la línea. |
| `time_format` | `"%H:%M:%S"` | Cómo escribe la línea una hora, con las directivas de `strftime`. |
| `value` | `""` | El texto de la línea (un alias del `value` de su `MaskedLine`). |

Sus hijos tienen ids: `caption` (el [Label](label.md)), `entry` (el [MaskedLine](masked-line.md)) y `picker`
(el [TimeButton](time-button.md)).

## Teclas

| Tecla | Qué hace |
|---|---|
| dígitos | Se escriben sobre los lugares que les da el formato |
| Up, Down | Cambian la hora según la posición bajo el cursor de texto, dando la vuelta al día |
| Alt+Down | Despliega la esfera de reloj |
| Alt+letra | La letra marcada del rótulo da el foco a la línea |

Los pasos se acarrean como en un reloj: `23:59:30` más un minuto es `00:00:30`.

## Véase también

- [`TimeField` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
