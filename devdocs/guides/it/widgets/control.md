<!-- source: bb334b16b18d -->
# Control

La base di tutto ciò a cui una finestra di dialogo può dare la tastiera: la vista che riceve il focus di Turbo
Vision. Un `Control` è un [Widget](widget.md) che prende il focus a meno che non sia disabilitato, risponde alla sua
lettera `~X~` e riceve le proprietà dichiarate come argomenti keyword del costruttore. Creane una sottoclasse per un
controllo che la libreria non ha.

![Una finestra di dialogo con un selettore di quantità, costruito su Control, e un pulsante OK](../../en/widgets/shots/control.svg)

## Nel markup

La metà in markup di un controllo dichiara ciò che contiene; come si disegna e cosa fanno i tasti spetta alla metà
scritta a mano (`stepper.py` accanto a `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Collocato in una finestra di dialogo si comporta come qualsiasi controllo: `Stepper:` con `text: "~Q~uantity"`,
`value: 3`, e l'ordine di Tab della finestra di dialogo, la sua lettera e `disabled` funzionano subito.

## In Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

È `take_declared` che fa funzionare `Stepper(value=3)`: ogni valore reattivo che la classe dichiara è un argomento
keyword. Il primo controllo della finestra di dialogo prende la tastiera, quindi l'immagine mostra il selettore con
il focus.

Un foglio di stile lo formatta in base al nome della classe, alle parti e agli stati (le variabili proprie del tema
lo mantengono nell'aspetto della finestra di dialogo):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Cosa aggiunge a Widget

| Nome | Che cos'è |
|---|---|
| `accepts_focus` | Attributo di classe: se prenderebbe la tastiera quando è abilitato. `False` per un [Label](label.md). |
| `disabled` | Lo toglie dall'ordine di Tab e lo rende grigio; `inert` è vero finché esso o un antenato è disabilitato. |
| `can_focus` | Collegato a `accepts_focus and not inert`: leggilo, non assegnarlo. |
| `key` | Ciò che modifica, per nome, per una pagina che inizializza e raccoglie i suoi controlli in base a esso. |
| `shortcut` | Valore calcolato: la `~letter~` del suo `text`, in minuscolo, oppure `""`. |
| `shortcut_match(letter)` | Se la lettera lo raggiunge in questo momento. |
| `activate(letter)` | Cosa fa la lettera: dà il focus, a meno che una sottoclasse non faccia di più (un pulsante si preme). |
| `on_mouse_click` | Prende il focus alla pressione del tasto sinistro e non rivendica nulla: chiamalo per primo da un override. |

`parse_shortcut("~O~K")` restituisce `("OK", 0, "o")`; `shortcut_runs` e `draw_caption` disegnano una didascalia con
la lettera evidenziata in una sola chiamata.

## Vedi anche

- [`Control` nel riferimento della libreria](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), il controllo dietro le caselle di controllo e i pulsanti di opzione
- [Widget](widget.md), e [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
