<!-- source: 5f9aca1879be -->
# TimeButton

El `▐↓▌` al costat d'una línia d'hora, i el `TimePicker` que desplega: una petita esfera de rellotge amb les hores, els
minuts i els segons l'un al costat de l'altre i una fletxa damunt i sota de cadascun. El botó llegeix la seva línia
segons `time_format`, s'obre en aquella hora (o en l'actual) i hi torna a escriure l'hora triada amb la mateixa
grafia. Un [TimeField](time-field.md) és un rètol, una línia i aquest botó en un de sol.

![Una línia d'hora amb el selector desplegat a les 09:30:00](../../en/widgets/shots/time-button.svg)

## En marcatge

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

`link` anomena la línia que el botó llegeix i omple. Alt+Down a la línia desplega el selector, com fa un clic sobre el
botó.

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

`button.open()` desplega el selector des del codi; retorna el `TimePicker`, o `None` quan la línia no pot contenir una
hora.

## El TimePicker

| Propietat de `TimePicker` | Per defecte | Què és |
|---|---|---|
| `values` | `(0, 0, 0)` | Les hores, els minuts i els segons, sempre en format de 24 hores. |
| `column` | `0` | Quin d'ells fan avançar les tecles: 0, 1 o 2. |
| `seconds` | `True` | Si els segons es mostren i es poden fer avançar. |
| `twelve` | `False` | Si l'hora es mostra de l'1 al 12, amb una columna `am`/`pm` al final. |

El botó assigna `seconds` i `twelve` a partir del seu format: `%S` mostra els segons, `%p` la columna `am`/`pm`.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `link` | `None` | La línia que el botó llegeix i omple. |
| `time_format` | `"%H:%M:%S"` | Com escriu una hora la línia, amb les directives de `strftime`. |

## Tecles

A la línia:

| Tecla | Què fa |
|---|---|
| Alt+Down | Desplega el selector |
| Up, Down | Fa avançar o retrocedir l'hora en la posició que hi ha sota el cursor de text |

Al selector:

| Tecla | Què fa |
|---|---|
| Left, Right, Tab, Shift+Tab | Tria les hores, els minuts o els segons |
| Up, Down | Fa avançar o retrocedir d'un en un el triat, tornant a començar pel principi |
| PgUp, PgDn | El fa avançar o retrocedir de deu en deu |
| dos dígits | L'assignen, i es passa al següent |
| N | Ara |
| A, P | Matí o tarda, en una esfera de 12 hores |
| Enter | Tria: l'hora va a la línia |
| Esc | Tanca, i deixa la línia com era |

Un clic sobre un número el tria, un clic sobre `▲` o `▼` el fa avançar o retrocedir, i la roda del ratolí damunt d'un
número fa avançar aquell.

## Vegeu també

- [`TimeButton` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
