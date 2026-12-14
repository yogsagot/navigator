<!-- source: 2d50aa797923 -->
# DateButton

Il `▐↓▌` accanto a una riga di data, e il `Calendar` che fa scendere: il `TCalendarView` di Turbo Vision con un
cursore che sceglie. Il pulsante legge la sua riga secondo `date_format`, si apre su quel giorno (o su oggi) e riscrive
il giorno scelto con la stessa grafia. Un [DateField](date-field.md) è una didascalia, una riga e questo pulsante in
uno.

![Una riga di data con il suo calendario aperto, su marzo 2026](../../en/widgets/shots/date-button.svg)

## Nel markup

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

`link` indica la riga che il pulsante legge e riempie. Alt+Down nella riga apre il calendario, come fa un clic sul
pulsante.

## In Python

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

`button.open()` apre il calendario da codice; risponde con il `Calendar`, oppure `None` quando la riga non può
contenere una data.

## Il Calendar

Il calendario mostra un mese: il mese e l'anno tra due frecce nella riga in alto, i nomi dei giorni della settimana, sei
settimane e, sotto di esse, il giorno sotto il cursore scritto secondo `date_format` -- ciò che la scelta scriverà. Le
settimane iniziano di lunedì (`first_weekday`, oppure `CalendarView.default_first_weekday` per ogni calendario). Un
clic sul mese o sull'anno fa scendere un elenco di essi. `CalendarView` è la stessa griglia senza la cornice, per una
finestra tutta sua.

| Proprietà di `CalendarView` | Predefinito | Che cos'è |
|---|---|---|
| `day` | `2000-01-01` | Il giorno sotto il cursore; il mese mostrato è il suo mese. |
| `first_weekday` | `0` | Il giorno della settimana della prima colonna: 0 è lunedì, 6 è domenica. |
| `date_format` | `""` | Come la riga sotto le settimane scrive il giorno; se è vuoto, quella riga non c'è. |
| `system` | `"gregorian"` | Il calendario in cui è la griglia, una chiave di `navml.calendars.SYSTEMS`. |
| `label` | `""` | Il calendario in cui la riga sotto le settimane scrive il giorno. |
| `compact` | `False` | Solo le settimane che il mese ha, con la riga scritta subito sotto di esse. |

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `link` | `None` | La riga che il pulsante legge e riempie. |
| `date_format` | `"%d-%m-%Y"` | Come la riga scrive una data, con le direttive di `strftime`. |

## Tasti

Nella riga:

| Tasto | Cosa fa |
|---|---|
| Alt+Down | Apre il calendario |
| Up, Down | Cambia la data della posizione sotto il cursore di testo |

Nel calendario:

| Tasto | Cosa fa |
|---|---|
| Left, Right, Up, Down | Un giorno, una settimana |
| PgUp, PgDn | Un mese |
| Ctrl+PgUp, Ctrl+PgDn | Un anno |
| Home, End | Il primo e l'ultimo giorno del mese |
| T | Oggi |
| M, Y | Apre l'elenco dei mesi o degli anni |
| Tab, Shift+Tab | Tra i giorni, il mese e l'anno |
| Enter, Space | Sceglie il giorno: va nella riga |
| Esc | Chiude, lasciando la riga com'era |

Un clic su un giorno lo sceglie; un clic su una freccia, o la rotellina, cambia il mese.

## Vedi anche

- [`DateButton` nel riferimento della libreria](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
