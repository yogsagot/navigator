<!-- source: ab11515117ab -->
# CheckBoxes

Una colonna di caselle indipendenti, ciascuna attiva o disattiva: il `TCheckBoxes` di Turbo Vision. Il suo `value` è
un solo numero, un bit per voce, quindi tre caselle con la prima e l'ultima spuntate valgono `0b101`. È un
[Cluster](cluster.md), come lo sono i [RadioButtons](radio-buttons.md).

![Tre caselle di controllo in una finestra di dialogo, la prima e l'ultima spuntate, quella centrale indeterminata](../../en/widgets/shots/check-boxes.svg)

## Nel markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Imposta le spunte iniziali da Python, come numero: `dialog.options.value = 0b101`.

## In Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Rileggile per bit o per didascalia:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` mostra una casella come `[?]`, né attiva né disattiva: una sola finestra di dialogo su più oggetti che non
concordano. Un bit di questo tipo è spento in `value`. Una pressione lo porta ad attivo; un bit in `tristate` può
tornare di nuovo a `[?]`.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `items` | `[]` | Le didascalie, ciascuna con una lettera `~A~` facoltativa. |
| `value` | `0` | Le caselle spuntate, il bit *i* per la voce *i*. |
| `mixed` | `0` | Le caselle mostrate come `[?]`. |
| `tristate` | `0` | Le caselle che una pressione può riportare a `[?]`. |
| `sel` | `0` | La voce su cui si trova la tastiera; spostarla non spunta nulla. |
| `enable_mask` | `-1` | Le voci modificabili, un bit ciascuna; un bit spento rende grigia la voce. |
| `tooltips` | `[]` | Il tooltip di ciascuna voce, di pari passo con `items`. |
| `checked` | | Le didascalie spuntate senza i segni `~` (sola lettura). |

Le righe che superano `height` proseguono in un'altra colonna. I segni seguono l'opzione `--marks` dell'applicazione
(`[X]`, `[■]`...), oppure la proprietà di stile `look`.

## Tasti

| Tasto | Cosa fa |
|---|---|
| Up, Down, Home, End | Si sposta tra le voci |
| Left, Right | La colonna successiva, quando ce ne sono più d'una |
| Space | Spunta o toglie la spunta alla voce |
| Alt+lettera, lettera | Spunta o toglie la spunta alla voce la cui didascalia segna quella lettera |

Un clic spunta la voce sotto il puntatore.

## Vedi anche

- [`CheckBoxes` nel riferimento della libreria](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
