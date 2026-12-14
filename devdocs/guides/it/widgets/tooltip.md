<!-- source: 9c2100ae9b4a -->
# Tooltip

Il riquadro in cui viene mostrato il `tooltip` di un widget: navkit ne mostra uno accanto al puntatore quando il
mouse si è fermato su un widget che ne ha uno, e lo toglie al successivo input. Shift+F11 mostra il tooltip del punto
in cui si trova la tastiera, per un terminale che non segnala il puntatore fermo e per chi non usa il mouse. Tu dai il
testo; il riquadro lo crea l'applicazione.

![Una finestra di dialogo con il focus sulla seconda casella di controllo, il suo tooltip mostrato sotto](../../en/widgets/shots/tooltip.svg)

## Nel markup

`tooltip` è una proprietà di ogni widget, quindi è una riga ovunque il widget sia dichiarato:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Un cluster prende un tooltip per voce (`tooltips`); una voce senza tooltip mostra il `tooltip` del cluster stesso. Un
widget senza tooltip mostra ciò che dice l'antenato più vicino che ne ha uno.

## In Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

L'immagine è Shift+F11 premuto sulla seconda casella di controllo: `app.show_focus_tooltip()` fa lo stesso dal
codice. Un widget che disegna più cose risponde in base al punto, ridefinendo `tooltip_at(x, y)`, e dice dove si
trova la tastiera tra di esse con `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Tasti in un tooltip

Una stringa semplice viene mostrata così com'è, tilde comprese, quindi un percorso non ha mai bisogno di escape. Per
distinguere un tasto con il colore `key` del tooltip, costruisci il testo con `with_keys`, che lo rende `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Proprietà

| Su qualsiasi widget | Che cos'è |
|---|---|
| `tooltip` | Ciò che mostra il mouse fermo sopra di esso; `""` per nessuno. |
| `tooltip_passes` | Se, senza un tooltip proprio, lascia rispondere i suoi antenati. `False` sulla barra di scorrimento di un elenco. |
| `tooltip_at(x, y)` | Il tooltip in un punto nelle sue coordinate: `tooltip`, se non è ridefinito. |
| `tooltip_anchor()` | Dove si trova la tastiera al suo interno, per Shift+F11: il cursore di testo, altrimenti l'angolo. |

| Sull'applicazione | Che cos'è |
|---|---|
| `tooltip_delay` | I millisecondi in cui il puntatore resta fermo prima che compaia il riquadro. |
| `show_focus_tooltip()` | Mostra subito il tooltip della tastiera; `False` dove non ce n'è. |

Il widget `Tooltip` stesso ha `text` (una riga per ogni `\n`) e `anchor`, la cella del puntatore. Si colloca una
cella sotto e a destra dell'ancora, oppure a sinistra o sopra dove supererebbe il bordo, e manda a capo le righe più
larghe dello schermo. La sua parte `::key` colora i tasti nominati in `Markup`.

## Vedi anche

- [`Tooltip` nel riferimento della libreria](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), un riquadro che se ne va da solo
- [Widget](widget.md), dove è dichiarato `tooltip`
