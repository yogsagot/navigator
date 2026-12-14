<!-- source: c7cb46934b2d -->
# Widget

Ang base class ng navkit, na siyang lahat ng nasa screen: isang rectangle sa parent nito, may mga child, may style
mula sa stylesheet, at may `render` na gumuguhit dito. Ang sarili mong widget ay isang subclass na nagdedeklara ng
state nito bilang mga field na `reactive` at gumuguhit sa mga iyon; anumang nagbabago sa isa ay iginuguhit itong muli.

![Tatlong level meter na iginuhit ng sarili nilang widget: CPU, Memory at Disk](../../en/widgets/shots/widget.svg)

## Sa markup

Ang dokumentong walang base ang root, `Name:`, ay nagmumula sa `Widget`. Bumubuo ang markup ng widget mula sa iba;
ang widget na gumuguhit sa sarili ay ginagawa iyon sa `render` ng kalahating sinulat ng kamay nito.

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

## Sa Python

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

Tumatanggap lamang ang isang simpleng subclass ng `Widget` ng mga keyword ng base (geometry, `parent`,
`inline_style`): ina-assign ang sarili nitong mga reactive field pagkatapos itong gawin. Ang isang markup component, at
ang isang [Control](control.md), ay tumatanggap din ng kanila bilang mga keyword. Inilalatag ng isang simpleng
`Widget` ang mga child nito sa sarili nitong laki maliban kung naka-bind ang isang panig: bina-bind ng `pin_rect` ang
apat.

Ini-istilo ng isang sheet ang bagong class ayon sa pangalan nito, at ang mga part nito pagkatapos ng `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Iginuguhit ang teksto gamit ang `draw_text` o `draw_runs`, hindi kailanman nang isang cell bawat pagkakataon, kaya
lumalabas nang maayos ang pagkakasunod ng Hebrew at Arabic.

## Ang ginagamit ng subclass

| Pangalan | Ano ito |
|---|---|
| `x`, `y`, `width`, `height` | Ang lugar nito sa parent. I-bind sila (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) para mapanatili sila. |
| `visible` | Kung iginuguhit at naaabot ito at ang mga child nito. |
| `can_focus` | Kung kinukuha nito ang keyboard; ibinibigay ito ng `focus()`. |
| `tooltip` | Ang ipinapakita kapag nakapatong dito ang mouse; `tooltip_at(x, y)` para sa widget na gumuguhit ng ilang bagay. |
| `inline_style`, `merge_style()` | Ang sarili nitong mga deklarasyon, nangingibabaw sa sheet. Kinukuwenta ang `style` mula sa dalawa. |
| `parts`, `part_style(name, **states)` | Ang mga pirasong iginuguhit nito sa kani-kanilang itsura, at ang itsura ng bawat isa sa isang state. |
| `default_height` | Ang taas nito kapag walang ibinigay. |
| `render(surface)` | Iginuguhit ito, sa sarili nitong coordinates. |
| `mounted()`, `unmounting()` | Kapag sumasali ito sa live na tree at kapag umaalis: dito nagsisimula at humihinto ang mga effect at timer. |
| `on_key`, `on_mouse_click`, `on_<event>` | Mga handler, lahat ay `async`; ang `True` ay nangangahulugang na-handle na. |
| `keys` | Isang key table, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Ang mga child nito. |
| `emit(event)` | Iniaakyat ang isang event dito at sa mga ancestor nito. |

## Tingnan din

- [`Widget` sa sanggunian ng library](../../../reference/navkit/widget.md#widget)
- [Control](control.md), ang base ng lahat ng maaaring bigyan ng focus sa isang dialog box
- [Mga widget mula sa Python](../11-widgets-from-python.md) at [Mga stylesheet](../06-stylesheets.md)
