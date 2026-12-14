<!-- source: 2d50aa797923 -->
# DateButton

El `▐↓▌` junto a una línea de fecha, y el `Calendar` que despliega: el `TCalendarView` de Turbo Vision con un cursor que elige. El botón lee su línea según `date_format`, se abre en ese día (o en el de hoy) y escribe de vuelta el día elegido con la misma grafía. Un [DateField](date-field.md) es un título, una línea y este botón en uno.

![Una línea de fecha con su calendario desplegado, en marzo de 2026](../../en/widgets/shots/date-button.svg)

## En el marcado

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` nombra la línea que el botón lee y rellena. Alt+Down en la línea despliega el calendario, igual que un clic en el botón.

## En Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` despliega el calendario desde el código; devuelve el `Calendar`, o `None` cuando la línea no admite una fecha.

## El Calendar

El calendario muestra un mes: el mes y el año entre dos flechas en la fila superior, los nombres de los días de la semana, seis semanas y, debajo, el día bajo el cursor escrito según `date_format`, que es lo que escribirá la elección. Las semanas empiezan en lunes (`first_weekday`, o `CalendarView.default_first_weekday` para todos los calendarios). Un clic en el mes o en el año despliega una lista de ellos. `CalendarView` es la misma cuadrícula sin el marco, para una ventana propia.

| Propiedad de `CalendarView` | Predeterminado | Qué es |
|---|---|---|
| `day` | `2000-01-01` | El día bajo el cursor; el mes mostrado es su mes. |
| `first_weekday` | `0` | El día de la semana de la primera columna: 0 es lunes, 6 es domingo. |
| `date_format` | `""` | Cómo escribe el día la fila bajo las semanas; vacío, no hay tal fila. |
| `system` | `"gregorian"` | El calendario de la cuadrícula, una clave de `navml.calendars.SYSTEMS`. |
| `label` | `""` | El calendario en el que la fila bajo las semanas escribe el día. |
| `compact` | `False` | Solo las semanas que tiene el mes, con la fila escrita justo debajo. |

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `link` | `None` | La línea que el botón lee y rellena. |
| `date_format` | `"%d-%m-%Y"` | Cómo escribe la línea una fecha, con las directivas de `strftime`. |

## Teclas

En la línea:

| Tecla | Qué hace |
|---|---|
| Alt+Down | Despliega el calendario |
| Up, Down | Cambia la fecha en la posición bajo el cursor de texto |

En el calendario:

| Tecla | Qué hace |
|---|---|
| Left, Right, Up, Down | Un día, una semana |
| PgUp, PgDn | Un mes |
| Ctrl+PgUp, Ctrl+PgDn | Un año |
| Home, End | El primer y el último día del mes |
| T | Hoy |
| M, Y | Despliega la lista de meses o de años |
| Tab, Shift+Tab | Entre los días, el mes y el año |
| Enter, Space | Elige el día: pasa a la línea |
| Esc | Cierra, dejando la línea como estaba |

Un clic en un día lo elige; un clic en una flecha, o la rueda, cambia de mes.

## Véase también

- [`DateButton` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
