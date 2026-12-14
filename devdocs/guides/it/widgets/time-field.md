<!-- source: 2238d4e7a151 -->
# TimeField

Una didascalia, una riga che contiene un orario e il pulsante `▐↓▌` che apre un quadrante di orologio da cui
sceglierne uno: un [Field](field.md) il cui pulsante della cronologia è un [TimeButton](time-button.md). La riga è
una [MaskedLine](masked-line.md) con le cifre nelle posizioni che `time_format` assegna loro.

![Un TimeField che contiene 09:30:00 in una finestra di dialogo](../../en/widgets/shots/time-field.svg)

## Nel markup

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

Come un [DateField](date-field.md), un `TimeField` non ha un'altezza propria: scrivi `height: 1`. `value` è il testo
della riga scritto secondo `time_format`; impostalo una volta costruito il campo.

Un formato a 12 ore (`%I:%M %p`) si legge e si scrive con `am`/`pm`; un formato senza `%S` toglie i secondi anche
dal quadrante.

## In Python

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

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `label_text` | `""` | La didascalia, con una sequenza `~A~`. |
| `label_width` | `12` | Quante colonne occupa la didascalia prima che inizi la riga. |
| `time_format` | `"%H:%M:%S"` | Come la riga scrive un orario, con le direttive di `strftime`. |
| `value` | `""` | Il testo nella riga (un alias del `value` della sua `MaskedLine`). |

I suoi figli hanno degli id: `caption` (il [Label](label.md)), `entry` (la [MaskedLine](masked-line.md)) e `picker`
(il [TimeButton](time-button.md)).

## Tasti

| Tasto | Cosa fa |
|---|---|
| cifre | Digitate sopra le posizioni che il formato assegna loro |
| Up, Down | Spostano l'orario di un passo nella posizione sotto il cursore di testo, ricominciando da capo a fine giornata |
| Alt+Down | Apre il quadrante dell'orologio |
| Alt+lettera | La lettera evidenziata della didascalia dà il focus alla riga |

Il passo fa riporto come in un orologio: `23:59:30` più un minuto fa `00:00:30`.

## Vedi anche

- [`TimeField` nel riferimento della libreria](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
