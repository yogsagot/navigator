<!-- source: c7cb46934b2d -->
# Widget

Darasa msingi la navkit, ambalo kila kitu kilicho kwenye skrini ni: mstatili ndani ya mzazi wake, wenye watoto, mtindo kutoka kwenye laha ya mitindo, na `render` inayouchora. Wijeti yako mwenyewe ni darasa dogo (subclass) linalotangaza hali yake kama sehemu za `reactive` na kuzichora; chochote kinachobadilisha mojawapo huichora upya.

![Vipimo vitatu vya kiwango vilivyochorwa na wijeti yao wenyewe: CPU, Memory na Disk](../../en/widgets/shots/widget.svg)

## Katika markup

Hati ambayo mzizi wake hauna darasa msingi, `Name:`, hurithi kutoka `Widget`. Markup hujenga wijeti kutokana na nyingine; ile inayojichora yenyewe hufanya hivyo katika `render` ya nusu yake iliyoandikwa kwa mkono.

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

## Katika Python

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

Darasa dogo la kawaida la `Widget` hupokea maneno makuu ya darasa msingi tu (jiometri, `parent`, `inline_style`): sehemu zake tendaji zenyewe hukabidhiwa baada ya kuundwa. Kijenzi cha markup, na [Control](control.md), hupokea zao kama maneno makuu pia. `Widget` ya kawaida hupanga watoto wake ndani ya ukubwa wake yenyewe isipokuwa upande mmoja umefungwa (bind): `pin_rect` hufunga pande zote nne.

Laha huipa mtindo darasa jipya kwa jina lake, na sehemu zake baada ya `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Maandishi huchorwa kwa `draw_text` au `draw_runs`, kamwe si seli moja kwa wakati, ili Kiebrania na Kiarabu vitoke kwa mpangilio sahihi.

## Kile darasa dogo hutumia

| Jina | Ni nini |
|---|---|
| `x`, `y`, `width`, `height` | Mahali pake ndani ya mzazi. Zifunge (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) ili kuzihifadhi. |
| `visible` | Kama yenyewe na watoto wake huchorwa na kufikiwa. |
| `can_focus` | Kama hupokea kibodi; `focus()` huipa. |
| `tooltip` | Kile ambacho kipanya kikitulia juu yake huonyesha; `tooltip_at(x, y)` kwa wijeti inayochora vitu kadhaa. |
| `inline_style`, `merge_style()` | Matamko yake yenyewe, juu ya yale ya laha. `style` hukokotolewa kutoka kwa yote mawili. |
| `parts`, `part_style(name, **states)` | Vipande inavyovichora kwa mwonekano wake wenyewe, na jinsi kila kimoja kinavyoonekana katika hali fulani. |
| `default_height` | Urefu wake wakati hakuna uliotolewa. |
| `render(surface)` | Huichora, katika viwianishi vyake yenyewe. |
| `mounted()`, `unmounting()` | Inapojiunga na mti hai na inapouacha: athari (effects) na vipima muda huanza na kusimama hapa. |
| `on_key`, `on_mouse_click`, `on_<event>` | Vishughulikiaji, vyote `async`; `True` humaanisha kimeshughulikiwa. |
| `keys` | Jedwali la vitufe, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Watoto wake. |
| `emit(event)` | Hupandisha tukio kwake na kwa mababu zake. |

## Tazama pia

- [`Widget` katika marejeo ya maktaba](../../../reference/navkit/widget.md#widget)
- [Control](control.md), msingi wa kila kitu ambacho kisanduku cha mazungumzo kinaweza kulenga
- [Wijeti kutoka Python](../11-widgets-from-python.md) na [Laha za mitindo](../06-stylesheets.md)
