<!-- source: c7cb46934b2d -->
# Widget

navkit bazis klase, kas ir vyss ekranā: taisnstyurs sovā vacuokā, ar bārnim, stilu nu stilu lopys i `render`, kas jū zeimej. Sovs lūgreiks ir apakšklase, kas deklarej sovu stuovūkli kai `reactive` laukus i jūs zeimej; vyss, kas kaidu nu jim maina, jū puorzeimej.

![Treis leimeņa mārītuoji, kū zeimej pošu lūgreiks: CPU, Memory i Disk](../../en/widgets/shots/widget.svg)

## Īzeimēšonā

Dokuments, kura saknei nav bazis klasis, `Name:`, atsavasynoj nu `Widget`. Īzeimēšona sastuoda lūgreiku nu cytim; tys, kurs zeimej pats sevi, tū dora sovys ar rūku raksteituos pusis `render`.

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

Vīnkuorša `Widget` apakšklase pajem viņ bazis klasis atslāgvuordus (geometreju, `parent`, `inline_style`): juos pošys reaktivī lauki teik pīškierti piec tuo, kod jei izveiduota. Īzeimēšonys komponents i [Control](control.md) sovus pajem ari kai atslāgvuordus. Vīnkuoršs `Widget` izkuortoj sovus bārnus sovā lelumā, ka kaida mola nav pīsaisteita: `pin_rect` pīsaista vysys četrys.

Stilu lopa jaunū klasi stilizej piec juos vuorda, i juos daļys piec `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Tekstu zeimej ar `draw_text` voi `draw_runs`, nikod na pa šyunai, kab ebreju i arabu teksts byutu pareizā seceibā.

## Kū apakšklase lītoj

| Vuords | Kas tys ir |
|---|---|
| `x`, `y`, `width`, `height` | Juo vīta vacuokā. Pīsaistit jūs (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), kab jūs saglobuotu. |
| `visible` | Voi jū i juo bārnus zeimej i voi jūs var sasnīgt. |
| `can_focus` | Voi jis pajem tastaturu; `focus()` jam jū dūd. |
| `tooltip` | Kū ruoda pele, apsastuojuse iz juo; `tooltip_at(x, y)` lūgreikam, kurs zeimej vairuokys lītys. |
| `inline_style`, `merge_style()` | Juo pošu deklaracejis, viersā stilu lopys. `style` teik aprēķinuots nu obejom. |
| `parts`, `part_style(name, **states)` | Gabali, kurus jis zeimej sovā izskotā, i kai kotrs izaver kaidā stuovūklī. |
| `default_height` | Juo augstums, kod nikaids nav dūts. |
| `render(surface)` | Zeimej jū juo pošu koordinatuos. |
| `mounted()`, `unmounting()` | Kod jis pīsavīnoj dzeivam kūkam i kod jū atstuoj: efekti i taimeri ite suocās i beidzās. |
| `on_key`, `on_mouse_click`, `on_<event>` | Apstruoduotuoji, vysi `async`; `True` nūzeimoj „apstruoduots”. |
| `keys` | Taustenu tabula, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Juo bārni. |
| `emit(event)` | Izsyuta nūtykumu jam i juo sencim. |

## Verīs ari

- [`Widget` bibliotekys rūkysgruomotā](../../../reference/navkit/widget.md#widget)
- [Control](control.md), bazis klase vysam, kas dialogā var dabuot fokusu
- [Lūgreiki nu Python](../11-widgets-from-python.md) i [Stilu lopys](../06-stylesheets.md)
