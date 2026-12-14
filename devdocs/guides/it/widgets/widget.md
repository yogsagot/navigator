<!-- source: c7cb46934b2d -->
# Widget

La classe base di navkit, che è tutto ciò che sta sullo schermo: un rettangolo nel suo genitore, con dei figli, uno
stile dal foglio di stile e un `render` che lo disegna. Un widget tuo è una sottoclasse che dichiara il suo stato come
campi `reactive` e li disegna; qualunque cosa ne cambi uno lo ridisegna.

![Tre indicatori di livello disegnati da un widget proprio: CPU, Memory e Disk](../../en/widgets/shots/widget.svg)

## Nel markup

Un documento la cui radice non ha una base, `Name:`, deriva da `Widget`. Il markup costruisce un widget a partire da
altri; uno che si disegna da sé lo fa nel `render` della sua metà scritta a mano.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## In Python

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

Una semplice sottoclasse di `Widget` accetta solo gli argomenti keyword della base (geometria, `parent`,
`inline_style`): i suoi campi reattivi si assegnano dopo averla creata. Un componente di markup, e un
[Control](control.md), accettano anche i propri come argomenti keyword. Un semplice `Widget` dispone i suoi figli
nella propria dimensione, a meno che un lato non sia collegato: `pin_rect` li collega tutti e quattro.

Un foglio di stile dà lo stile alla nuova classe tramite il suo nome, e alle sue parti dopo `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Il testo si disegna con `draw_text` o `draw_runs`, mai una cella alla volta, così l'ebraico e l'arabo escono
nell'ordine giusto.

## Che cosa usa una sottoclasse

| Nome | Che cos'è |
|---|---|
| `x`, `y`, `width`, `height` | Il suo posto nel genitore. Collegali (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) per mantenerli. |
| `visible` | Se esso e i suoi figli vengono disegnati e raggiunti. |
| `can_focus` | Se prende la tastiera; `focus()` gliela dà. |
| `tooltip` | Ciò che mostra il mouse fermo sopra di esso; `tooltip_at(x, y)` per un widget che disegna più cose. |
| `inline_style`, `merge_style()` | Le sue dichiarazioni, sopra quelle del foglio di stile. `style` è calcolato da entrambi. |
| `parts`, `part_style(name, **states)` | I pezzi che disegna con un aspetto proprio, e come appare ciascuno in uno stato. |
| `default_height` | La sua altezza quando non ne viene data una. |
| `render(surface)` | Lo disegna, nelle sue coordinate. |
| `mounted()`, `unmounting()` | Quando entra in un albero attivo e quando lo lascia: effetti e timer partono e si fermano qui. |
| `on_key`, `on_mouse_click`, `on_<event>` | Gestori, tutti `async`; `True` significa gestito. |
| `keys` | Una tabella dei tasti, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | I suoi figli. |
| `emit(event)` | Solleva un evento verso di esso e i suoi antenati. |

## Vedi anche

- [`Widget` nel riferimento della libreria](../../../reference/navkit/widget.md#widget)
- [Control](control.md), la base di tutto ciò che in una finestra di dialogo può ricevere il focus
- [Widget da Python](../11-widgets-from-python.md) e [Fogli di stile](../06-stylesheets.md)
