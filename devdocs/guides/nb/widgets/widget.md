<!-- source: c7cb46934b2d -->
# Widget

navkits baseklasse, som alt på skjermen er: et rektangel i forelderen, med barn, en stil fra stilarket og en `render`
som tegner det. En egen widget er en underklasse som deklarerer tilstanden sin som `reactive`-felt og tegner dem; alt
som endrer ett av dem, tegner den på nytt.

![Tre nivåmålere tegnet av en egen widget: CPU, Memory og Disk](../../en/widgets/shots/widget.svg)

## I markering

Et dokument der roten ikke har noen base, `Name:`, avledes fra `Widget`. Markering bygger en widget av andre; en som
tegner seg selv, gjør det i `render` i den håndskrevne halvdelen.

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

En vanlig `Widget`-underklasse tar bare basens nøkkelord (geometri, `parent`, `inline_style`): de egne reaktive
feltene tilordnes etter at den er laget. En markeringskomponent, og en [Control](control.md), tar sine som nøkkelord
også. En vanlig `Widget` legger ut barna sine etter sin egen størrelse med mindre en side er bundet: `pin_rect` binder
alle fire.

Et stilark gir den nye klassen stil etter navnet, og delene dens etter `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Tekst tegnes med `draw_text` eller `draw_runs`, aldri én celle om gangen, slik at hebraisk og arabisk kommer ut i
riktig rekkefølge.

## Hva en underklasse bruker

| Navn | Hva det er |
|---|---|
| `x`, `y`, `width`, `height` | Plassen i forelderen. Bind dem (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) for å beholde dem. |
| `visible` | Om den og barna tegnes og kan nås. |
| `can_focus` | Om den tar tastaturet; `focus()` gir den det. |
| `tooltip` | Det musen som hviler på den, viser; `tooltip_at(x, y)` for en widget som tegner flere ting. |
| `inline_style`, `merge_style()` | Dens egne deklarasjoner, over stilarkets. `style` beregnes fra begge. |
| `parts`, `part_style(name, **states)` | Delene den tegner med eget utseende, og hvordan hver ser ut i en tilstand. |
| `default_height` | Høyden når ingen er gitt. |
| `render(surface)` | Tegner den, i dens egne koordinater. |
| `mounted()`, `unmounting()` | Når den blir med i et levende tre og forlater det: effekter og timere starter og stopper her. |
| `on_key`, `on_mouse_click`, `on_<event>` | Behandlere, alle `async`; `True` betyr behandlet. |
| `keys` | En tastetabell, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Barna. |
| `emit(event)` | Sender en hendelse opp til den og forfedrene. |

## Se også

- [`Widget` i bibliotekreferansen](../../../reference/navkit/widget.md#widget)
- [Control](control.md), basen for alt en dialogboks kan gi fokus
- [Widgeter fra Python](../11-widgets-from-python.md) og [Stilark](../06-stylesheets.md)
