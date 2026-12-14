<!-- source: c7cb46934b2d -->
# Widget

Clasa de bază din navkit, ceea ce este orice lucru de pe ecran: un dreptunghi în părintele său, cu copii, un stil din
foaia de stil și un `render` care îl desenează. Un widget propriu este o subclasă care își declară starea drept câmpuri
`reactive` și le desenează; orice schimbă unul dintre ele îl redesenează.

![Trei indicatoare de nivel desenate de un widget propriu: CPU, Memory și Disk](../../en/widgets/shots/widget.svg)

## În marcaj

Un document a cărui rădăcină nu are bază, `Name:`, derivă din `Widget`. Marcajul construiește un widget din altele; unul
care se desenează singur o face în `render` din jumătatea scrisă manual.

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

## În Python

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

O subclasă simplă a lui `Widget` primește doar argumentele cu nume ale bazei (geometria, `parent`, `inline_style`):
câmpurile ei reactive proprii se atribuie după ce este creată. O componentă din marcaj și un [Control](control.md) le
primesc și pe ale lor ca argumente cu nume. Un `Widget` simplu își așază copiii la propria dimensiune, dacă nu este
legată o latură: `pin_rect` le leagă pe toate patru.

O foaie de stil stilizează noua clasă după numele ei, iar părțile ei după `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Textul se desenează cu `draw_text` sau `draw_runs`, niciodată celulă cu celulă, astfel încât ebraica și araba să apară
în ordine.

## Ce folosește o subclasă

| Nume | Ce este |
|---|---|
| `x`, `y`, `width`, `height` | Locul lui în părinte. Legați-le (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) pentru a le păstra. |
| `visible` | Dacă el și copiii lui sunt desenați și accesibili. |
| `can_focus` | Dacă primește tastatura; `focus()` i-o dă. |
| `tooltip` | Ce afișează mouse-ul nemișcat pe el; `tooltip_at(x, y)` pentru un widget care desenează mai multe lucruri. |
| `inline_style`, `merge_style()` | Declarațiile lui proprii, peste cele ale foii de stil. `style` este calculat din amândouă. |
| `parts`, `part_style(name, **states)` | Bucățile pe care le desenează cu aspect propriu și cum arată fiecare într-o stare. |
| `default_height` | Înălțimea lui când nu i se dă niciuna. |
| `render(surface)` | Îl desenează, în coordonatele lui proprii. |
| `mounted()`, `unmounting()` | Când intră într-un arbore activ și când îl părăsește: efectele și temporizatoarele pornesc și se opresc aici. |
| `on_key`, `on_mouse_click`, `on_<event>` | Handlere, toate `async`; `True` înseamnă tratat. |
| `keys` | Un tabel de taste, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Copiii lui. |
| `emit(event)` | Ridică un eveniment către el și strămoșii lui. |

## Vedeți și

- [`Widget` în referința bibliotecii](../../../reference/navkit/widget.md#widget)
- [Control](control.md), baza a tot ce poate primi focusul într-o casetă de dialog
- [Widgeturi din Python](../11-widgets-from-python.md) și [Foi de stil](../06-stylesheets.md)
