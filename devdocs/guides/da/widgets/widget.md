<!-- source: c7cb46934b2d -->
# Widget

navkits basisklasse, som alt på skærmen er: et rektangel i sin forælder, med børn, en stil fra stylesheetet og en
`render`, der tegner det. En widget af din egen er en underklasse, der erklærer sin tilstand som `reactive`-felter og
tegner dem; alt, der ændrer et af dem, gentegner den.

![Tre niveaumålere tegnet af en widget af deres egen: CPU, Memory og Disk](../../en/widgets/shots/widget.svg)

## I markup

Et dokument, hvis rod ikke har nogen basisklasse, `Name:`, nedarver fra `Widget`. Markup bygger en widget af andre;
en, der tegner sig selv, gør det i sin håndskrevne halvdels `render`.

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

En almindelig `Widget`-underklasse tager kun basisklassens nøgleordsargumenter (geometri, `parent`, `inline_style`):
dens egne reaktive felter tildeles, efter at den er lavet. En markup-komponent og en [Control](control.md) tager også
deres egne som nøgleordsargumenter. En almindelig `Widget` lægger sine børn ud i sin egen størrelse, medmindre en side
er bundet: `pin_rect` binder alle fire.

Et stylesheet styler den nye klasse ved dens navn og dens dele efter `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Tekst tegnes med `draw_text` eller `draw_runs`, aldrig én celle ad gangen, så hebraisk og arabisk kommer ud i den
rigtige rækkefølge.

## Hvad en underklasse bruger

| Navn | Hvad det er |
|---|---|
| `x`, `y`, `width`, `height` | Dens plads i forælderen. Bind dem (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) for at beholde dem. |
| `visible` | Om den og dens børn tegnes og kan nås. |
| `can_focus` | Om den tager tastaturet; `focus()` giver den det. |
| `tooltip` | Hvad musen, der hviler på den, viser; `tooltip_at(x, y)` til en widget, der tegner flere ting. |
| `inline_style`, `merge_style()` | Dens egne deklarationer, over stylesheetets. `style` beregnes ud fra begge. |
| `parts`, `part_style(name, **states)` | De stykker, den tegner med deres eget udseende, og hvordan hvert ser ud i en tilstand. |
| `default_height` | Dens højde, når ingen er givet. |
| `render(surface)` | Tegner den, i dens egne koordinater. |
| `mounted()`, `unmounting()` | Når den kommer ind i et levende træ, og når den forlader det: effekter og timere startes og stoppes her. |
| `on_key`, `on_mouse_click`, `on_<event>` | Handlere, alle `async`; `True` betyder håndteret. |
| `keys` | En tastetabel, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Dens børn. |
| `emit(event)` | Sender en hændelse op til den og dens forfædre. |

## Se også

- [`Widget` i biblioteksreferencen](../../../reference/navkit/widget.md#widget)
- [Control](control.md), basen for alt, hvad en dialogboks kan give fokus
- [Widgets fra Python](../11-widgets-from-python.md) og [Stylesheets](../06-stylesheets.md)
