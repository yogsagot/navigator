<!-- source: c7cb46934b2d -->
# Widget

navkit-en oinarrizko klasea, pantailako guztia dena: laukizuzen bat bere gurasoaren barruan, haurrekin, estilo-orriko estilo batekin eta hura margotzen duen `render` batekin. Zure widget propioa azpiklase bat da, bere egoera `reactive` eremu gisa deklaratzen duena eta haiek margotzen dituena; bat aldatzen duen edozerk berriro margotzen du.

![Beren widget propioak marraztutako hiru maila-neurgailu: CPU, Memory eta Disk](../../en/widgets/shots/widget.svg)

## Markaketan

Erroak oinarririk ez duen dokumentu bat, `Name:`, `Widget` klasetik eratortzen da. Markaketak beste widget batzuetatik eraikitzen du widget bat; bere burua margotzen duenak eskuz idatzitako erdiaren `render` metodoan egiten du.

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

## Pythonen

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

`Widget` azpiklase arrunt batek oinarriaren gako-hitzezko argumentuak bakarrik hartzen ditu (geometria, `parent`, `inline_style`): bere eremu erreaktiboak sortu ondoren esleitzen dira. Markaketako osagai batek eta [Control](control.md) batek bereak ere gako-hitzezko argumentu gisa hartzen dituzte. `Widget` arrunt batek bere haurrak bere tamainara antolatzen ditu, alderen bat lotuta ez badago: `pin_rect` metodoak laurak lotzen ditu.

Estilo-orri batek klase berria bere izenaz estilatzen du, eta haren zatiak `::` ondoren:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Testua `draw_text` edo `draw_runs` bidez margotzen da, inoiz ez gelaxkaz gelaxka, hebreera eta arabiera ordenan ateratzeko.

## Azpiklase batek erabiltzen duena

| Izena | Zer den |
|---|---|
| `x`, `y`, `width`, `height` | Gurasoaren barruko haren tokia. Lotu itzazu (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) mantentzeko. |
| `visible` | Bera eta bere haurrak margotzen eta eskuratzen diren. |
| `can_focus` | Teklatua hartzen duen; `focus()` metodoak ematen dio. |
| `tooltip` | Sagua haren gainean geldi dagoenean erakusten dena; `tooltip_at(x, y)` hainbat gauza margotzen dituen widget baterako. |
| `inline_style`, `merge_style()` | Bere deklarazioak, estilo-orrikoen gainetik. `style` bietatik kalkulatzen da. |
| `parts`, `part_style(name, **states)` | Bere itxura propioarekin margotzen dituen zatiak, eta bakoitzaren itxura egoera batean. |
| `default_height` | Haren altuera, bat ematen ez denean. |
| `render(surface)` | Margotzen du, bere koordenatuetan. |
| `mounted()`, `unmounting()` | Zuhaitz bizi batera batzen denean eta handik irteten denean: efektuak eta tenporizadoreak hemen hasten eta gelditzen dira. |
| `on_key`, `on_mouse_click`, `on_<event>` | Kudeatzaileak, denak `async`; `True` kudeatuta esan nahi du. |
| `keys` | Tekla-taula bat, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Haren haurrak. |
| `emit(event)` | Gertaera bat igortzen dio berari eta bere arbasoei. |

## Ikusi hauek ere

- [`Widget` liburutegiaren erreferentzian](../../../reference/navkit/widget.md#widget)
- [Control](control.md), elkarrizketa-koadro batek fokua eman diezaiokeen guztiaren oinarria
- [Widgetak Pythonetik](../11-widgets-from-python.md) eta [Estilo-orriak](../06-stylesheets.md)
