<!-- source: c7cb46934b2d -->
# Widget

Základná trieda navkit, ktorou je všetko na obrazovke: obdĺžnik v rodičovi, s potomkami, štýlom zo šablóny štýlov a
metódou `render`, ktorá ho vykreslí. Vlastný widget je podtrieda, ktorá deklaruje svoj stav ako polia `reactive` a
vykresľuje ich; čokoľvek, čo niektoré z nich zmení, ho prekreslí.

![Tri ukazovatele úrovne nakreslené vlastným widgetom: CPU, Memory a Disk](../../en/widgets/shots/widget.svg)

## V značkovaní

Dokument, ktorého koreň nemá základnú triedu, `Name:`, je odvodený od `Widget`. Značkovanie skladá widget z iných;
widget, ktorý sa vykresľuje sám, to robí v metóde `render` svojej ručne písanej polovice.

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

## V Pythone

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

Obyčajná podtrieda `Widget` prijíma len kľúčové slová základnej triedy (geometriu, `parent`, `inline_style`): jej
vlastné reaktívne polia sa priraďujú až po jej vytvorení. Komponent zo značkovania a [Control](control.md) prijímajú
tie svoje tiež ako kľúčové slová. Obyčajný `Widget` rozmiestni svojich potomkov na svoju vlastnú veľkosť, ak nie je
niektorá strana naviazaná: `pin_rect` naviaže všetky štyri.

Šablóna štýlov štýluje novú triedu podľa jej názvu a jej časti za `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Text sa vykresľuje pomocou `draw_text` alebo `draw_runs`, nikdy po jednej bunke, aby hebrejčina a arabčina vyšli v
správnom poradí.

## Čo podtrieda používa

| Názov | Čo to je |
|---|---|
| `x`, `y`, `width`, `height` | Jeho miesto v rodičovi. Naviažte ich (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), aby sa zachovali. |
| `visible` | Či sa on a jeho potomkovia vykresľujú a sú dosiahnuteľní. |
| `can_focus` | Či preberá klávesnicu; `focus()` mu ju dá. |
| `tooltip` | Čo zobrazí myš, ktorá nad ním zostane stáť; `tooltip_at(x, y)` pre widget, ktorý vykresľuje viacero vecí. |
| `inline_style`, `merge_style()` | Jeho vlastné deklarácie nad deklaráciami šablóny. `style` sa vypočíta z oboch. |
| `parts`, `part_style(name, **states)` | Časti, ktoré vykresľuje s vlastným vzhľadom, a ako každá vyzerá v danom stave. |
| `default_height` | Jeho výška, keď nie je zadaná. |
| `render(surface)` | Vykreslí ho, v jeho vlastných súradniciach. |
| `mounted()`, `unmounting()` | Keď sa pripája k živému stromu a keď ho opúšťa: tu sa spúšťajú a zastavujú efekty a časovače. |
| `on_key`, `on_mouse_click`, `on_<event>` | Obsluhy, všetky `async`; `True` znamená obslúžené. |
| `keys` | Tabuľka klávesov, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Jeho potomkovia. |
| `emit(event)` | Vyšle udalosť jemu a jeho predkom. |

## Pozri tiež

- [`Widget` v referenčnej príručke knižnice](../../../reference/navkit/widget.md#widget)
- [Control](control.md), základ všetkého, čo môže v dialógovom okne dostať fokus
- [Widgety z Pythonu](../11-widgets-from-python.md) a [Šablóny štýlov](../06-stylesheets.md)
