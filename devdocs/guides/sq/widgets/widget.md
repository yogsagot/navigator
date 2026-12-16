<!-- source: c7cb46934b2d -->
# Widget

Klasa bazë e navkit, që është çdo gjë në ekran: një drejtkëndësh brenda prindit të vet, me fëmijë, një stil nga fleta
e stilit dhe një `render` që e vizaton. Një widget i juaji është një nënklasë që e deklaron gjendjen e saj si fusha
`reactive` dhe i vizaton ato; çdo gjë që ndryshon njërën e rivizaton.

![Tre matës niveli të vizatuar nga një widget i vetin: CPU, Memory dhe Disk](../../en/widgets/shots/widget.svg)

## Në shënjim

Një dokument rrënja e të cilit nuk ka klasë bazë, `Name:`, rrjedh nga `Widget`. Shënjimi ndërton një widget nga të
tjerë; një widget që vizaton vetveten e bën këtë në `render` të gjysmës së tij të shkruar me dorë.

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

## Në Python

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

Një nënklasë e thjeshtë e `Widget` merr vetëm fjalët kyçe të klasës bazë (gjeometrinë, `parent`, `inline_style`):
fushat e saj reaktive caktohen pasi të jetë krijuar. Një komponent shënjimi, dhe një [Control](control.md), i marrin
edhe të vetat si fjalë kyçe. Një `Widget` i thjeshtë i shtrin fëmijët e tij në madhësinë e vet, përveç nëse një anë
është e lidhur: `pin_rect` i lidh të katërta.

Një fletë stili e stilizon klasën e re sipas emrit të saj, dhe pjesët e saj pas `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Teksti vizatohet me `draw_text` ose `draw_runs`, kurrë një qelizë në një kohë, kështu që hebraishtja dhe arabishtja
dalin me radhën e duhur.

## Çfarë përdor një nënklasë

| Emri | Çfarë është |
|---|---|
| `x`, `y`, `width`, `height` | Vendi i tij te prindi. Lidhini (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) për t'i mbajtur. |
| `visible` | Nëse ai dhe fëmijët e tij vizatohen dhe arrihen. |
| `can_focus` | Nëse merr tastierën; `focus()` ia jep. |
| `tooltip` | Çfarë tregon miu kur qëndron mbi të; `tooltip_at(x, y)` për një widget që vizaton disa gjëra. |
| `inline_style`, `merge_style()` | Deklaratat e veta, mbi ato të fletës. `style` llogaritet nga të dyja. |
| `parts`, `part_style(name, **states)` | Copat që vizaton me pamje të tyre, dhe si duket secila në një gjendje. |
| `default_height` | Lartësia e tij kur nuk jepet asnjë. |
| `render(surface)` | E vizaton, në koordinatat e veta. |
| `mounted()`, `unmounting()` | Kur bashkohet me një pemë të gjallë dhe kur e lë: efektet dhe kohëmatësit nisin dhe ndalen këtu. |
| `on_key`, `on_mouse_click`, `on_<event>` | Trajtuesit, të gjithë `async`; `True` do të thotë i trajtuar. |
| `keys` | Një tabelë tastesh, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Fëmijët e tij. |
| `emit(event)` | Ngre një ngjarje te ai dhe te paraardhësit e tij. |

## Shihni edhe

- [`Widget` në referencën e bibliotekës](../../../reference/navkit/widget.md#widget)
- [Control](control.md), baza e gjithçkaje që një kuti dialogu mund ta fokusojë
- [Widget-et nga Python](../11-widgets-from-python.md) dhe [Fletët e stilit](../06-stylesheets.md)
