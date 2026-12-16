<!-- source: c7cb46934b2d -->
# Widget

Class-a bingehîn a navkit, ku her tiştê li ser ekranê ew e: çargoşeyek di dêûbavê xwe de, bi zarokan, şêwazek ji pelê
şêwazan, û `render`-ek ku wê xêz dike. Widgeteke ya te subclass-ek e ku rewşa xwe wek qadên `reactive` dide nasîn û
wan xêz dike; her tiştê ku yekê diguherîne wê dîsa xêz dike.

![Sê pîvanên astê ku ji aliyê widgeteke xwe ve hatine xêz kirin: CPU, Memory û Disk](../../en/widgets/shots/widget.svg)

## Di nîşankirinê de

Belgeyek ku root-a wê bê bingeh e, `Name:`, ji `Widget`-ê tê. Nîşankirin widgetekê ji yên din ava dike; yeka ku xwe
bi xwe xêz dike wê di `render`-a nîvê xwe yê bi destan nivîsandî de dike.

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

## Di Python-ê de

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

Subclass-eke sade ya `Widget` tenê keyword-ên class-a bingehîn digire (geometrî, `parent`, `inline_style`): qadên
wê yên reaktîf ên xwe piştî çêkirina wê têne dayîn. Pêkhateyeke nîşankirinê, û [Control](control.md)-ek, yên xwe jî
wek keyword digirin. `Widget`-eke sade zarokên xwe li gorî mezinahiya xwe rêz dike heke aliyek ne girêdayî be:
`pin_rect` her çar aliyan girê dide.

Pelê şêwazan class-a nû bi navê wê, û beşên wê piştî `::`, şêwaz dike:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Nivîs bi `draw_text` an `draw_runs` tê xêz kirin, qet ne şane bi şane, da ku Îbranî û Erebî bi rêza rast derkevin.

## Subclass çi bi kar tîne

| Nav | Çi ye |
|---|---|
| `x`, `y`, `width`, `height` | Cihê wê di dêûbav de. Ji bo parastina wan girê bide (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`). |
| `visible` | Gelo ew û zarokên wê têne xêz kirin û gihîştin. |
| `can_focus` | Gelo ew klavyeyê digire; `focus()` wê didiyê. |
| `tooltip` | Tiştê ku mişkê li ser wê sekinî nîşan dide; `tooltip_at(x, y)` ji bo widgeteke ku çend tiştan xêz dike. |
| `inline_style`, `merge_style()` | Danasînên wê yên xwe, li ser yên pelê şêwazan. `style` ji her duyan tê hesabkirin. |
| `parts`, `part_style(name, **states)` | Perçeyên ku bi xuyaniyên xwe xêz dike, û her yek di rewşekê de çawa xuya dike. |
| `default_height` | Bilindahiya wê dema tu yek nayê dayîn. |
| `render(surface)` | Wê xêz dike, di koordînatên wê bi xwe de. |
| `mounted()`, `unmounting()` | Dema ew tevlî dareke zindî dibe û jê derdikeve: bandor û timer li vir dest pê dikin û disekinin. |
| `on_key`, `on_mouse_click`, `on_<event>` | Handler (destgirê bûyeran), hemû `async`; `True` tê wateya hate birêvebirin. |
| `keys` | Tabloya bişkojkan, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Zarokên wê. |
| `emit(event)` | Bûyerekê ber bi wê û bav û kalên wê ve bilind dike. |

## Binêre jî

- [`Widget` di referansa pirtûkxaneyê de](../../../reference/navkit/widget.md#widget)
- [Control](control.md), bingeha her tiştê ku diyalogek dikare fokusê bidiyê
- [Widget ji Python](../11-widgets-from-python.md) û [Pelên şêwazan](../06-stylesheets.md)
