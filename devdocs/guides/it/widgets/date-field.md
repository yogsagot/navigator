<!-- source: 9a294b3f4fbf -->
# DateField

Una didascalia, una riga che contiene una data e il pulsante `▐↓▌` che apre un calendario da cui sceglierne una: un
[Field](field.md) il cui pulsante della cronologia è un [DateButton](date-button.md). La riga è un
[MaskedLine](masked-line.md) con le cifre nelle posizioni che `date_format` assegna loro.

![Un campo data che contiene 15-03-2026 in una finestra di dialogo](../../en/widgets/shots/date-field.svg)

## Nel markup

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

A differenza di un [Field](field.md), un `DateField` non ha un'altezza propria: scrivi `height: 1`. `value` è il testo
della riga, scritto come vuole `date_format`. Inizializzalo da Python (`dialog.due.value = "15-03-2026"`) e rileggilo
allo stesso modo; `datetime.datetime.strptime(value, format)` lo trasforma in una data.

## In Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `label_text` | `""` | La didascalia, con un solo tratto `~A~`. |
| `label_width` | `12` | Quante colonne occupa la didascalia prima che cominci la riga. |
| `date_format` | `"%d-%m-%Y"` | Come la riga scrive una data, con le direttive di `strftime`. |
| `value` | `""` | Il testo nella riga (un alias del `value` del suo `MaskedLine`). |

I suoi figli hanno degli id: `caption` (il [Label](label.md)), `entry` (il [MaskedLine](masked-line.md)) e `picker`
(il [DateButton](date-button.md)).

## Tasti

| Tasto | Cosa fa |
|---|---|
| cifre | Digitate sopra le posizioni che il formato assegna loro |
| Up, Down | Fanno avanzare la data secondo la posizione sotto il cursore di testo: un giorno o dieci, un mese o dieci, un anno fino a mille |
| Alt+Down | Apre il calendario |
| Alt+lettera | La lettera segnata della didascalia porta il focus sulla riga |

L'avanzamento riporta come fa un calendario: `31-10-2026` più un giorno dà `01-11-2026`.

## Vedi anche

- [`DateField` nel riferimento della libreria](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
