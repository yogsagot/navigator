<!-- source: 2d50aa797923 -->
# DateButton

O `▐↓▌` ao carón dunha liña de data, e o `Calendar` que desprega: o `TCalendarView` de Turbo Vision cun cursor que
escolle. O botón le a súa liña segundo `date_format`, ábrese nese día (ou hoxe) e escribe de volta o día escollido
coa mesma grafía. Un [DateField](date-field.md) é un rótulo, unha liña e este botón nun só.

![Unha liña de data co seu calendario despregado, en marzo de 2026](../../en/widgets/shots/date-button.svg)

## En marcado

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

`link` nomea a liña que o botón le e enche. Alt+Down na liña desprega o calendario, igual que un clic no botón.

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

`button.open()` desprega o calendario desde código; devolve o `Calendar`, ou `None` cando a liña non admite unha data.

## O calendario

O calendario mostra un mes: o mes e o ano entre dúas frechas na fila superior, os nomes dos días da semana, seis
semanas e, debaixo delas, o día baixo o cursor escrito segundo `date_format`, que é o que escribirá a escolla. As
semanas comezan o luns (`first_weekday`, ou `CalendarView.default_first_weekday` para todos os calendarios). Un clic
no mes ou no ano desprega unha lista deles. `CalendarView` é a mesma grella sen o marco, para unha xanela propia.

| Propiedade de `CalendarView` | Por defecto | Que é |
|---|---|---|
| `day` | `2000-01-01` | O día baixo o cursor; o mes que se mostra é o seu. |
| `first_weekday` | `0` | O día da semana da primeira columna: 0 é o luns, 6 o domingo. |
| `date_format` | `""` | Como escribe o día a fila de baixo das semanas; baleiro, non hai tal fila. |
| `system` | `"gregorian"` | O calendario no que está a grella, unha clave de `navml.calendars.SYSTEMS`. |
| `label` | `""` | O calendario no que escribe o día a fila de baixo das semanas. |
| `compact` | `False` | Só as semanas que ten o mes, coa fila escrita xusto debaixo delas. |

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `link` | `None` | A liña que o botón le e enche. |
| `date_format` | `"%d-%m-%Y"` | Como escribe a liña unha data, coas directivas de `strftime`. |

## Teclas

Na liña:

| Tecla | Que fai |
|---|---|
| Alt+Down | Desprega o calendario |
| Up, Down | Cambia a data na posición baixo o cursor de texto |

No calendario:

| Tecla | Que fai |
|---|---|
| Left, Right, Up, Down | Un día, unha semana |
| PgUp, PgDn | Un mes |
| Ctrl+PgUp, Ctrl+PgDn | Un ano |
| Home, End | O primeiro e o último día do mes |
| T | Hoxe |
| M, Y | Desprega a lista de meses ou de anos |
| Tab, Shift+Tab | Entre os días, o mes e o ano |
| Enter, Space | Escolle o día: vai á liña |
| Esc | Pecha, deixando a liña como estaba |

Un clic nun día escólleo; un clic nunha frecha, ou a roda do rato, cambia o mes.

## Vexa tamén

- [`DateButton` na referencia da biblioteca](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
