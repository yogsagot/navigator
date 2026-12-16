<!-- source: 5f9aca1879be -->
# TimeButton

O `▐↓▌` ao carón dunha liña de hora, e o `TimePicker` que desprega: unha pequena esfera do reloxo coas horas, os
minutos e os segundos lado a lado e unha frecha enriba e debaixo de cada un. O botón le a súa liña segundo
`time_format`, ábrese nesa hora (ou na actual) e escribe de volta a hora escollida coa mesma grafía. Un
[TimeField](time-field.md) é un rótulo, unha liña e este botón nun só.

![Unha liña de hora co seu selector despregado nas 09:30:00](../../en/widgets/shots/time-button.svg)

## En marcado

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

`link` nomea a liña que o botón le e enche. Alt+Down na liña desprega o selector, igual que un clic no botón.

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

`button.open()` desprega o selector desde código; devolve o `TimePicker`, ou `None` cando a liña non admite unha hora.

## O TimePicker

| Propiedade de `TimePicker` | Por defecto | Que é |
|---|---|---|
| `values` | `(0, 0, 0)` | As horas, os minutos e os segundos, sempre en formato de 24 horas. |
| `column` | `0` | Cal deles cambian as teclas: 0, 1 ou 2. |
| `seconds` | `True` | Se se mostran e se cambian os segundos. |
| `twelve` | `False` | Se a hora se mostra de 1 a 12, cunha columna `am`/`pm` ao final. |

O botón fixa `seconds` e `twelve` a partir do seu formato: `%S` mostra os segundos, `%p` a columna `am`/`pm`.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `link` | `None` | A liña que o botón le e enche. |
| `time_format` | `"%H:%M:%S"` | Como escribe a liña unha hora, coas directivas de `strftime`. |

## Teclas

Na liña:

| Tecla | Que fai |
|---|---|
| Alt+Down | Desprega o selector |
| Up, Down | Cambia a hora na posición baixo o cursor de texto |

No selector:

| Tecla | Que fai |
|---|---|
| Left, Right, Tab, Shift+Tab | Escolle as horas, os minutos ou os segundos |
| Up, Down | Cambia o escollido nunha unidade, dando a volta |
| PgUp, PgDn | Cámbiao en dez |
| dous díxitos | Fíxano e pasan ao seguinte |
| N | Agora |
| A, P | Mañá ou tarde, nunha esfera de 12 horas |
| Enter | Escolle: a hora vai á liña |
| Esc | Pecha, deixando a liña como estaba |

Un clic nun número escólleo, un clic en `▲` ou `▼` cámbiao, e a roda do rato sobre un número cambia ese.

## Vexa tamén

- [`TimeButton` na referencia da biblioteca](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
