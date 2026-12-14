<!-- source: ca0c83f4b971 -->
# StaticText

Un blocco di testo che va a capo e non prende mai la tastiera: il `TStaticText` di Turbo Vision. Le parole proprie di
una finestra di dialogo vanno in uno di questi. Una didascalia che appartiene a un controllo e gli dà il focus è
invece una [Label](label.md).

![Testo statico in una finestra di dialogo: un paragrafo a capo automatico e una riga centrata](../../en/widgets/shots/static-text.svg)

## Nel markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` è alto una riga, a meno che non dica altrimenti: dagli un `height` per il testo a capo.

## In Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Cambia ciò che dice assegnando `text`; si ridisegna.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `text` | `""` | Il testo. Può contenere ritorni a capo e una sequenza `~A~`, disegnata nel colore delle scorciatoie. |
| `align` | `"left"` | `left`, `center` o `right`, per ogni riga separatamente. |
| `wrap` | `False` | Manda a capo sulla riga successiva una riga più lunga del widget; disattivato, la riga viene tagliata. |
| `links` | `False` | Scrive un indirizzo `http://` o `https://` nel testo come collegamento ipertestuale che il terminale può aprire. |

## Vedi anche

- [`StaticText` nel riferimento della libreria](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
