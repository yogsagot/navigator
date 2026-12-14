<!-- source: c7cb46934b2d -->
# Widget

La classe base de navkit, que és tot el que hi ha a la pantalla: un rectangle dins del seu pare, amb fills, un estil
del full d'estils i un `render` que el pinta. Un giny propi és una subclasse que declara el seu estat com a camps
`reactive` i els pinta; qualsevol cosa que en canviï un el torna a pintar.

![Tres indicadors de nivell dibuixats per un giny propi: CPU, Memory i Disk](../../en/widgets/shots/widget.svg)

## En marcatge

Un document l'arrel del qual no té base, `Name:`, deriva de `Widget`. El marcatge construeix un giny a partir d'altres;
un que es pinta ell mateix ho fa al `render` de la seva meitat escrita a mà.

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

## En Python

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

Una subclasse de `Widget` simple només pren les paraules clau de la base (geometria, `parent`, `inline_style`): els
seus camps reactius propis s'assignen després de crear-la. Un component de marcatge, i un [Control](control.md),
prenen també els seus com a paraules clau. Un `Widget` simple disposa els seus fills a la seva pròpia mida tret que
un costat estigui vinculat: `pin_rect` vincula els quatre.

Un full d'estils dona estil a la nova classe pel seu nom, i a les seves parts després de `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

El text es pinta amb `draw_text` o `draw_runs`, mai cel·la a cel·la, perquè l'hebreu i l'àrab surtin en ordre.

## Què fa servir una subclasse

| Nom | Què és |
|---|---|
| `x`, `y`, `width`, `height` | El seu lloc dins del pare. Vinculeu-los (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) per mantenir-los. |
| `visible` | Si ell i els seus fills es pinten i s'hi arriba. |
| `can_focus` | Si pren el teclat; `focus()` l'hi dona. |
| `tooltip` | El que mostra el ratolí quan hi reposa; `tooltip_at(x, y)` per a un giny que pinta diverses coses. |
| `inline_style`, `merge_style()` | Les seves pròpies declaracions, per sobre de les del full d'estils. `style` es calcula a partir de totes dues. |
| `parts`, `part_style(name, **states)` | Les peces que pinta amb aspecte propi, i com es veu cadascuna en un estat. |
| `default_height` | La seva alçada quan no se n'hi dona cap. |
| `render(surface)` | El pinta, en les seves pròpies coordenades. |
| `mounted()`, `unmounting()` | Quan entra en un arbre viu i quan en surt: els efectes i els temporitzadors comencen i s'aturen aquí. |
| `on_key`, `on_mouse_click`, `on_<event>` | Gestors, tots `async`; `True` vol dir gestionat. |
| `keys` | Una taula de tecles, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Els seus fills. |
| `emit(event)` | Emet un esdeveniment cap a ell i els seus avantpassats. |

## Vegeu també

- [`Widget` a la referència de la biblioteca](../../../reference/navkit/widget.md#widget)
- [Control](control.md), la base de tot el que pot tenir el focus en un quadre de diàleg
- [Ginys des de Python](../11-widgets-from-python.md) i [Fulls d'estils](../06-stylesheets.md)
