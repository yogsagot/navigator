<!-- source: c7cb46934b2d -->
# Widget

Klasa bazowa navkit, którą jest wszystko na ekranie: prostokąt w rodzicu, z dziećmi, stylem z arkusza stylów i
metodą `render`, która go rysuje. Własny widżet to podklasa, która deklaruje swój stan jako pola `reactive` i je
rysuje; cokolwiek zmieni któreś z nich, przerysowuje go.

![Trzy wskaźniki poziomu rysowane przez własny widżet: CPU, Memory i Disk](../../en/widgets/shots/widget.svg)

## W znacznikach

Dokument, którego korzeń nie ma klasy bazowej, `Name:`, dziedziczy po `Widget`. Znaczniki budują widżet z innych;
widżet, który rysuje się sam, robi to w `render` swojej ręcznie pisanej połowy.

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

## W Pythonie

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

Zwykła podklasa `Widget` przyjmuje tylko argumenty nazwane klasy bazowej (geometria, `parent`, `inline_style`): jej
własne pola reaktywne przypisuje się po jej utworzeniu. Komponent ze znaczników i [Control](control.md) przyjmują
swoje również jako argumenty nazwane. Zwykły `Widget` rozkłada swoje dzieci na swój własny rozmiar, chyba że któryś
bok jest powiązany: `pin_rect` wiąże wszystkie cztery.

Arkusz stylów nadaje styl nowej klasie po jej nazwie, a jej częściom po `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Tekst rysuje się przez `draw_text` lub `draw_runs`, nigdy komórka po komórce, aby hebrajski i arabski wychodziły w
dobrej kolejności.

## Czego używa podklasa

| Nazwa | Co to jest |
|---|---|
| `x`, `y`, `width`, `height` | Jego miejsce w rodzicu. Aby je utrzymać, należy je powiązać (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`). |
| `visible` | Czy on i jego dzieci są rysowane i osiągalne. |
| `can_focus` | Czy przejmuje klawiaturę; `focus()` mu ją daje. |
| `tooltip` | Co pokazuje zatrzymana na nim mysz; `tooltip_at(x, y)` dla widżetu, który rysuje kilka rzeczy. |
| `inline_style`, `merge_style()` | Jego własne deklaracje, ponad tymi z arkusza. `style` jest obliczany z obu. |
| `parts`, `part_style(name, **states)` | Elementy, które rysuje z własnym wyglądem, i jak każdy wygląda w danym stanie. |
| `default_height` | Jego wysokość, gdy żadnej nie podano. |
| `render(surface)` | Rysuje go we własnych współrzędnych. |
| `mounted()`, `unmounting()` | Gdy dołącza do żywego drzewa i gdy je opuszcza: tu startują i zatrzymują się efekty i zegary. |
| `on_key`, `on_mouse_click`, `on_<event>` | Procedury obsługi, wszystkie `async`; `True` oznacza obsłużone. |
| `keys` | Tablica klawiszy, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Jego dzieci. |
| `emit(event)` | Zgłasza zdarzenie do niego i jego przodków. |

## Zobacz też

- [`Widget` w dokumentacji biblioteki](../../../reference/navkit/widget.md#widget)
- [Control](control.md), baza wszystkiego, na co okno dialogowe może przenieść fokus
- [Widżety z poziomu Pythona](../11-widgets-from-python.md) i [Arkusze stylów](../06-stylesheets.md)
