<!-- source: c7cb46934b2d -->
# Widget

navkitin kantaluokka, jota kaikki näytöllä oleva on: suorakulmio vanhemmassaan, lapsineen, tyyli tyylitiedostosta ja
`render`, joka piirtää sen. Oma widget on aliluokka, joka esittelee tilansa `reactive`-kenttinä ja piirtää ne; mikä
tahansa niistä jotakin muuttava piirtää sen uudelleen.

![Kolme oman widgetinsä piirtämää tasomittaria: CPU, Memory ja Disk](../../en/widgets/shots/widget.svg)

## Merkintäkielellä

Dokumentti, jonka juurella ei ole kantaluokkaa, `Name:`, periytyy `Widget`-luokasta. Merkintäkieli rakentaa widgetin
muista; itsensä piirtävä widget tekee sen käsin kirjoitetun puoliskonsa `render`-metodissa.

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

## Pythonilla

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

Tavallinen `Widget`-aliluokka ottaa vain kantaluokan avainsana-argumentit (geometria, `parent`, `inline_style`): sen
omat reaktiiviset kentät sijoitetaan sen luomisen jälkeen. Merkintäkielen komponentti ja [Control](control.md)
ottavat omansakin avainsana-argumentteina. Tavallinen `Widget` asettelee lapsensa omaan kokoonsa, ellei jotakin
reunaa ole sidottu: `pin_rect` sitoo kaikki neljä.

Tyylitiedosto tyylittää uuden luokan sen nimellä ja sen osat `::`-merkin jälkeen:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Teksti piirretään `draw_text`- tai `draw_runs`-metodilla, ei koskaan solu kerrallaan, jotta heprea ja arabia tulevat
oikeassa järjestyksessä.

## Mitä aliluokka käyttää

| Nimi | Mikä se on |
|---|---|
| `x`, `y`, `width`, `height` | Sen paikka vanhemmassa. Sido ne (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), jotta ne pysyvät. |
| `visible` | Piirretäänkö se ja sen lapset ja tavoitetaanko ne. |
| `can_focus` | Ottaako se näppäimistön; `focus()` antaa sen. |
| `tooltip` | Mitä sen päällä lepäävä hiiri näyttää; `tooltip_at(x, y)` useita asioita piirtävälle widgetille. |
| `inline_style`, `merge_style()` | Sen omat määrittelyt tyylitiedoston määrittelyjen päällä. `style` lasketaan molemmista. |
| `parts`, `part_style(name, **states)` | Osat, jotka se piirtää omalla ulkoasullaan, ja miltä kukin näyttää jossakin tilassa. |
| `default_height` | Sen korkeus, kun sitä ei anneta. |
| `render(surface)` | Piirtää sen omissa koordinaateissaan. |
| `mounted()`, `unmounting()` | Kun se liittyy elävään puuhun ja lähtee siitä: efektit ja ajastimet alkavat ja loppuvat tässä. |
| `on_key`, `on_mouse_click`, `on_<event>` | Käsittelijät, kaikki `async`; `True` tarkoittaa käsiteltyä. |
| `keys` | Näppäintaulukko, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Sen lapset. |
| `emit(event)` | Lähettää tapahtuman sille ja sen esivanhemmille. |

## Katso myös

- [`Widget` kirjastoviitteessä](../../../reference/navkit/widget.md#widget)
- [Control](control.md), kaiken sen kanta, mihin valintaikkuna voi kohdistaa
- [Widgetit Pythonista](../11-widgets-from-python.md) ja [Tyylitiedostot](../06-stylesheets.md)
