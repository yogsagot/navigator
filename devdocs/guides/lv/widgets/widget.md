<!-- source: c7cb46934b2d -->
# Widget

navkit bāzes klase, kas ir viss, kas atrodas ekrānā: taisnstūris tā vecākā, ar bērniem, stilu no stila lapas un `render`, kas to zīmē. Paša logrīks ir apakšklase, kas savu stāvokli deklarē kā `reactive` laukus un tos zīmē; jebkas, kas maina kādu no tiem, to pārzīmē.

![Trīs līmeņa rādītāji, ko zīmē pašu logrīks: CPU, Memory un Disk](../../en/widgets/shots/widget.svg)

## Iezīmēšanā

Dokuments, kura saknei nav bāzes, `Name:`, atvasinās no `Widget`. Iezīmēšana logrīku būvē no citiem; tāds, kas zīmē sevi pats, to dara savas ar roku rakstītās puses `render`.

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

## Python kodā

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

Vienkārša `Widget` apakšklase pieņem tikai bāzes atslēgvārdu argumentus (ģeometriju, `parent`, `inline_style`): tās pašas reaktīvos laukus piešķir pēc izveides. Iezīmēšanas komponents un [Control](control.md) savējos pieņem arī kā atslēgvārdu argumentus. Vienkāršs `Widget` izkārto savus bērnus pa visu savu izmēru, ja vien kāda mala nav piesaistīta: `pin_rect` piesaista visas četras.

Stila lapa jauno klasi stilo pēc tās nosaukuma, bet tās daļas pēc `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Tekstu zīmē ar `draw_text` vai `draw_runs`, nekad pa vienai šūnai, lai ivrits un arābu valoda iznāktu pareizā secībā.

## Ko izmanto apakšklase

| Nosaukums | Kas tas ir |
|---|---|
| `x`, `y`, `width`, `height` | Tā vieta vecākā. Piesaistiet tos (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), lai tie saglabātos. |
| `visible` | Vai tas un tā bērni tiek zīmēti un sasniegti. |
| `can_focus` | Vai tas saņem tastatūru; `focus()` to dod. |
| `tooltip` | Ko rāda pele, kas pakavējas virs tā; `tooltip_at(x, y)` logrīkam, kas zīmē vairākas lietas. |
| `inline_style`, `merge_style()` | Tā paša deklarācijas virs stila lapas deklarācijām. `style` tiek aprēķināts no abām. |
| `parts`, `part_style(name, **states)` | Gabali, ko tas zīmē katru savā izskatā, un kā katrs izskatās kādā stāvoklī. |
| `default_height` | Tā augstums, ja tas nav dots. |
| `render(surface)` | Zīmē to tā paša koordinātās. |
| `mounted()`, `unmounting()` | Kad tas pievienojas dzīvam kokam un to atstāj: efekti un taimeri šeit sākas un apstājas. |
| `on_key`, `on_mouse_click`, `on_<event>` | Apstrādātāji, visi `async`; `True` nozīmē apstrādāts. |
| `keys` | Taustiņu tabula, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Tā bērni. |
| `emit(event)` | Izsūta notikumu tam un tā senčiem. |

## Skatīt arī

- [`Widget` bibliotēkas rokasgrāmatā](../../../reference/navkit/widget.md#widget)
- [Control](control.md), bāze visam, ko dialogs var fokusēt
- [Logrīki no Python](../11-widgets-from-python.md) un [Stila lapas](../06-stylesheets.md)
