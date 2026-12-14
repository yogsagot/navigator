<!-- source: a743ccc0260b -->
# Modal

Un riquadro fisso, centrato e con cornice che trattiene tutto l'input finché non si chiude: la cornice, il titolo e
l'icona di chiusura che ha ogni [Dialog](dialog.md), senza i pulsanti e la risposta. Usalo per un riquadro che mostra
qualcosa e viene tolto da codice, come un "attendere prego"; usa un `Dialog` per tutto ciò che chiede qualcosa.

![Un riquadro modale che dice che sta leggendo una directory](../../en/widgets/shots/modal.svg)

## Nel markup

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

La dimensione è collegata a `modal_width` e `modal_height`, e il riquadro è centrato: imposta questi, mai `width` e
`height`, altrimenti il riquadro viene allargato a tutto lo schermo quando è mostrato.

## In Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Un modal non ha `execute()`: lo metti su con `overlay()` dell'applicazione e lo togli con `close()`. Mentre è su, i
tasti e i clic al di fuori non raggiungono nulla, e quando si chiude il focus torna dov'era.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `title` | `""` | Centrato sul bordo superiore, con uno spazio per lato. |
| `modal_width`, `modal_height` | `50`, `10` | La dimensione che chiede; viene centrato. |
| `closable` | `True` | Se l'angolo `[■]` viene disegnato e un clic su di esso chiude il riquadro. |
| `first_focus` | `None` | Il controllo a cui va per primo la tastiera, oppure il primo nell'ordine di tabulazione. |
| `help_topic` | `""` | Ciò che F1 mostra mentre la tastiera è qui dentro. |

Proprietà di stile: `border` (`double` per impostazione predefinita) e le parti `::title` e `::icon`. Un modal proietta
un'ombra.

## Tasti

| Tasto | Cosa fa |
|---|---|
| Alt+lettera | Attiva il controllo la cui didascalia segna quella lettera con `~` |

Tab ed Esc sono quelli di un [Dialog](dialog.md); un modal semplice li lascia ai suoi controlli.

## Vedi anche

- [`Modal` nel riferimento della libreria](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
