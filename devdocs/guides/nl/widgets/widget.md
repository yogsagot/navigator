<!-- source: c7cb46934b2d -->
# Widget

De basisklasse van navkit, die alles op het scherm is: een rechthoek in zijn ouder, met kinderen, een stijl uit de stylesheet, en een `render` die hem tekent. Een eigen widget is een subklasse die zijn toestand als `reactive`-velden declareert en die tekent; alles wat er een verandert, tekent hem opnieuw.

![Drie niveaumeters, getekend door een eigen widget: CPU, Memory en Disk](../../en/widgets/shots/widget.svg)

## In opmaak

Een document waarvan de root geen basis heeft, `Name:`, is afgeleid van `Widget`. Opmaak bouwt een widget uit andere op; een widget die zichzelf tekent doet dat in de `render` van zijn handgeschreven helft.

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

Een gewone `Widget`-subklasse neemt alleen de keywords van de basisklasse aan (geometrie, `parent`, `inline_style`): zijn eigen reactieve velden worden toegewezen nadat hij is gemaakt. Een opmaakcomponent, en een [Control](control.md), nemen die van henzelf ook als keywords aan. Een gewone `Widget` schikt zijn kinderen in zijn eigen grootte, tenzij een zijde gebonden is: `pin_rect` bindt alle vier.

Een stylesheet geeft de nieuwe klasse stijl via haar naam, en haar delen na `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Tekst wordt getekend met `draw_text` of `draw_runs`, nooit cel voor cel, zodat Hebreeuws en Arabisch in de juiste volgorde verschijnen.

## Wat een subklasse gebruikt

| Naam | Wat het is |
|---|---|
| `x`, `y`, `width`, `height` | Zijn plaats in de ouder. Bind ze (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) om ze te behouden. |
| `visible` | Of hij en zijn kinderen getekend en bereikt worden. |
| `can_focus` | Of hij het toetsenbord neemt; `focus()` geeft het hem. |
| `tooltip` | Wat de muis die erop rust toont; `tooltip_at(x, y)` voor een widget die meerdere dingen tekent. |
| `inline_style`, `merge_style()` | Zijn eigen declaraties, boven die van de stylesheet. `style` wordt uit beide berekend. |
| `parts`, `part_style(name, **states)` | De stukken die hij elk in een eigen uiterlijk tekent, en hoe elk eruitziet in een toestand. |
| `default_height` | Zijn hoogte wanneer er geen is gegeven. |
| `render(surface)` | Tekent hem, in zijn eigen coördinaten. |
| `mounted()`, `unmounting()` | Wanneer hij zich bij een levende boom voegt en die verlaat: effecten en timers starten en stoppen hier. |
| `on_key`, `on_mouse_click`, `on_<event>` | Handlers, allemaal `async`; `True` betekent afgehandeld. |
| `keys` | Een toetsentabel, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Zijn kinderen. |
| `emit(event)` | Zendt een event uit naar hem en zijn voorouders. |

## Zie ook

- [`Widget` in de bibliotheekreferentie](../../../reference/navkit/widget.md#widget)
- [Control](control.md), de basis van alles wat in een dialoogvenster de focus kan krijgen
- [Widgets vanuit Python](../11-widgets-from-python.md) en [Stylesheets](../06-stylesheets.md)
