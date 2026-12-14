<!-- source: c7cb46934b2d -->
# Widget

navkits basklass, som allt på skärmen är: en rektangel i sin förälder, med barn, en stil från formatmallen och en
`render` som ritar den. En egen widget är en underklass som deklarerar sitt tillstånd som `reactive`-fält och ritar
dem; allt som ändrar ett av dem ritar om den.

![Tre nivåmätare ritade av en egen widget: CPU, Memory och Disk](../../en/widgets/shots/widget.svg)

## I märkspråket

Ett dokument vars rot saknar bas, `Name:`, härleds från `Widget`. Märkspråket bygger en widget av andra; en som ritar
sig själv gör det i sin handskrivna halvas `render`.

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

## I Python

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

En vanlig underklass till `Widget` tar bara basklassens nyckelord (geometri, `parent`, `inline_style`): dess egna
reaktiva fält tilldelas efter att den har skapats. En komponent i märkspråket, och en [Control](control.md), tar även
sina egna som nyckelord. En vanlig `Widget` lägger ut sina barn i sin egen storlek om inte en sida är bunden:
`pin_rect` binder alla fyra.

En formatmall stilsätter den nya klassen efter dess namn, och dess delar efter `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Text ritas med `draw_text` eller `draw_runs`, aldrig en cell i taget, så att hebreiska och arabiska kommer ut i rätt
ordning.

## Vad en underklass använder

| Namn | Vad det är |
|---|---|
| `x`, `y`, `width`, `height` | Dess plats i föräldern. Bind dem (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) för att behålla dem. |
| `visible` | Om den och dess barn ritas och nås. |
| `can_focus` | Om den tar tangentbordet; `focus()` ger den det. |
| `tooltip` | Vad musen vilande på den visar; `tooltip_at(x, y)` för en widget som ritar flera saker. |
| `inline_style`, `merge_style()` | Dess egna deklarationer, ovanpå formatmallens. `style` beräknas från båda. |
| `parts`, `part_style(name, **states)` | Bitarna som den ritar med egna utseenden, och hur var och en ser ut i ett tillstånd. |
| `default_height` | Dess höjd när ingen ges. |
| `render(surface)` | Ritar den, i dess egna koordinater. |
| `mounted()`, `unmounting()` | När den går med i ett levande träd och lämnar det: effekter och timrar startar och stoppar här. |
| `on_key`, `on_mouse_click`, `on_<event>` | Hanterare, alla `async`; `True` betyder hanterad. |
| `keys` | En tangenttabell, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Dess barn. |
| `emit(event)` | Skickar en händelse till den och dess förfäder. |

## Se även

- [`Widget` i biblioteksreferensen](../../../reference/navkit/widget.md#widget)
- [Control](control.md), basen för allt som en dialogruta kan ge fokus
- [Widgetar från Python](../11-widgets-from-python.md) och [Formatmallar](../06-stylesheets.md)
