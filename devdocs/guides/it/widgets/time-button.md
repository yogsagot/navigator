<!-- source: 5f9aca1879be -->
# TimeButton

Il `▐↓▌` accanto a una riga di ora, e il `TimePicker` che fa scendere: un piccolo quadrante con le ore, i minuti e i
secondi affiancati e una freccia sopra e sotto ciascuno. Il pulsante legge la sua riga secondo `time_format`, si apre
su quell'ora (o su adesso) e riscrive l'ora scelta con la stessa grafia. Un [TimeField](time-field.md) è una
didascalia, una riga e questo pulsante in uno.

![Una riga di ora con il suo selettore aperto su 09:30:00](../../en/widgets/shots/time-button.svg)

## Nel markup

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

`link` indica la riga che il pulsante legge e riempie. Alt+Down nella riga apre il selettore, come fa un clic sul
pulsante.

## In Python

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

`button.open()` apre il selettore da codice; risponde con il `TimePicker`, oppure `None` quando la riga non può
contenere un'ora.

## Il TimePicker

| Proprietà di `TimePicker` | Predefinito | Che cos'è |
|---|---|---|
| `values` | `(0, 0, 0)` | Le ore, i minuti e i secondi, sempre nel formato 24 ore. |
| `column` | `0` | Quale di essi cambiano i tasti: 0, 1 o 2. |
| `seconds` | `True` | Se i secondi vengono mostrati e cambiati. |
| `twelve` | `False` | Se l'ora viene mostrata da 1 a 12, con una colonna `am`/`pm` per ultima. |

Il pulsante imposta `seconds` e `twelve` dal suo formato: `%S` mostra i secondi, `%p` la colonna `am`/`pm`.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `link` | `None` | La riga che il pulsante legge e riempie. |
| `time_format` | `"%H:%M:%S"` | Come la riga scrive un'ora, con le direttive di `strftime`. |

## Tasti

Nella riga:

| Tasto | Cosa fa |
|---|---|
| Alt+Down | Apre il selettore |
| Up, Down | Cambia l'ora della posizione sotto il cursore di testo |

Nel selettore:

| Tasto | Cosa fa |
|---|---|
| Left, Right, Tab, Shift+Tab | Sceglie le ore, i minuti o i secondi |
| Up, Down | Cambia di uno quello scelto, ricominciando dall'altro capo |
| PgUp, PgDn | Lo cambia di dieci |
| due cifre | Lo impostano, e si passa al successivo |
| N | Adesso |
| A, P | Mattina o pomeriggio, su un quadrante a 12 ore |
| Enter | Sceglie: l'ora va nella riga |
| Esc | Chiude, lasciando la riga com'era |

Un clic su un numero lo sceglie, un clic su `▲` o `▼` lo cambia, e la rotellina sopra un numero cambia quello.

## Vedi anche

- [`TimeButton` nel riferimento della libreria](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
