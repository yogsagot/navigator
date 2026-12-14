<!-- source: 1cf80c3f3072 -->
# Dialog

Un riquadro modale, con cornice e centrato, con una fila di pulsanti e una risposta: il `TDialog` di Turbo Vision.
Ogni altro controllo di questa vetrina di solito vive in uno di essi. Una finestra di dialogo è un [Modal](modal.md)
con dei pulsanti.

![Una finestra di dialogo che chiede se eliminare un file, con Yes e No](../../en/widgets/shots/dialog.svg)

## Nel markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## In Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Eseguirla e leggerne la risposta

`execute(app)` mostra la finestra di dialogo e risponde quando si chiude. Un gestore non la attende mai: avvia un task
che lo fa, altrimenti il ciclo dei frame si blocca in un deadlock.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Ciò che risponde dipende dalla fila di pulsanti; OK risponde ciò che restituisce `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `title` | `""` | La didascalia sul bordo superiore. |
| `buttons` | `"ok-cancel"` | La fila: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` oppure `none`. |
| `prompt` | `""` | Una riga di testo sopra i pulsanti. |
| `modal_width`, `modal_height` | `50`, `10` | La dimensione che chiede; viene centrata. |
| `first_focus` | `None` | Il controllo a cui va per primo la tastiera. |
| `help_topic` | `""` | Ciò che F1 mostra mentre la tastiera è qui dentro. |
| `closable` | `True` | Se l'angolo `[■]` viene disegnato e la chiude. |
| `close_on_outside_click` | `False` | Se un clic all'esterno la annulla, come fa Esc. |
| `buttons_row` | i propri | I pulsanti propri della finestra di dialogo, ultimi nell'ordine di tabulazione; elenca i tuoi con `buttons: "none"`. |

| Risposta | Fila |
|---|---|
| `accept()` / `None` | OK / Annulla o Esc |
| `True` / `False` / `None` | Sì / No / Annulla o Esc |

## Tasti

| Tasto | Cosa fa |
|---|---|
| Tab, Shift+Tab | Il controllo successivo o precedente; i pulsanti della finestra di dialogo vengono per ultimi |
| Alt+lettera | Il controllo la cui didascalia segna quella lettera con `~` |
| Enter | Il pulsante predefinito (OK, Sì) |
| Esc | Annulla: la finestra di dialogo risponde `None` |

## Vedi anche

- [`Dialog` nel riferimento della libreria](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
