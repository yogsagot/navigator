<!-- source: c7cb46934b2d -->
# Widget

Grunnklasi navkit, sem allt á skjánum er: rétthyrningur í foreldri sínu, með börn, stíl úr stílblaðinu og `render`
sem teiknar hann. Eigin viðmótshluti er undirklasi sem lýsir stöðu sinni sem `reactive` reitum og teiknar þá; allt sem
breytir einum þeirra endurteiknar hann.

![Þrír mælar teiknaðir af eigin viðmótshluta: CPU, Memory og Disk](../../en/widgets/shots/widget.svg)

## Í ívafi

Skjal þar sem rótin hefur engan grunn, `Name:`, leiðir af `Widget`. Ívaf smíðar viðmótshluta úr öðrum; sá sem teiknar
sig sjálfur gerir það í `render` handskrifaða helmingsins.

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

## Í Python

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

Venjulegur undirklasi af `Widget` tekur aðeins lykilorðsrök grunnklasans (staðsetningu og stærð, `parent`,
`inline_style`): eigin hvarfgjörnu reitum hans er gefið gildi eftir að hann er búinn til. Íhlutur úr ívafi, og
[Control](control.md), taka sína líka sem lykilorðsrök. Venjulegur `Widget` raðar börnum sínum inn í eigin stærð nema
hlið sé bundin: `pin_rect` bindur allar fjórar.

Stílblað stílar nýja klasann eftir nafni hans, og hluta hans á eftir `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Texti er teiknaður með `draw_text` eða `draw_runs`, aldrei einn reit í einu, svo að hebreska og arabíska komi út í
réttri röð.

## Það sem undirklasi notar

| Nafn | Hvað það er |
|---|---|
| `x`, `y`, `width`, `height` | Staður hans í foreldrinu. Bindu þá (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) til að halda þeim. |
| `visible` | Hvort hann og börn hans eru teiknuð og náð til þeirra. |
| `can_focus` | Hvort hann tekur lyklaborðið; `focus()` gefur honum það. |
| `tooltip` | Það sem músin sýnir þegar hún hvílir á honum; `tooltip_at(x, y)` fyrir viðmótshluta sem teiknar marga hluti. |
| `inline_style`, `merge_style()` | Eigin yfirlýsingar hans, ofan á þær úr stílblaðinu. `style` er reiknað úr hvoru tveggja. |
| `parts`, `part_style(name, **states)` | Bútarnir sem hann teiknar með eigin útliti, og hvernig hver lítur út í tilteknu ástandi. |
| `default_height` | Hæð hans þegar engin er gefin. |
| `render(surface)` | Teiknar hann, í eigin hnitum. |
| `mounted()`, `unmounting()` | Þegar hann tengist lifandi tré og yfirgefur það: áhrifaföll og tímastillar byrja og stöðvast hér. |
| `on_key`, `on_mouse_click`, `on_<event>` | Meðhöndlarar, allir `async`; `True` merkir að atburðurinn hafi verið meðhöndlaður. |
| `keys` | Lyklatafla, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Börn hans. |
| `emit(event)` | Sendir atburð til hans og forfeðra hans. |

## Sjá einnig

- [`Widget` í uppflettiriti forritasafns](../../../reference/navkit/widget.md#widget)
- [Control](control.md), grunnur alls sem svargluggi getur sett fókus á
- [Viðmótshlutar úr Python](../11-widgets-from-python.md) og [Stílblöð](../06-stylesheets.md)
