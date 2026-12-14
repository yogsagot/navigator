<!-- source: 3ba862d1356b -->
# HexLine

I byte del testo di un'altra riga come coppie esadecimali, modificati in esadecimale: il `THexLine` di DOS Navigator,
che il riquadro *Trova* del visore mette sotto *Cerca*. Mostra e modifica il testo della [InputLine](input-line.md)
indicata dal suo `link`; scrivere nell'una o nell'altra cambia entrambe.

![Una finestra di dialogo con una riga di testo e, sotto, lo stesso testo come byte esadecimali](../../en/widgets/shots/hex-line.svg)

## Nel markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## In Python

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` contiene i byte. Sono il testo in `encoding`, ma una modifica in esadecimale può produrre byte che in quella
codifica non sono testo (`FF` in UTF-8): `data` li conserva, e la riga di testo mostra `U+FFFD` per ciò che non si
decodifica. Leggi `data`, non il testo, quando ti servono i byte.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `link` | `None` | La `InputLine` di cui mostra il testo; nel markup, un `id` dello stesso documento. |
| `encoding` | `"utf-8"` | Che cosa è il testo in byte. |
| `data` | `b""` | I byte, sostituiti per intero a ogni modifica. |
| `cursor` | `0` | Il byte su cui si trova il cursore. |
| `low` | `False` | Se il cursore è sul nibble basso del byte. |

## Tasti

| Tasto | Cosa fa |
|---|---|
| `0`-`9`, `A`-`F` | Imposta il nibble alto, poi quello basso, poi avanza; oltre la fine prima viene aggiunto un byte `00` |
| Left, Right | Si sposta di un nibble |
| Backspace | Cancella il byte precedente (quello sotto il cursore, se è sul suo nibble basso) |
| Delete | Cancella il byte sotto il cursore |
| Up | Il controllo precedente, come Shift+Tab |

Ogni altro tasto stampabile viene ignorato. Tab, Enter ed Esc sono della finestra di dialogo. I due cursori si seguono
a vicenda, e la riga resta da sinistra a destra su uno schermo specchiato.

## Vedi anche

- [`HexLine` nel riferimento della libreria](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
