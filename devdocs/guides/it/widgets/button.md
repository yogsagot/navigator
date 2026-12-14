<!-- source: c05477d6bb32 -->
# Button

Un riquadro da premere con una didascalia centrata e un'ombra a mezzo blocco: il `TButton` di Turbo Vision come lo
disegna DOS Navigator. `►` e `◄` segnano il pulsante che premerebbe Enter. Premuto, chiede il suo `command`, oppure
emette un clic.

![Una finestra di dialogo con un pulsante Browse accanto a un campo, sopra OK e Cancel](../../en/widgets/shots/button.svg)

## Nel markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Un pulsante è alto due righe (la faccia e l'ombra) e largo una colonna più della sua faccia. `on_click:` è un gestore
di una riga; senza riga, un clic su un figlio con un `id` arriva alla metà Python come `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## In Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Un pulsante che esegue un comando invece di emettere un clic lo riceve come `command=`: una classe o un'istanza di
comando, chiesto come lo chiederebbero un tasto o una voce di menu.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `text` | `""` | La didascalia, con un tratto `~A~` che segna la lettera che lo preme. |
| `default` | `False` | Se Enter preme questo pulsante da qualsiasi punto della finestra di dialogo. Uno per finestra di dialogo. |
| `command` | `None` | Una classe o un'istanza di comando da chiedere alla pressione; `None` emette invece un clic. |
| `flat` | `False` | Disegnato senza ombra, con la faccia che riempie il rettangolo: un piccolo pulsante di una riga accanto a una riga di input. |
| `down` | `False` | Se è disegnato premuto: tenuto sotto il mouse o sotto Space. |

## Eventi e tasti

| Evento | Quando |
|---|---|
| `ClickEvent` (`on_click`) | Premuto con Enter, Space, la sua Alt+lettera o un clic, se non ha un `command` |

| Tasto | Cosa fa |
|---|---|
| Enter, Space | Lo preme; Space fa clic quando viene rilasciato |
| Alt+lettera | Prende la tastiera e lo preme, da qualsiasi punto della finestra di dialogo |
| Left, Up, Right, Down | La tastiera al pulsante vicino della fila |

Il clic arriva quando il pulsante del mouse viene rilasciato sopra di esso. Il suo tooltip nomina i tasti che lo
premono.

## Vedi anche

- [`Button` nel riferimento della libreria](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md), [Eventi, comandi e tasti](../05-events-commands-keys.md)
