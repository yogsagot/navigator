<!-- source: 5f9aca1879be -->
# TimeButton

El `▐↓▌` junto a una línea de hora, y el `TimePicker` que despliega: una pequeña esfera de reloj con las horas, los minutos y los segundos uno al lado del otro y una flecha encima y debajo de cada uno. El botón lee su línea según `time_format`, se abre en esa hora (o en la actual) y escribe de vuelta la hora elegida con la misma grafía. Un [TimeField](time-field.md) es un título, una línea y este botón en uno.

![Una línea de hora con su selector desplegado en 09:30:00](../../en/widgets/shots/time-button.svg)

## En el marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` nombra la línea que el botón lee y rellena. Alt+Down en la línea despliega el selector, igual que un clic en el botón.

## En Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` despliega el selector desde el código; devuelve el `TimePicker`, o `None` cuando la línea no admite una hora.

## El TimePicker

| Propiedad de `TimePicker` | Predeterminado | Qué es |
|---|---|---|
| `values` | `(0, 0, 0)` | Las horas, los minutos y los segundos, siempre en formato de 24 horas. |
| `column` | `0` | Cuál de ellos cambian las teclas: 0, 1 o 2. |
| `seconds` | `True` | Si los segundos se muestran y se pueden cambiar. |
| `twelve` | `False` | Si la hora se muestra de 1 a 12, con una columna `am`/`pm` al final. |

El botón fija `seconds` y `twelve` a partir de su formato: `%S` muestra los segundos, `%p` la columna `am`/`pm`.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `link` | `None` | La línea que el botón lee y rellena. |
| `time_format` | `"%H:%M:%S"` | Cómo escribe la línea una hora, con las directivas de `strftime`. |

## Teclas

En la línea:

| Tecla | Qué hace |
|---|---|
| Alt+Down | Despliega el selector |
| Up, Down | Cambia la hora en la posición bajo el cursor de texto |

En el selector:

| Tecla | Qué hace |
|---|---|
| Left, Right, Tab, Shift+Tab | Elige las horas, los minutos o los segundos |
| Up, Down | Cambia en uno el elegido, dando la vuelta |
| PgUp, PgDn | Lo cambia en diez |
| dos dígitos | Lo fijan y pasan al siguiente |
| N | Ahora |
| A, P | Mañana o tarde, en una esfera de 12 horas |
| Enter | Elige: la hora pasa a la línea |
| Esc | Cierra, dejando la línea como estaba |

Un clic en un número lo elige, un clic en `▲` o `▼` lo cambia, y la rueda sobre un número cambia ese.

## Véase también

- [`TimeButton` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
