<!-- source: c5da391243bf -->
# InputLine

Una riga di testo modificabile con un cursore di testo: il `TInputLine` di Turbo Vision. Di solito sta in una finestra
di dialogo, spesso dentro un [Field](field.md), che aggiunge una didascalia e un pulsante della cronologia.

![Una riga di input in una finestra di dialogo, che contiene "readme.txt"](../../en/widgets/shots/input-line.svg)

## Nel markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` viene inizializzato, mai collegato con un binding: il widget lo assegna a ogni pressione di tasto. Dai un testo
iniziale da Python (`dialog.new_name.value = "readme.txt"`) o come argomento keyword del costruttore.

## In Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Rileggi il testo da `accept()` o dopo che la finestra di dialogo ha risposto: `name.value`.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `value` | `""` | Il testo. Inizializzato, mai collegato. |
| `max_length` | `0` | Il testo più lungo che accetta; `0` per nessun limite. |
| `password` | `False` | Mostra ogni carattere come `*` e non ne copia nulla. |

## Tasti

| Tasto | Cosa fa |
|---|---|
| Left, Right, Home, End | Spostano il cursore di testo; Ctrl+Left/Right di parola in parola; con Shift, selezionano |
| Backspace, Delete | Cancellano un carattere, o la selezione |
| Ctrl+Insert, Ctrl+C | Copiano la selezione |
| Shift+Insert, Ctrl+V | Incollano |
| Down | Apre la cronologia, quando la riga ne ha una |

Una pressione del mouse mette il cursore di testo sotto il puntatore, un trascinamento seleziona e un doppio clic
seleziona una parola.

## Vedi anche

- [`InputLine` nel riferimento della libreria](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
