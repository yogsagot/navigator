<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Una riga le cui cifre hanno posti fissi: una data, un'ora, i permessi di un file. I separatori fanno parte della riga
e non si possono sovrascrivere; entra solo una cifra, in un posto per una cifra. Sotto c'è una
[InputLine](input-line.md), quindi sta dove ne starebbe una.

![Due righe con maschera in una finestra di dialogo: una data e i permessi di un file in ottale](../../en/widgets/shots/masked-line.svg)

## Nel markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` è la forma: `9` è un posto per una cifra, `A` un posto per la `a` o la `p` di `am`/`pm` di un'ora in formato
12 ore, e qualsiasi altra cosa viene disegnata così com'è e saltata. `mask_for("%d-%m-%Y")` (nello stesso modulo) ne
ricava una da un formato `strftime`.

## In Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` è l'intero testo, separatori compresi. Una riga vuota resta vuota finché non entra una cifra; dopo, un posto
vuoto è uno spazio, quindi controlla `value` prima di leggerlo come data.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `mask` | `""` | La forma: `9` il posto di una cifra, `A` un posto `am`/`pm`, qualsiasi altra cosa un letterale. |
| `base` | `10` | Quali cifre accetta un posto, da `0` a `base - 1`; otto per i permessi di un file. |
| `page_keys` | `True` | Se PgUp e PgDn fanno avanzare il posto di dieci; disattivato, passano oltre verso l'esterno. |
| `value` | `""` | Il testo, come quello di [InputLine](input-line.md). |

## Tasti

| Tasto | Cosa fa |
|---|---|
| Una cifra | Sovrascrive il posto sotto il cursore di testo; il cursore passa al successivo |
| `a`, `p` | Imposta il posto `am`/`pm`, ovunque sia il cursore |
| Left, Right, Home, End | Si sposta tra i posti |
| Up, Down | Fa avanzare il numero sotto il cursore del valore del posto, con riporto e ricominciando da capo |
| PgUp, PgDn | Fa avanzare di dieci volte tanto |
| Delete, Backspace | Svuota il posto sotto il cursore; Backspace poi torna indietro di uno |
| Alt+Down | Fa scendere il selettore del suo pulsante, in un [DateField](date-field.md) o in un [TimeField](time-field.md) |

Ogni altro tasto viene rifiutato, lettere e incolla compresi, a parte quelli della finestra di dialogo stessa.

## Vedi anche

- [`MaskedLine` nel riferimento della libreria](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
